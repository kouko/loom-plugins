"""finalize-review refuses a change that swaps or drops an adversarial program.

Every program the change stored or graduated must be supplied, and a program
that ran and failed on the same content must be supplied again until it passes
or the content changes.
"""
from __future__ import annotations

import io
import json
import subprocess
from pathlib import Path

import pytest

from loom_checker.command_handlers import finalize as finalize_handler

from loom_checker.xcresult import snapshot_digest
from test_selection_finalize import CHANGE, NO_PROGRAM, PASSING, commit_all, finalize, git
from test_selection_finalize import graduate, make_narrow_repo, make_repo, review_input, reviewed_input, written
from test_selection_finalize import no_host_session  # noqa: F401

PROBES = f"docs/loom/{CHANGE}/evidence/probes"
FAILING = "loom-code/tests/test_existing_a.py"
OTHER = "loom-code/tests/test_existing_b.py"
SWIFT = "checks/Existing.swift"


def item(path: str, command: str = "python3 -m pytest {}") -> dict:
    return {"command": command.format(path), "artifact": path}


def land(repo: Path, path: str, text: str) -> Path:
    """Commit `path` on the trunk and merge the trunk into the change."""
    git(repo, "checkout", "-q", "main")
    (repo / path).parent.mkdir(parents=True, exist_ok=True)
    (repo / path).write_text(text, encoding="utf-8")
    commit_all(repo, "a program an earlier change landed")
    git(repo, "checkout", "-q", "feature")
    git(repo, "merge", "-q", "--no-edit", "main")
    return repo


def suite_repo(tmp_path: Path) -> Path:
    """A change that stores no program of its own; two programs the suite
    already runs on the trunk, the first passing only when PROBE_OK is set."""
    repo = make_repo(tmp_path)
    git(repo, "checkout", "-q", "main")
    graduate(repo, Path(FAILING).name)
    graduate(repo, Path(OTHER).name)
    return land(repo, FAILING, "# concern: an environment-dependent defect\nimport os\n"
                "def test_defect():\n    assert os.environ.get('PROBE_OK')\n")


def attested(repo: Path) -> bool:
    return (repo / f"docs/loom/{CHANGE}/attestation.json").exists()


def failed_lists(repo: Path) -> list[Path]:
    return sorted((repo / ".git/loom/failed-programs").glob("*"))


@pytest.mark.parametrize("failing, replacement", [
    (item(FAILING), [item(OTHER)]), (item(FAILING), [NO_PROGRAM]),
    (item(f"{PROBES}/own.py", "python3 -m pytest -o python_functions=check_ {}"), [item(OTHER)]),
], ids=["swapped", "dropped", "own-test-names"])
def test_failed_program_replaced_refused(tmp_path: Path, failing: dict, replacement: list) -> None:
    repo = suite_repo(tmp_path)
    if failing != item(FAILING):
        land(repo, failing["artifact"], "# concern: x\ndef check_value():\n    assert 1 == 2\n")
    first = finalize(repo, review_input(tmp_path, PASSING, [failing]))
    assert first.returncode == 1 and "exited 1" in first.stderr

    swapped = finalize(repo, review_input(tmp_path, PASSING, replacement))

    assert swapped.returncode == 1, "a failed program was swapped for a passing one"
    assert "BLOCK finalize.adversarial" in swapped.stderr
    assert f"{failing['artifact']} ran and did not pass on this same content" in swapped.stderr
    assert "supply it again or fix it through Build" in swapped.stderr
    assert "started" not in swapped.stderr and not attested(repo)


def test_failed_native_result_dropped_refused(tmp_path: Path, monkeypatch) -> None:
    repo = land(make_repo(tmp_path), SWIFT, "// concern: a native defect\n")
    snapshot ={"schema": "xcresult-0.4.0", "run_id": "r", "tests": {"testNodes": []}, "summary": {
        "result": "Failed", "totalTestCount": 1, "passedTests": 0, "failedTests": 1,
        "skippedTests": 0, "expectedFailures": 0, "startTime": 1, "finishTime": 2}}
    chosen = {"bundle": "b", "target": "T", "test_id": "t"}
    monkeypatch.setattr(finalize_handler, "acquire_native_result", lambda _: {
        **chosen, "snapshot": snapshot, "snapshot_digest": snapshot_digest(snapshot)})
    monkeypatch.chdir(repo)
    native = reviewed_input(repo, review_input(tmp_path, PASSING, [
        {**item(SWIFT, "native-xcresult"), "native_result": chosen}]))
    errors = io.StringIO()
    assert finalize_handler.cmd_finalize_review(
        [CHANGE, "--input", str(native)], io.StringIO(), errors) == 1
    assert "native run is not complete and passing" in errors.getvalue()

    dropped = finalize(repo, review_input(tmp_path, PASSING, [NO_PROGRAM]))

    assert dropped.returncode == 1 and SWIFT in dropped.stderr


