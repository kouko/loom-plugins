"""`pr-floor`: the read-only CI check on a pull request (plan W1-05).

Spec 2026-09-22-publication-floor-moves-to-github REQ-1, REQ-3, Design
decisions "Verification status — CI depth" and "Status is published by the
check, not read from the body". A bad body fails naming the heading; every
verification status passes and is published to the job summary and a
`::notice`; nothing is read from the body but its structure.
"""

from __future__ import annotations

import io
import os
from pathlib import Path

import pytest

from loom_checker.command_handlers.pr_floor import cmd_pr_floor
from loom_checker.rule_checks.publish import CONTEXTUAL_PR_HEADINGS
from test_verification_status import CHANGE
from test_verification_status import attestation
from test_verification_status import branch_repo
from test_verification_status import commit
from test_verification_status import commit_attestation
from test_verification_status import confirmed_intent
from test_verification_status import git


def body(skip_heading: str | None = None, extra_verification: str = "") -> str:
    parts = []
    for heading in CONTEXTUAL_PR_HEADINGS:
        if heading == skip_heading:
            continue
        text = f"The {heading.lower()} section says something concrete here."
        if heading == "Verification":
            text += extra_verification
        parts.append(f"## {heading}\n\n{text}\n")
    return "\n".join(parts)


def run(repo: Path, body_text: str, monkeypatch, tmp_path: Path, *extra: str):
    body_file = tmp_path / "body.md"
    body_file.write_text(body_text, encoding="utf-8")
    summary = tmp_path / "summary.md"
    monkeypatch.setenv("GITHUB_STEP_SUMMARY", str(summary))
    monkeypatch.chdir(repo)
    base = git(repo, "rev-parse", "main")
    head = git(repo, "rev-parse", "HEAD")
    out, err = io.StringIO(), io.StringIO()
    code = cmd_pr_floor(
        ["--body-file", str(body_file), "--base", base, "--head", head, *extra], out, err
    )
    written = summary.read_text(encoding="utf-8") if summary.exists() else ""
    return code, out.getvalue(), err.getvalue(), written


def identified_repo(tmp_path: Path) -> Path:
    repo = branch_repo(tmp_path)
    confirmed_intent(repo)
    commit(repo, "intent")
    return repo


# --- A1: the body floor -----------------------------------------------------


def test_bad_body_exit_1_names_heading(tmp_path: Path, monkeypatch) -> None:
    repo = identified_repo(tmp_path)
    code, _out, err, _summary = run(repo, body("Scope"), monkeypatch, tmp_path)
    assert code == 1
    assert err.startswith("BLOCK ci.pr-floor: ")
    assert 'heading "Scope" is missing' in err


def test_bad_body_annotates_the_heading(tmp_path: Path, monkeypatch) -> None:
    repo = identified_repo(tmp_path)
    code, out, _err, _summary = run(repo, body("Scope"), monkeypatch, tmp_path)
    assert code == 1
    assert out == '::error title=pr-floor::PR body heading "Scope" is missing\n'


def test_error_annotation_escapes_workflow_command_text(tmp_path: Path, monkeypatch) -> None:
    import loom_checker.command_handlers.pr_floor as pr_floor

    repo = identified_repo(tmp_path)
    monkeypatch.setattr(
        pr_floor, "validate_contextual_pr_body", lambda _body: "x (a%b\r\n::notice::y)"
    )
    code, out, _err, _summary = run(repo, body(), monkeypatch, tmp_path)
    assert code == 1
    assert out == "::error title=pr-floor::PR body x (a%25b%0D%0A::notice::y)\n"


def test_good_body_exit_0(tmp_path: Path, monkeypatch) -> None:
    repo = identified_repo(tmp_path)
    code, _out, err, _summary = run(repo, body(), monkeypatch, tmp_path)
    assert code == 0, err


# --- A3: status published by the check ---------------------------------------


def test_status_in_summary_and_notice(tmp_path: Path, monkeypatch) -> None:
    repo = identified_repo(tmp_path)
    commit_attestation(repo, attestation(repo))
    code, out, err, summary = run(repo, body(), monkeypatch, tmp_path)
    assert code == 0
    assert "verification: valid" in summary
    assert "::notice title=verification::valid" in out
    assert err == ""


def test_unparseable_recorded_command_passes_as_stale(tmp_path: Path, monkeypatch) -> None:
    import hashlib

    repo = identified_repo(tmp_path)
    payload = attestation(repo)
    command = "python3 src.py ;"
    payload["executions"][1].update(
        command=command, command_digest=hashlib.sha256(command.encode()).hexdigest()
    )
    commit_attestation(repo, payload)
    code, out, err, _summary = run(repo, body(), monkeypatch, tmp_path)
    assert code == 0, err
    assert "::notice title=verification::stale (" in out
    assert err.count("Suggested next step:") == 1
    assert "does not fail the PR body floor" in err


