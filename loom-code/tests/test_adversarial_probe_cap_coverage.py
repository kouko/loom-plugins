# concern: the five-program cap and the `concern:` requirement are recomputed
# over a subset of the programs a change actually commits and runs, so both
# halves of `adversarial.proportionate` are escaped by where a program is put
# or what it is named.
# concern: the probe-program count undercounts a program the change really
# produced -- a rename whose source never carried `concern:`, or a local
# diff.renameLimit.
"""Attack `check_adversarial_proportionate` in
`loom-code/scripts/loom_checker/probes.py`.

The rule counts `*.py` files under `docs/loom/<change-id>/evidence/probes/`
and nothing else, while `finalize-review` accepts any `artifact` that merely
exists in the selected commit. Whether those two agree is a property of git's
tree listing and of the finalize predicates, so the cases below build a real
commit and ask both.
"""
from __future__ import annotations

import subprocess
import sys
import tempfile
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "loom-code" / "scripts"))

from loom_checker.helpers import tree_programs  # noqa: E402
from loom_checker.probes import MAX_PROBE_PROGRAMS  # noqa: E402
from loom_checker.probes import check_adversarial_proportionate  # noqa: E402
from loom_checker.probes import graduated_probe_programs  # noqa: E402
from loom_checker.probes import suite_collects  # noqa: E402

CHANGE_ID = "2026-09-23-adversarial-probes-earn-their-place"


def _commit(files: dict[str, str]) -> tuple[Path, str]:
    repo = Path(tempfile.mkdtemp())
    for args in (
        ("init", "-q", "-b", "main", "."),
        ("config", "user.email", "adversary@example.invalid"),
        ("config", "user.name", "adversary"),
    ):
        subprocess.run(["git", *args], cwd=repo, check=True, capture_output=True)
    for name, text in files.items():
        path = repo / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    subprocess.run(["git", "add", "-A"], cwd=repo, check=True, capture_output=True)
    subprocess.run(["git", "commit", "-qm", "x"], cwd=repo, check=True, capture_output=True)
    head = subprocess.run(
        ["git", "rev-parse", "HEAD"], cwd=repo, check=True, capture_output=True, text=True
    ).stdout.strip()
    return repo, head


def test_plain_swift_source_and_tests_are_programs_but_notes_are_not() -> None:
    files = {"src/Model.swift": "struct Model {}\n",
             "checks/ModelTests.swift": "struct ModelTests {}\n",
             "notes/Model.md": "Ordinary nonexecutable documentation.\n"}
    repo, head = _commit(files)
    assert tree_programs(repo, head, files) == {"src/Model.swift", "checks/ModelTests.swift"}
    _git(repo, "checkout", "-q", "-b", "feature")
    _write(repo, {"docs/loom/KICKOFF-DEFAULTS.md": "- package-tests: npm test — fixture\n",
                  "checks/Attack.js": "// concern: unsupported runner must not expand cap discovery\n",
                  "checks/Attack.java": "// concern: unsupported runner must not expand cap discovery\n",
                  "checks/Attack.swift": "// concern: Swift unknown collection remains counted\n"})
    head = _commit_branch(repo)
    assert graduated_probe_programs(repo, head, CHANGE_ID) == ["checks/Attack.swift"]


def test_cap_program_beside_the_expected_directory_is_refused() -> None:
    """`docs/loom/<id>/probes/` looks like the store but is not it."""
    repo, head = _commit({f"docs/loom/{CHANGE_ID}/probes/p0.py": "# concern: stated\nprint(1)\n"})
    assert check_adversarial_proportionate(repo, head, CHANGE_ID) != []


RUNNER_SOURCE = REPO_ROOT / "scripts" / "run_package_tests.py"
SUITE = "loom-code/tests"


def _git(repo: Path, *args: str) -> str:
    return subprocess.run(
        ["git", "-C", str(repo), *args], check=True, capture_output=True, text=True
    ).stdout.strip()


def _write(repo: Path, files: dict[str, str]) -> None:
    for name, text in files.items():
        path = repo / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")


def _probe(index: int) -> str:
    """A concern-bearing probe with enough distinct body that two of them are
    not similar to each other in git's rename sense."""
    body = "".join(f"    assert {index} * {line} == {index * line}\n" for line in range(1, 30))
    return f"# concern: defect class {index}\ndef test_probe_{index}() -> None:\n{body}"


def _branch(base: dict[str, str]) -> Path:
    """A repo whose trunk holds the runner plus `base`, checked out on a
    feature branch with nothing committed on it yet."""
    repo = Path(tempfile.mkdtemp())
    _git(repo, "init", "-q", "-b", "main")
    _git(repo, "config", "user.email", "adversary@example.invalid")
    _git(repo, "config", "user.name", "adversary")
    _write(repo, {
        "scripts/run_package_tests.py": RUNNER_SOURCE.read_text(encoding="utf-8"),
        f"{SUITE}/test_anchor.py": "def test_anchor() -> None:\n    assert True\n",
        **base,
    })
    _git(repo, "add", "-A")
    _git(repo, "commit", "-qm", "base")
    _git(repo, "checkout", "-q", "-b", "feature")
    return repo