def test_corrected_command_same_program_passes(tmp_path: Path) -> None:
    """A wrong command on a sound program is corrected, not locked out."""
    repo = suite_repo(tmp_path)
    mistyped = item(FAILING, "python3 -m pytest -k no_such_test {}")
    assert finalize(repo, review_input(tmp_path, PASSING, [mistyped])).returncode == 1
    [recorded] = failed_lists(repo)
    assert json.loads(recorded.read_text(encoding="utf-8")) == [FAILING]

    corrected = finalize(
        repo, review_input(tmp_path, PASSING, [item(FAILING), item(OTHER)]), {"PROBE_OK": "1"})

    assert corrected.returncode == 0, corrected.stderr
    assert recorded.stem == written(repo)["content_digest"]


def test_exit_zero_without_own_pass_binds_every_worktree(tmp_path: Path) -> None:
    repo = suite_repo(tmp_path)
    skipping = item(FAILING, "python3 -m pytest --deselect " + f"{FAILING}::test_defect " + "{}")
    (repo / FAILING).write_text(
        "# concern: a skipped defect\ndef test_defect():\n    assert False\n"
        "def test_other():\n    assert True\n", encoding="utf-8")
    commit_all(repo, "two tests in the program")
    first = finalize(repo, review_input(tmp_path, PASSING, [skipping]))
    assert first.returncode == 1 and "deselected 1 test(s)" in first.stderr
    linked = tmp_path / "linked"
    git(repo, "worktree", "add", "-q", "-b", "second", str(linked), "feature")

    swapped = finalize(linked, review_input(tmp_path, PASSING, [item(OTHER)]))

    assert swapped.returncode == 1
    assert FAILING in swapped.stderr and "supply it again" in swapped.stderr


@pytest.mark.parametrize("stored", [True, False], ids=["stored", "graduated"])
def test_unsupplied_own_program_refused(tmp_path: Path, stored: bool) -> None:
    files = ("test_one.py", "test_two.py")
    repo = store_repo(tmp_path, dict.fromkeys(files, ONE)) if stored else make_repo(tmp_path)
    names = [f"{PROBES}/{name}" if stored else graduate(repo, name) for name in files]

    partial = finalize(repo, review_input(tmp_path, PASSING, [item(names[0])]))
    assert partial.returncode == 1
    assert (f"missing: {names[1]} (a new suite test with a `concern:` line counts as one; "
            f"supply it with its command)\n") in partial.stderr
    assert "started" not in partial.stderr

    complete = finalize(repo, review_input(tmp_path, PASSING, [item(name) for name in names]))
    assert complete.returncode == 0, complete.stderr


def test_narrow_change_owes_no_program_already_on_the_trunk(tmp_path: Path) -> None:
    """The narrow rule skips the adversarial step, so a program this change's
    store already had on the trunk need not be supplied."""
    repo = land(make_narrow_repo(tmp_path), f"{PROBES}/test_landed.py", ONE)

    result = finalize(repo, review_input(tmp_path, PASSING[:1], []))

    assert result.returncode == 0, result.stderr


def test_command_that_never_started_is_not_recorded(tmp_path: Path) -> None:
    repo = suite_repo(tmp_path)
    absent = item(FAILING, "/no/such/python3 -m pytest {}")

    result = finalize(repo, review_input(tmp_path, PASSING, [absent]))

    assert result.returncode == 1 and "execution failed" in result.stderr
    assert failed_lists(repo) == []


def test_interrupted_program_is_recorded(tmp_path: Path, monkeypatch) -> None:
    """Stopping finalize-review while the program runs is not a pass either."""
    repo = suite_repo(tmp_path)
    supplied = reviewed_input(repo, review_input(tmp_path, PASSING, [item(FAILING)]))
    monkeypatch.chdir(repo)
    run = subprocess.run

    def interrupted(argv, *args, **kwargs):
        if FAILING in argv and "timeout" in kwargs and kwargs.get("stderr") == subprocess.STDOUT:
            raise KeyboardInterrupt
        return run(argv, *args, **kwargs)

    monkeypatch.setattr(subprocess, "run", interrupted)
    with pytest.raises(KeyboardInterrupt):
        finalize_handler.cmd_finalize_review(
            [CHANGE, "--input", str(supplied)], io.StringIO(), io.StringIO())

    [recorded] = failed_lists(repo)
    assert json.loads(recorded.read_text(encoding="utf-8")) == [FAILING]