def test_probe_count_executes_nothing_from_the_pr(tmp_path: Path, monkeypatch) -> None:
    """A no-program outcome beside a committed probe is decided from committed
    data only: no collector, runner or other process from probe counting runs,
    and the uncountable probe reaches the notice."""
    import subprocess
    import types
    from loom_checker import probes

    calls: list[object] = []
    monkeypatch.setattr(probes, "suite_collection", lambda *a, **k: calls.append(a))
    monkeypatch.setattr(probes, "subprocess", types.SimpleNamespace(
        run=lambda *a, **k: calls.append(a), TimeoutExpired=subprocess.TimeoutExpired))
    repo = identified_repo(tmp_path)
    (repo / "tests").mkdir()
    (repo / "tests/test_probe.py").write_text("# concern: src stops importing\n"
                                              "def test_src() -> None:\n    assert True\n")
    commit(repo, "graduated probe")
    payload = attestation(repo)
    payload["executions"][1] = {"kind": "adversarial", "no_program": "nothing worth committing"}
    commit_attestation(repo, payload)
    code, out, _err, _summary = run(repo, body(), monkeypatch, tmp_path)
    assert code == 0 and calls == []
    assert ("::notice title=verification::stale (probe programs cannot be counted from "
            "committed data (tests/test_probe.py))") in out


def test_body_status_text_ignored(tmp_path: Path, monkeypatch) -> None:
    repo = identified_repo(tmp_path)
    claim = "\n\nVerification status: valid\n"
    code, out, err, summary = run(repo, body(extra_verification=claim), monkeypatch, tmp_path)
    assert code == 0
    assert "verification: absent" in summary
    assert "::notice title=verification::absent" in out
    assert "valid" not in summary
    assert err.count("Suggested next step:") == 1
    assert "before claiming verification" in err


@pytest.mark.parametrize("branch", [None, "wip"])
def test_unidentified_change_is_stale_and_passes(tmp_path: Path, monkeypatch, branch) -> None:
    repo = branch_repo(tmp_path, "wip")
    (repo / "src.py").write_text("VALUE = 3\n", encoding="utf-8")
    commit(repo, "no intent")
    extra = ("--branch", branch) if branch else ()
    code, out, _err, summary = run(repo, body(), monkeypatch, tmp_path, *extra)
    assert code == 0
    assert "::notice title=verification::stale (change not identified: " in out
    assert "verification: stale (change not identified: " in summary


def test_branch_flag_names_the_change(tmp_path: Path, monkeypatch) -> None:
    # A detached CI checkout: the branch comes from the event, not HEAD.
    repo = identified_repo(tmp_path)
    confirmed_intent(repo, "2026-09-21-other")
    commit(repo, "second intent")
    git(repo, "checkout", "-q", "--detach")
    code, out, _err, _summary = run(
        repo, body(), monkeypatch, tmp_path, "--branch", f"feat/{CHANGE}"
    )
    assert code == 0
    assert "::notice title=verification::absent" in out


def test_notice_escapes_workflow_command_text(tmp_path: Path, monkeypatch) -> None:
    # Status text can carry PR-controlled strings; a newline must not start a
    # second workflow command.
    from loom_checker.command_handlers import pr_floor

    monkeypatch.setattr(
        pr_floor, "verification_status", lambda *_a, **_k: "stale (a%b\r\n::error::x)"
    )
    repo = identified_repo(tmp_path)
    code, out, _err, _summary = run(repo, body(), monkeypatch, tmp_path)
    assert code == 0
    assert out == "::notice title=verification::stale (a%25b%0D%0A::error::x)\n"


def test_no_summary_env_still_prints_notice(tmp_path: Path, monkeypatch) -> None:
    repo = identified_repo(tmp_path)
    body_file = tmp_path / "body.md"
    body_file.write_text(body(), encoding="utf-8")
    monkeypatch.delenv("GITHUB_STEP_SUMMARY", raising=False)
    monkeypatch.chdir(repo)
    out = io.StringIO()
    code = cmd_pr_floor(
        ["--body-file", str(body_file), "--base", git(repo, "rev-parse", "main"),
         "--head", "HEAD"], out, io.StringIO(),
    )
    assert code == 0
    assert "::notice title=verification::absent" in out.getvalue()
    assert "GITHUB_STEP_SUMMARY" not in os.environ


def test_advice_write_failure_preserves_ci_annotation_and_one_summary_write(tmp_path: Path, monkeypatch) -> None:
    from loom_checker.command_handlers import pr_floor
    repo = identified_repo(tmp_path)
    writes = []
    advice_attempts = []
    class Summary(io.StringIO):
        def __exit__(self, *args):
            return False
        def write(self, text):
            writes.append(text)
            return super().write(text)
    class AdviceFailure(io.StringIO):
        def write(self, text):
            if text.startswith("Suggested next step:"):
                advice_attempts.append(text)
                raise OSError("advice unavailable")
            return super().write(text)
    body_file = tmp_path / "body.md"
    body_file.write_text(body())
    summary = Summary()
    monkeypatch.setattr(pr_floor, "open", lambda *args, **kwargs: summary, raising=False)
    monkeypatch.setenv("GITHUB_STEP_SUMMARY", "summary.md")
    monkeypatch.chdir(repo)
    out = io.StringIO()
    assert cmd_pr_floor(["--body-file", str(body_file), "--base", git(repo, "rev-parse", "main"),
                         "--head", "HEAD"], out, AdviceFailure()) == 0
    assert out.getvalue() == "::notice title=verification::absent\n"
    assert writes == ["verification: absent\n"]
    assert len(advice_attempts) == 1
