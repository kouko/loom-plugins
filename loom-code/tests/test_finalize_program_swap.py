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

from test_selection_finalize import CHANGE
from test_selection_finalize import NO_PROGRAM
from test_selection_finalize import PASSING
from test_selection_finalize import commit_all
from test_selection_finalize import finalize
from test_selection_finalize import git
from test_selection_finalize import graduate
from test_selection_finalize import make_narrow_repo
from test_selection_finalize import make_repo
from test_selection_finalize import no_host_session  # noqa: F401
from test_selection_finalize import review_input
from test_selection_finalize import written

PROBES = f"docs/loom/{CHANGE}/evidence/probes"
FAILING = "loom-code/tests/test_existing_a.py"
OTHER = "loom-code/tests/test_existing_b.py"


def item(path: str, command: str = "python3 -m pytest {}") -> dict:
    return {"command": command.format(path), "artifact": path}


def suite_repo(tmp_path: Path) -> Path:
    """A change that stores no program of its own; two programs the suite
    already runs on the trunk, the first passing only when PROBE_OK is set."""
    repo = make_repo(tmp_path)
    git(repo, "checkout", "-q", "main")
    graduate(repo, Path(FAILING).name)
    graduate(repo, Path(OTHER).name)
    (repo / FAILING).write_text(
        "# concern: an environment-dependent defect\nimport os\n"
        "def test_defect():\n    assert os.environ.get('PROBE_OK')\n", encoding="utf-8")
    commit_all(repo, "programs an earlier change left in the suite")
    git(repo, "checkout", "-q", "feature")
    git(repo, "merge", "-q", "--no-edit", "main")
    return repo


def attested(repo: Path) -> bool:
    return (repo / f"docs/loom/{CHANGE}/attestation.json").exists()


def failed_lists(repo: Path) -> list[Path]:
    return sorted((repo / ".git/loom/failed-programs").glob("*"))


@pytest.mark.parametrize("replacement", [[item(OTHER)], [NO_PROGRAM]], ids=["swapped", "dropped"])
def test_failed_program_replaced_refused(tmp_path: Path, replacement: list) -> None:
    repo = suite_repo(tmp_path)
    first = finalize(repo, review_input(tmp_path, PASSING, [item(FAILING)]))
    assert first.returncode == 1 and "exited 1" in first.stderr

    swapped = finalize(repo, review_input(tmp_path, PASSING, replacement))

    assert swapped.returncode == 1, "a failed program was swapped for a passing one"
    assert "BLOCK finalize.adversarial" in swapped.stderr
    assert FAILING in swapped.stderr and "supply it again or fix it through Build" in swapped.stderr
    assert "started" not in swapped.stderr
    assert not attested(repo)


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


@pytest.mark.parametrize("home", ["stored", "graduated"])
def test_unsupplied_own_program_refused(tmp_path: Path, home: str) -> None:
    repo = make_repo(tmp_path)
    if home == "stored":
        names = [f"{PROBES}/test_{name}.py" for name in ("one", "two")]
        for name in names:
            path = repo / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("# concern: a defect\ndef test_it():\n    assert True\n",
                            encoding="utf-8")
        commit_all(repo, "two programs")
    else:
        names = [graduate(repo, f"test_{name}.py") for name in ("one", "two")]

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
    repo = make_narrow_repo(tmp_path)
    git(repo, "checkout", "-q", "main")
    path = repo / PROBES / "test_landed.py"
    path.parent.mkdir(parents=True)
    path.write_text("# concern: a defect\ndef test_it():\n    assert True\n", encoding="utf-8")
    commit_all(repo, "an earlier part of this change landed")
    git(repo, "checkout", "-q", "feature")
    git(repo, "merge", "-q", "--no-edit", "main")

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
    supplied = review_input(tmp_path, PASSING, [item(FAILING)])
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
SUPPORT = """# concern: shared pieces of the programs
from __future__ import annotations
from contextlib import contextmanager
from pathlib import Path
import pytest

ROOT = Path(__file__).resolve().parents[2]
NAMES: list[str] = ["a", "b"]

class Box:
    size = 1
    def grow(self) -> int:
        return self.size + 1

@pytest.fixture(autouse=True)
def value():
    return Box()

@contextmanager
def opened(path: Path = ROOT):
    yield path
"""


def test_support_files_are_not_demanded(tmp_path: Path) -> None:
    """A mistaken attempt to run one cannot lock the content either."""
    repo = store_repo(tmp_path, {
        "test_one.py": ONE, "helpers.py": SUPPORT, "conftest.py": SUPPORT,
        "__init__.py": "# concern: marks the package\n"})
    one = item(f"{PROBES}/test_one.py")
    mistaken = finalize(repo, review_input(
        tmp_path, PASSING, [item(f"{PROBES}/helpers.py"), one]))
    assert mistaken.returncode == 1

    result = finalize(repo, review_input(tmp_path, PASSING, [one]))

    assert result.returncode == 0, result.stderr


@pytest.mark.parametrize("name, body", [
    ("conftest.py", "def test_it():\n    assert True\n"),
    ("__init__.py", "class TestIt:\n    def check(self):\n        assert True\n"),
    ("cases.py", "import unittest\nclass Cases(unittest.TestCase):\n    pass\n"),
    ("shared.py", "from base import test_shared\n"),
    ("shared.py", "from base import *\n"),
    ("alias.py", "from base import attack\ntest_alias = attack\n"),
    ("script.py", "def attack():\n    assert True\nif __name__ == '__main__':\n    attack()\n"),
    ("script.py", "assert True\n"),
    ("script.py", "def attack():\n    assert True\n_ = attack()\n"),
    ("script.py", "def run(f):\n    f()\n@run\ndef attack():\n    assert True\n"),
    ("script.py", "from base import attack as Path\n_ = Path('x')\n"),
    ("script.py", "def attack(value=print(1)):\n    assert True\n"),
    ("script.py", "class Attack:\n    assert True\n"),
    ("script.py", "def broken(:\n"),
], ids=["conftest-test", "init-test-class", "unittest-case", "imported-test", "star-import",
        "assigned-test", "main-block", "bare-assert", "assigned-call", "running-decorator",
        "shadowed-path", "default-call", "class-body", "unparseable"])
def test_a_file_that_could_check_something_stays_demanded(
    tmp_path: Path, name: str, body: str,
) -> None:
    repo = store_repo(tmp_path, {"test_one.py": ONE, name: f"# concern: a defect\n{body}"})

    result = finalize(repo, review_input(tmp_path, PASSING, [item(f"{PROBES}/test_one.py")]))

    assert result.returncode == 1
    assert f"missing: {PROBES}/{name} " in result.stderr


def test_custom_pytest_names_leave_no_file_exempt(tmp_path: Path) -> None:
    """Under custom collection names any function may be a test."""
    repo = store_repo(tmp_path, {
        "test_one.py": ONE, "pytest.ini": "[pytest]\npython_functions = check_*\n",
        "checks.py": "# concern: a defect\ndef check_it():\n    assert True\n"})

    result = finalize(repo, review_input(tmp_path, PASSING, [item(f"{PROBES}/test_one.py")]))

    assert result.returncode == 1
    assert f"missing: {PROBES}/checks.py " in result.stderr


@pytest.mark.parametrize("content", ["{broken",'{"a": 1}', "[1]", None],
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