def test_undecodable_output_of_a_passing_program_is_accepted(tmp_path: Path) -> None:
    repo = store_repo(tmp_path, {
        "loud.py": "# concern: a defect\nimport os\nos.write(1, b'\\xff\\n')\n"})
    loud = item(f"{PROBES}/loud.py", "python3 {}")

    result = finalize(repo, review_input(tmp_path, PASSING, [loud]))

    assert result.returncode == 0, result.stderr


def store_repo(tmp_path: Path, files: dict[str, str]) -> Path:
    repo = make_repo(tmp_path)
    (repo / PROBES).mkdir(parents=True)
    for name, text in files.items():
        (repo / PROBES / name).write_text(text, encoding="utf-8")
    commit_all(repo, "programs")
    return repo


ONE = "# concern: a defect\ndef test_it():\n    assert True\n"
HELPER = ("# concern: shared pieces of the programs\nfrom pathlib import Path\nimport pytest\n"
          "ROOT = Path(__file__).resolve().parents[2]\n\n"
          "@pytest.fixture\ndef value():\n    return ROOT\n")
CONFTEST = HELPER + "import sys\nsys.path.insert(0, str(ROOT))\n"


def test_support_files_are_not_demanded(tmp_path: Path) -> None:
    """A mistaken attempt to run one cannot lock the content either."""
    repo = store_repo(tmp_path, {
        "test_one.py": ONE, "test_helpers.py": HELPER, "conftest.py": CONFTEST,
        "shared_cases.py": HELPER + "class Shared:\n    def test_value(self):\n        assert self.value\n",
        "__init__.py": "# concern: marks the package\n"})
    one = item(f"{PROBES}/test_one.py")
    mistaken = finalize(repo, review_input(
        tmp_path, PASSING, [item(f"{PROBES}/shared_cases.py"), one]))
    assert mistaken.returncode == 1

    result = finalize(repo, review_input(tmp_path, PASSING, [one]))

    assert result.returncode == 0, result.stderr


INHERITED = ("import unittest\nclass Base:\n    def test_it(self):\n        assert False\n"
             "class Defect(Base, unittest.TestCase):\n    pass\n")


def test_bare_python_run_of_inherited_tests_refused(tmp_path: Path) -> None:
    repo = store_repo(tmp_path, {"defect.py": f"# concern: a defect\n{INHERITED}"})
    result = finalize(repo, review_input(
        tmp_path, PASSING, [item(f"{PROBES}/defect.py", "python3 {}")]))
    assert result.returncode == 1 and "a bare python run never calls" in result.stderr


@pytest.mark.parametrize("name, body", [
    ("conftest.py", "def test_it():\n    assert True\n"),
    ("script.py", "import sys\nsys.exit(0)\n"),
    ("script.py", "def broken(:\n"),
    ("defect.py", INHERITED),
    ("skips.py", "import pytest\nx = pytest.importorskip('absent_x')\ndef test_it():\n    pass\n"),
], ids=["conftest-test", "top-level-script", "unparseable", "inherited-tests", "skipped-module"])
def test_a_file_that_could_check_something_stays_demanded(
    tmp_path: Path, name: str, body: str,
) -> None:
    repo = store_repo(tmp_path, {"test_one.py": ONE, name: f"# concern: a defect\n{body}"})

    result = finalize(repo, review_input(tmp_path, PASSING, [item(f"{PROBES}/test_one.py")]))

    assert result.returncode == 1
    assert f"missing: {PROBES}/{name} " in result.stderr


@pytest.mark.parametrize("content", ["{broken", '{"a": 1}', "[1]", None],
                         ids=["not-json", "not-a-list", "not-paths", "unreadable"])
def test_damaged_failed_list_refuses(tmp_path: Path, content: str | None) -> None:
    repo = suite_repo(tmp_path)
    assert finalize(repo, review_input(tmp_path, PASSING, [item(FAILING)])).returncode == 1
    [recorded] = failed_lists(repo)
    if content is None:
        recorded.unlink()
        recorded.mkdir()
    else:
        recorded.write_text(content, encoding="utf-8")

    result = finalize(repo, review_input(tmp_path, PASSING, [item(OTHER)]))

    assert result.returncode == 1
    assert f"failed-program list {recorded}" in result.stderr
    assert "started" not in result.stderr
