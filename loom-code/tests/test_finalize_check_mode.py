"""`finalize-review --check` validates a planned review input, running nothing.

It reports every problem in one run, before any reviewer is dispatched, with
the same rules the real run applies.
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest

from test_selection_finalize import CHANGE
from test_selection_finalize import CHECKER
from test_selection_finalize import PASSING
from test_selection_finalize import commit_all
from test_selection_finalize import finalize
from test_selection_finalize import make_repo
from test_selection_finalize import no_host_session  # noqa: F401
from test_selection_finalize import review_input

PROBES = f"docs/loom/{CHANGE}/evidence/probes"
MARKING = f"{PROBES}/marking.py"
JAVA = f"{PROBES}/AttackTest.java"
SWIFT = f"{PROBES}/AttackTest.swift"
RUN_MARKING = {"command": f"python3 {MARKING}", "artifact": MARKING}
RUN_JAVA = {"command": f"custom-runner {JAVA}", "artifact": JAVA}
RUN_SWIFT = {"command": "native-xcresult", "artifact": SWIFT,
             "native_result": {"bundle": "/none.xcresult", "target": "T", "test_id": "a/b"}}


def planned(vendor: str, lens: str = "code", reviewer: str | None = None) -> dict:
    return {"reviewer": reviewer or f"{vendor}-1", "vendor": vendor, "lens": lens}


def check(repo: Path, input_path: Path) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(CHECKER), "finalize-review", CHANGE,
         "--input", str(input_path), "--check"],
        capture_output=True, text=True, cwd=str(repo),
    )


def marking_repo(tmp_path: Path, outside: bool = False) -> tuple[Path, Path]:
    """A change whose suite and program each leave a mark when they run."""
    marks = tmp_path / "marks"
    marks.mkdir()
    repo = make_repo(tmp_path, "python3 suite.py")
    (repo / "suite.py").write_text(f"open({str(marks / 'suite')!r}, 'w')\n", encoding="utf-8")
    (repo / PROBES).mkdir(parents=True)
    (repo / MARKING).write_text(
        f"# concern: a defect\nopen({str(marks / 'program')!r}, 'w')\n", encoding="utf-8")
    for path in (JAVA, SWIFT):
        (repo / path).write_text("// concern: a defect\n", encoding="utf-8")
    if outside:
        (repo / f"docs/loom/{CHANGE}/plan.md").write_text(
            "## Risks\n- user-decided — second-vendor selection-confirmed: codex\n",
            encoding="utf-8")
    commit_all(repo, "programs")
    return repo, marks


def test_check_mode_valid_input_passes(tmp_path: Path) -> None:
    repo, marks = marking_repo(tmp_path, outside=True)
    reviewers = [planned("anthropic"), dict(planned("openai"), verdict="NEEDS_REVISION")]

    result = check(repo, review_input(
        tmp_path, reviewers, [RUN_MARKING, RUN_JAVA, RUN_SWIFT]))

    assert result.returncode == 0, result.stderr
    assert "Nothing was executed" in result.stdout
    assert "This is not review evidence." in result.stdout
    notices = [line for line in result.stdout.splitlines() if line.startswith("NOTICE: ")]
    assert [path for path in (MARKING, JAVA, SWIFT)
            if any(path in line for line in notices)] == [JAVA, SWIFT]
    assert result.stderr == ""
    assert list(marks.iterdir()) == []
    assert not (repo / f"docs/loom/{CHANGE}/attestation.json").exists()
    assert not (repo / ".git/loom").exists()


@pytest.mark.parametrize("reviewers, reasons", [
    ([planned("anthropic", "code"), planned("openai", "docs")], ["same review lens"]),
    ([planned("anthropic", ""), planned("openai", "")], ["same review lens"]),
    ([planned("anthropic", "vibes"), planned("openai", "vibes")], ["unknown review lens 'vibes'"]),
    ([planned("openai", reviewer="a"), planned("openai", reviewer="b")],
     ["no distinct incumbent", "exactly one attributed verdict"]),
    ([planned("anthropic")],
     ["two distinct reviewers are required", "selected outside vendor has no reviewer"]),
], ids=["mixed-lens", "blank-lens", "unknown-lens", "no-incumbent", "too-few-and-no-outside"])
def test_check_mode_mixed_lens_refused(
    tmp_path: Path, reviewers: list, reasons: list[str],
) -> None:
    repo, marks = marking_repo(tmp_path, outside=True)

    result = check(repo, review_input(tmp_path, reviewers, [RUN_MARKING, RUN_JAVA, RUN_SWIFT]))

    assert result.returncode == 1
    blocks = [line for line in result.stderr.splitlines() if line.startswith("BLOCK ")]
    assert len(blocks) == len(reasons), result.stderr
    assert all(any(reason in line for line in blocks) for reason in reasons), result.stderr
    assert "Nothing was executed" not in result.stdout
    assert list(marks.iterdir()) == []


def test_check_mode_reports_every_program_problem_at_once(tmp_path: Path) -> None:
    repo, marks = marking_repo(tmp_path)
    styled, plain = f"{PROBES}/test_styled.py", f"{PROBES}/plain.py"
    (repo / styled).write_text("# concern: x\ndef test_it():\n    assert True\n", encoding="utf-8")
    (repo / plain).write_text("print(1)\n", encoding="utf-8")
    commit_all(repo, "two more programs")
    bad = [
        "text",
        {"command": f"python3 {MARKING}"},
        {"command": f"python3 other.py # {MARKING}", "artifact": MARKING},
        {"command": f"echo {MARKING}", "artifact": MARKING},
        {"command": f"python3 {MARKING} | cat", "artifact": MARKING},
        {"command": f"go test ./{PROBES}", "artifact": MARKING},
        {"command": f"python3 {PROBES}/gone.py", "artifact": f"{PROBES}/gone.py"},
        {"command": "python3 feature.py", "artifact": "feature.py"},
        {"command": f"python3 {styled}", "artifact": styled},
        {"command": f"python3 {plain}", "artifact": plain},
        {"command": f"python3 {PROBES}/a.py", "artifact": f"{PROBES}/a\0.py"},
        {"command": f"python3 {PROBES}/b.py", "artifact": f"{PROBES}/b\ud800.py"},
        {"command": f"custom\ud800 {JAVA}", "artifact": JAVA},
        {"no_program": "none found"},
    ]

    result = check(repo, review_input(tmp_path, PASSING, bad))

    assert result.returncode == 1
    for reason in (
        "malformed adversarial input", "needs command and artifact", "must name its artifact",
        "must execute the artifact directly", "shell metacharacters", "not in its accepted form",
        "must exist in the selected commit", "must be committed under",
        "defines pytest tests that a bare python run never calls",
        f"{plain} carries no non-empty `concern:`", "6 probe programs",
        "a no-program outcome contradicts", f"missing: {JAVA}, {SWIFT}",
        "a\\x00.py' holds a control character", "b\\ud800.py' holds a control character",
        f"'custom\\ud800 {JAVA}' holds a control character",
    ):
        assert reason in result.stderr, reason
    assert list(marks.iterdir()) == []


def test_check_mode_reports_a_program_that_failed_on_this_content(tmp_path: Path) -> None:
    """The check reads the failed list the real run left, and adds nothing."""
    repo = make_repo(tmp_path)
    path = repo / PROBES / "failing.py"
    path.parent.mkdir(parents=True)
    path.write_text("# concern: a defect\nassert False\n", encoding="utf-8")
    commit_all(repo, "a failing program")
    failing = f"{PROBES}/failing.py"
    supplied = review_input(tmp_path, PASSING, [
        {"command": f"python3 {failing}", "artifact": failing}])
    assert finalize(repo, supplied).returncode == 1
    [recorded] = (repo / ".git/loom/failed-programs").iterdir()

    assert check(repo, supplied).returncode == 0
    dropped = check(repo, review_input(tmp_path, PASSING, []))

    assert dropped.returncode == 1
    assert f"{failing} ran and did not pass on this same content" in dropped.stderr
    assert json.loads(recorded.read_text(encoding="utf-8")) == [failing]
