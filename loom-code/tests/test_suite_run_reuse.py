"""The checker-run package suite and the record finalize-review may reuse.

`package-tests <change-id>` runs the declared package command itself and,
only on a clean pass over unchanged content, leaves a MAC-bound record that
`matching_suite_run` hands back; an agent's own claim never produces one.
"""
# concern: A failing, moved or dirty run must never leave a reusable record.
# concern: An edited or handwritten record must never be accepted as a checker run.
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest

from loom_checker.command_handlers.package_tests import matching_suite_run

CHECKER = Path(__file__).resolve().parents[1] / "scripts" / "loom_checker.py"
CHANGE = "2026-12-07-example"
PASS_COMMAND = "python3 -c pass"


def git(repo: Path, *args: str) -> str:
    return subprocess.run(
        ["git", "-C", str(repo), *args], capture_output=True, text=True, check=True
    ).stdout.strip()


def make_repo(tmp_path: Path, package: str = PASS_COMMAND) -> Path:
    repo = tmp_path / "repo"
    repo.mkdir()
    git(repo, "init", "-q", "-b", "main")
    git(repo, "config", "user.email", "t@example.com")
    git(repo, "config", "user.name", "T")
    (repo / "src.py").write_text("VALUE = 1\n", encoding="utf-8")
    kickoff = repo / "docs/loom/KICKOFF-DEFAULTS.md"
    kickoff.parent.mkdir(parents=True)
    kickoff.write_text(f"- package-tests: {package} — fixture (2026-12-07)\n", encoding="utf-8")
    git(repo, "add", ".")
    git(repo, "commit", "-q", "-m", "base")
    return repo


def package_tests(repo: Path) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(CHECKER), "package-tests", CHANGE],
        capture_output=True, text=True, cwd=str(repo),
    )


def records(repo: Path) -> list[Path]:
    return sorted((repo / ".git/loom/suite-runs").glob("*.json"))


def test_clean_pass_writes_record(tmp_path: Path) -> None:
    repo = make_repo(tmp_path)
    result = package_tests(repo)
    assert result.returncode == 0, result.stderr
    [path] = records(repo)
    record = json.loads(path.read_text(encoding="utf-8"))
    assert record["change_id"] == CHANGE
    assert record["head_sha"] == git(repo, "rev-parse", "HEAD")
    assert record["command"] == PASS_COMMAND
    assert record["result"] == "pass"
    assert path.stem == record["content_digest"]


def test_failing_suite_writes_none(tmp_path: Path) -> None:
    repo = make_repo(tmp_path, "python3 -c 'assert False'")
    result = package_tests(repo)
    assert result.returncode == 1
    assert "exited 1" in result.stderr and "AssertionError" in result.stderr
    assert records(repo) == []


def test_rerun_replaces_record(tmp_path: Path) -> None:
    repo = make_repo(tmp_path)
    assert package_tests(repo).returncode == 0
    [path] = records(repo)
    path.write_text("{}", encoding="utf-8")
    assert package_tests(repo).returncode == 0
    assert records(repo) == [path]
    head = git(repo, "rev-parse", "HEAD")
    assert matching_suite_run(repo, CHANGE, head, PASS_COMMAND) is not None


@pytest.mark.parametrize("variant", ["dirty-tree", "moved-head"])
def test_dirty_tree_or_moved_head_writes_none(tmp_path: Path, variant: str) -> None:
    if variant == "dirty-tree":
        repo = make_repo(tmp_path)
        (repo / "src.py").write_text("VALUE = 2\n", encoding="utf-8")
        expected_exit = 2
    else:
        repo = make_repo(tmp_path, "git commit -q --allow-empty -m moved")
        expected_exit = 1
    result = package_tests(repo)
    assert result.returncode == expected_exit, result.stderr
    assert records(repo) == []


def test_intact_record_verifies(tmp_path: Path) -> None:
    repo = make_repo(tmp_path)
    assert package_tests(repo).returncode == 0
    head = git(repo, "rev-parse", "HEAD")
    record = matching_suite_run(repo, CHANGE, head, PASS_COMMAND)
    assert record is not None and record["head_sha"] == head
    assert matching_suite_run(repo, CHANGE, head, "python3 -c 'pass'") is None


def test_edited_or_handwritten_record_rejected(tmp_path: Path) -> None:
    repo = make_repo(tmp_path)
    assert package_tests(repo).returncode == 0
    head = git(repo, "rev-parse", "HEAD")
    [path] = records(repo)
    genuine = json.loads(path.read_text(encoding="utf-8"))
    edited = dict(genuine, ran_at="2000-01-01T00:00:00+00:00")
    handwritten = {key: value for key, value in genuine.items() if key != "mac"}
    for forged in (edited, handwritten, dict(handwritten, mac="0" * 64)):
        path.write_text(json.dumps(forged), encoding="utf-8")
        assert matching_suite_run(repo, CHANGE, head, PASS_COMMAND) is None