def _commit_branch(repo: Path) -> str:
    _git(repo, "add", "-A")
    _git(repo, "commit", "-qm", "branch")
    return _git(repo, "rev-parse", "HEAD")


def test_moved_and_rewritten_into_a_new_probe_is_counted() -> None:
    """Acceptance 2 negative: a move whose content falls below git's default
    rename similarity (50%) is a removal plus a new probe, and counts."""
    repo = _branch({"loom-code/scripts/test_probe_0.py": _probe(0)})
    _git(repo, "mv", "loom-code/scripts/test_probe_0.py", f"{SUITE}/test_probe_0.py")
    _write(repo, {f"{SUITE}/test_probe_0.py": _probe(99)})
    head = _commit_branch(repo)
    assert graduated_probe_programs(repo, head, CHANGE_ID) == [f"{SUITE}/test_probe_0.py"]


def test_moved_with_a_small_edit_is_still_a_move() -> None:
    """At or above git's default 50% similarity the pair stays a rename."""
    repo = _branch({"loom-code/scripts/test_probe_0.py": _probe(0)})
    _git(repo, "mv", "loom-code/scripts/test_probe_0.py", f"{SUITE}/test_probe_0.py")
    _write(repo, {f"{SUITE}/test_probe_0.py": _probe(0) + "    assert True\n"})
    head = _commit_branch(repo)
    assert graduated_probe_programs(repo, head, CHANGE_ID) == []


def test_a_copied_probe_under_a_new_name_is_counted() -> None:
    """Acceptance 2 boundary: a copy whose original stays on the branch is a
    new program; only a pair whose old path left the branch is a move."""
    repo = _branch({f"{SUITE}/test_probe_0.py": _probe(0)})
    _write(repo, {f"{SUITE}/test_probe_copy.py": _probe(0)})
    head = _commit_branch(repo)
    assert graduated_probe_programs(repo, head, CHANGE_ID) == [f"{SUITE}/test_probe_copy.py"]


def test_runner_root_target_collects_tests_but_respects_ignore() -> None:
    repo = _branch({})
    runner = repo / "scripts/run_package_tests.py"
    runner.write_text(
        "def loom_family_commands(repo):\n"
        "    return [['python3', '-m', 'pytest', '.', '--ignore=tests/local']]\n",
        encoding="utf-8",
    )
    kept = "tests/test_probe.py"
    ignored = "tests/local/test_probe.py"
    _write(repo, {kept: _probe(1), ignored: _probe(2)})
    head = _commit_branch(repo)

    assert suite_collects(repo, kept)
    assert not suite_collects(repo, ignored)
    assert graduated_probe_programs(repo, head, CHANGE_ID) == [kept]


PLAIN_TEST = "def test_plain() -> None:\n" + "".join(
    f"    assert {n} + {n} == {2 * n}\n" for n in range(1, 30)
)


def test_a_rename_from_a_plain_test_is_counted() -> None:
    """A deleted plain test (never a probe: no `concern:` line) replaced under
    a new name by a concern-bearing probe that reuses its body is a new probe
    program, although git pairs the two as a rename."""
    repo = _branch({f"{SUITE}/test_plain.py": PLAIN_TEST})
    _git(repo, "rm", "-q", f"{SUITE}/test_plain.py")
    new_probe = f"{SUITE}/test_new_probe.py"
    _write(repo, {new_probe: "# concern: a new defect class\n" + PLAIN_TEST
                  + "\n\ndef test_new_case() -> None:\n    assert True\n"})
    head = _commit_branch(repo)
    assert graduated_probe_programs(repo, head, CHANGE_ID) == [new_probe]


def test_the_move_pairing_ignores_the_local_rename_limit() -> None:
    """More edited moves than the cap allows stay moves under
    `diff.renameLimit=1`: the pairing pins its own limit, so the count is the
    same on every machine."""
    moves = MAX_PROBE_PROGRAMS + 1
    old = {f"loom-code/scripts/test_old_{i}.py": _probe(i) for i in range(moves)}
    repo = _branch(old)
    _git(repo, "config", "diff.renameLimit", "1")
    for i in range(moves):
        _git(repo, "mv", f"loom-code/scripts/test_old_{i}.py", f"{SUITE}/test_new_{i}.py")
        _write(repo, {f"{SUITE}/test_new_{i}.py": _probe(i) + "    assert True\n"})
    head = _commit_branch(repo)
    assert graduated_probe_programs(repo, head, CHANGE_ID) == []


if __name__ == "__main__":
    raise SystemExit(pytest.main([__file__, "-q"]))
