"""The checker-run package suite and the record finalize-review may reuse.

`package-tests <change-id>` runs the declared package command itself and,
only on a clean pass over unchanged content, leaves a MAC-bound record that
`matching_suite_run` hands back; an agent's own claim never produces one.
"""
# concern: A failing, moved or dirty run must never leave a reusable record.
# concern: An edited or handwritten record must never be accepted as a checker run.
# concern: A stopped checker must not leave the suite running.
from __future__ import annotations

import json
import os
import signal
import subprocess
import sys
import time
from pathlib import Path

import pytest

from loom_checker import attestation as attestation_module
from loom_checker import verification
from loom_checker.command_handlers import package_tests as package_tests_module
from loom_checker.command_handlers.package_tests import matching_suite_run
from test_selection_finalize import PASSING, reviewed, skip_acceptance_test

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
    skip_acceptance_test(repo, CHANGE)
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


@pytest.mark.parametrize("command, number", [
    ("python3 runner.py", signal.SIGTERM),
    ("python3 runner.py", signal.SIGQUIT),  # Ctrl-\ reaches only the checker's group.
    ("bash quiet.sh", signal.SIGTERM),  # The shell dies first and its output ends with it.
])
def test_terminated_checker_lets_the_suite_stop_its_own_sessions(
    tmp_path: Path, command: str, number: int,
) -> None:
    """The suite has its own session, so only the checker can pass a signal on;
    a runner like ours then needs time to stop the sessions it started."""
    repo = make_repo(tmp_path, command)
    (repo / "quiet.sh").write_text("python3 runner.py >/dev/null 2>&1\nexit $?\n", encoding="utf-8")
    beats = tmp_path / "beats"
    (repo / "suite.py").write_text(
        f"import time\nfor _ in range(150):\n    open({str(beats)!r}, 'a').write('.')\n"
        "    time.sleep(0.1)\n", encoding="utf-8")
    (repo / "runner.py").write_text(
        "import signal, subprocess, sys, time\n"
        "child = subprocess.Popen([sys.executable, 'suite.py'], start_new_session=True)\n"
        "def stop(*_):\n    time.sleep(1)\n    child.kill()\n    sys.exit(1)\n"
        "signal.signal(signal.SIGTERM, stop)\nchild.wait()\n", encoding="utf-8")
    git(repo, "add", ".")
    git(repo, "commit", "-q", "-m", "runner")
    checker = subprocess.Popen(
        [sys.executable, str(CHECKER), "package-tests", CHANGE], cwd=str(repo),
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
    while not beats.exists() and checker.poll() is None:
        time.sleep(0.05)
    os.killpg(checker.pid, number)
    code = checker.wait(timeout=30)
    at_return = beats.stat().st_size
    time.sleep(0.5)
    assert beats.stat().st_size == at_return, "the suite kept running after the stop"
    assert code == 128 + number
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
    for forged in (edited, handwritten, dict(handwritten, mac="0" * 64), dict(genuine, mac="é")):
        path.write_text(json.dumps(forged), encoding="utf-8")
        assert matching_suite_run(repo, CHANGE, head, PASS_COMMAND) is None


COUNTED = "python3 count.py"
NO_PROGRAM = {"no_program": "every attack failed and no repository test covers it"}


def make_walk_repo(tmp_path: Path, monkeypatch) -> tuple[Path, Path]:
    """A feature branch whose package suite appends one line per execution
    to a counter outside the repo, and fails when SUITE_FAIL is set."""
    counter = tmp_path / "suite-executions.txt"
    monkeypatch.setenv("SUITE_COUNTER", str(counter))
    monkeypatch.delenv("SUITE_FAIL", raising=False)
    repo = make_repo(tmp_path, COUNTED)
    git(repo, "checkout", "-q", "-b", "feature")
    (repo / "count.py").write_text(
        "import os\n"
        "open(os.environ['SUITE_COUNTER'], 'a').write('run\\n')\n"
        "assert not os.environ.get('SUITE_FAIL')\n", encoding="utf-8")
    git(repo, "add", ".")
    git(repo, "commit", "-q", "-m", "feature")
    return repo, counter


def executions(counter: Path) -> int:
    return len(counter.read_text(encoding="utf-8").splitlines()) if counter.exists() else 0


def finalize(repo: Path, tmp_path: Path) -> subprocess.CompletedProcess:
    path = tmp_path / "review-input.json"
    path.write_text(json.dumps({"verdicts": reviewed(repo, PASSING), "findings": [],
                                "adversarial": [NO_PROGRAM]}),
                    encoding="utf-8")
    return subprocess.run(
        [sys.executable, str(CHECKER), "finalize-review", CHANGE, "--input", str(path)],
        capture_output=True, text=True, cwd=str(repo),
    )


def package_run(repo: Path) -> dict:
    return json.loads((repo / f"docs/loom/{CHANGE}/attestation.json").read_text(encoding="utf-8"))["executions"][0]


def test_finalize_reuses_matching_run(tmp_path: Path, monkeypatch) -> None:
    """A1/A3/A5 positive and A4 new-attestation-publishes: one execution in
    the whole walk, and the attestation names the reused run and validates."""
    repo, counter = make_walk_repo(tmp_path, monkeypatch)
    assert package_tests(repo).returncode == 0
    head = git(repo, "rev-parse", "HEAD")
    [record_path] = records(repo)
    record = json.loads(record_path.read_text(encoding="utf-8"))

    result = finalize(repo, tmp_path)

    assert result.returncode == 0, result.stderr
    assert executions(counter) == 1
    assert f"reused the package suite run at {head}" in result.stderr
    assert "finalize-review: package-tests started" not in result.stderr
    assert package_run(repo) == {
        "kind": "package-tests", "command": COUNTED, "artifact": "", "result": "pass",
        "command_digest": record["command_digest"],
        "reused_run": {"head_sha": head, "ran_at": record["ran_at"],
                       "content_digest": record["content_digest"]},
    }
    git(repo, "add", ".")
    git(repo, "commit", "-q", "-m", "publish attestation")
    assert verification.verification_status(repo, CHANGE, base="main") == "valid"


@pytest.mark.parametrize("variant, expected", [
    ("no-record", 1), ("content-change", 2), ("command-change", 2), ("forged-record", 2),
])
def test_finalize_executes_without_matching_run(
    tmp_path: Path, monkeypatch, variant: str, expected: int,
) -> None:
    """A1/A3 negative, A2 positive/boundary, A5 changed-walk-reruns and A4
    old-attestation-validates: no reusable record means the suite executes."""
    repo, counter = make_walk_repo(tmp_path, monkeypatch)
    if variant != "no-record":
        assert package_tests(repo).returncode == 0
        [record_path] = records(repo)
        genuine = json.loads(record_path.read_text(encoding="utf-8"))
    if variant == "content-change":
        (repo / "src.py").write_text("VALUE = 2\n", encoding="utf-8")
        git(repo, "commit", "-qam", "functional change")
    elif variant == "command-change":
        body = {key: value for key, value in genuine.items() if key != "mac"}
        other = "python3 count.py --other"
        package_tests_module._write_record(repo, dict(
            body, command=other, command_digest=attestation_module._command_digest(other)))
    elif variant == "forged-record":
        record_path.write_text(json.dumps(dict(genuine, ran_at="2000-01-01T00:00:00+00:00")),
                               encoding="utf-8")

    result = finalize(repo, tmp_path)

    assert result.returncode == 0, result.stderr
    assert executions(counter) == expected
    assert "reused" not in result.stderr
    assert "reused_run" not in package_run(repo)
    assert attestation_module.validate_attestation(
        repo, git(repo, "rev-parse", "HEAD"), CHANGE,
        json.loads((repo / f"docs/loom/{CHANGE}/attestation.json").read_text(encoding="utf-8")),
    ) == []


def test_forged_record_failing_suite_blocks(tmp_path: Path, monkeypatch) -> None:
    """A3 negative: a tampered record cannot stand in for a failing suite."""
    repo, counter = make_walk_repo(tmp_path, monkeypatch)
    assert package_tests(repo).returncode == 0
    [record_path] = records(repo)
    genuine = json.loads(record_path.read_text(encoding="utf-8"))
    record_path.write_text(json.dumps(dict(genuine, ran_at="2000-01-01T00:00:00+00:00")),
                           encoding="utf-8")
    monkeypatch.setenv("SUITE_FAIL", "1")

    result = finalize(repo, tmp_path)

    assert result.returncode == 1
    assert f"`{COUNTED}` exited 1" in result.stderr
    assert executions(counter) == 2
    assert not (repo / f"docs/loom/{CHANGE}/attestation.json").exists()
