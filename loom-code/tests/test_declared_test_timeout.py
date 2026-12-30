"""`test-timeout` in KICKOFF-DEFAULTS.md sets how long one test command may run,
in `package-tests` and `finalize-review` alike."""
from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

import pytest

from test_selection_finalize import (
    CHANGE, CHECKER, PASSING, commit_all, finalize, make_repo, review_input,
)

SLEEPS = "python3 sleeps.py"
KICKOFF = "docs/loom/KICKOFF-DEFAULTS.md"
HINT = "- test-timeout: <seconds> — <reason> (<date>)"


def timed_repo(tmp_path: Path, declared: str | None, seconds: float) -> Path:
    """A repo whose suite sleeps `seconds` after leaving a trace that it ran."""
    repo = make_repo(tmp_path, SLEEPS)
    trace = tmp_path / "ran"
    (repo / "sleeps.py").write_text(
        f"import pathlib, time\npathlib.Path({str(trace)!r}).touch()\ntime.sleep({seconds})\n",
        encoding="utf-8")
    if declared is not None:
        with (repo / KICKOFF).open("a", encoding="utf-8") as handle:
            handle.write(f"- test-timeout: {declared}\n")
    commit_all(repo, "suite")
    return repo


def run(command: str, repo: Path, tmp_path: Path, env: dict | None = None):
    if command == "finalize-review":
        adversarial = [{"no_program": "every attack held"}]
        return finalize(repo, review_input(tmp_path, PASSING, adversarial), env)
    return subprocess.run(
        [sys.executable, str(CHECKER), "package-tests", CHANGE],
        capture_output=True, text=True, cwd=str(repo), env=dict(os.environ, **(env or {})),
    )


BOTH = pytest.mark.parametrize("command", ["package-tests", "finalize-review"])


@BOTH
def test_suite_over_declared_limit_fails_and_says_how_to_raise_it(
    tmp_path: Path, command: str,
) -> None:
    repo = timed_repo(tmp_path, "1 — short (2026-12-30)", 30)
    result = run(command, repo, tmp_path)
    assert result.returncode == 1, result.stderr
    assert (tmp_path / "ran").exists()
    output = result.stdout + result.stderr
    assert "1 seconds" in output and KICKOFF in output and HINT in output


@BOTH
@pytest.mark.parametrize("declared", ["ten", "0", "-5", "1.5", "", "— no value", "1" * 30])
def test_invalid_limit_stops_before_the_suite_starts(
    tmp_path: Path, command: str, declared: str,
) -> None:
    repo = timed_repo(tmp_path, declared, 0)
    result = run(command, repo, tmp_path)
    assert result.returncode == 1, result.stderr
    assert not (tmp_path / "ran").exists()
    output = result.stdout + result.stderr
    assert f"`{declared}`" in output and HINT in output


def test_early_input_check_reports_an_invalid_limit(tmp_path: Path) -> None:
    """`--check` runs no command, so only its own validation can report this."""
    repo = timed_repo(tmp_path, "ten", 0)
    supplied = review_input(tmp_path, PASSING, [{"no_program": "every attack held"}])
    result = finalize(repo, supplied, extra=("--check",))
    assert result.returncode == 1 and "finalize.test-timeout" in result.stderr, result.stderr


@BOTH
def test_environment_variable_no_longer_sets_the_limit(tmp_path: Path, command: str) -> None:
    """Without the setting the default applies, whatever the old variable says."""
    repo = timed_repo(tmp_path, None, 2)
    result = run(command, repo, tmp_path, {"LOOM_PROBE_RUN_TIMEOUT": "1"})
    assert (tmp_path / "ran").exists()
    assert result.returncode == 0, result.stderr


def test_default_and_declared_values(tmp_path: Path) -> None:
    from loom_checker.probes import declared_test_timeout

    assert declared_test_timeout(tmp_path) == 600
    path = tmp_path / KICKOFF
    path.parent.mkdir(parents=True)
    path.write_text("- test-timeout: 1500 — slow suite (2026-12-30)\n", encoding="utf-8")
    assert declared_test_timeout(tmp_path) == 1500
