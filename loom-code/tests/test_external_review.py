from __future__ import annotations

import errno
import io
import json
import re
import subprocess

import external_review as review
import pytest
from prose_pin import affirms


def completed(argv, stdout, stderr="", rc=0):
    return subprocess.CompletedProcess(argv, rc, stdout, stderr)


def run_main(scope, *flags):
    out = io.StringIO()
    code = review.main(["--executor", "codex", "--scope", scope, "--model", "gpt-6.1-sol",
                        "--effort", "high", "--family", "openai", *flags],
                       stdin=io.StringIO("review"), out=out)
    return code, json.loads(out.getvalue())


@pytest.mark.parametrize("scope, flags, reason", [
    (".", [], "scope-must-be-absolute"),
    (".", ["--list-candidates"], "scope-must-be-absolute"),
    ("/nonexistent-review-root", [], "execution-error: review-root-not-found"),
    (None, ["--model", "gemini-2.5-pro"], "selected-provider-family-mismatch-or-unknown"),
    (None, ["--effort", "huge"], "invalid-explicit-profile"),
    (None, ["--family", "acme"], "invalid-explicit-profile"),
    (None, ["--probe-timeout-seconds", "121"], "invalid-explicit-profile"),
    (None, ["--review-timeout-seconds", "9"], "invalid-explicit-profile"),
    (None, ["--max-budget-usd", "1"], "invalid-explicit-profile"),
    (None, ["--model", ""], "explicit-model-effort-family-required"),
])
def test_unusable_profile_launches_nothing(scope, flags, reason, tmp_path, monkeypatch):
    monkeypatch.setattr(review.subprocess, "Popen", lambda *a, **k: pytest.fail("spawned"))
    code, result = run_main(scope or str(tmp_path), *flags)
    assert (code, result["status"], result["reason"]) == (1, "failed", reason)


@pytest.mark.parametrize("flags", [["--consent-record", "record.json"], ["--check-consent"]])
def test_removed_flags_are_rejected(flags, tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(review.subprocess, "Popen", lambda *a, **k: pytest.fail("spawned"))
    with pytest.raises(SystemExit) as stopped:
        run_main(str(tmp_path), *flags)
    assert stopped.value.code == 2
    assert f"unrecognized arguments: {' '.join(flags)}" in capsys.readouterr().err


def test_codex_discovery_probe_and_review_observe_exact_profile():
    calls = []
    model_list = {"id": 2, "result": {"data": [{"id": "gpt-6.1-sol"}]}}
    header = "model: gpt-6.1-sol\nreasoning effort: high\n"

    def runner(argv, **kwargs):
        calls.append((argv, kwargs))
        if argv[:2] == ["codex", "app-server"]:
            assert '"method": "model/list"' in kwargs["input"]
            return completed(argv, json.dumps(model_list))
        assert argv[:2] == ["codex", "exec"]
        assert "--sandbox" in argv and argv[argv.index("--sandbox") + 1] == "read-only"
        assert "--ephemeral" in argv
        assert "-m" in argv and argv[argv.index("-m") + 1] == "gpt-6.1-sol"
        assert "model_reasoning_effort=high" in argv
        return completed(argv, "ok" if len(calls) == 2 else "review verdict", header)

    result = review.execute("codex", "gpt-6.1-sol", "high", "openai", "/repo",
                            "review", runner=runner)
    assert result["status"] == "completed"
    assert result["evidence_level"] == "observed-model-and-effort"
    assert "outside-root reads" in result["filesystem_boundary"]
    assert result["review_output"] == "review verdict"
    assert len(calls) == 3
    assert calls[1][1]["timeout"] < calls[2][1]["timeout"]


def test_codex_app_server_initialize_has_required_client_info():
    def runner(argv, **kwargs):
        requests = [json.loads(line) for line in kwargs["input"].splitlines()]
        assert requests[0]["method"] == "initialize"
        assert requests[0]["params"]["clientInfo"] == {
            "name": "loom-external-review", "title": "Loom External Review",
            "version": "1",
        }
        return completed(argv, json.dumps({"id": 2, "result": {"data": []}}))

    result = review.discover("codex", "/repo", runner=runner)
    assert result["status"] == "completed"


def test_codex_stdout_profile_claim_cannot_override_stderr_header():
    def runner(argv, **kwargs):
        if argv[:2] == ["codex", "app-server"]:
            return completed(argv, json.dumps({"id": 2, "result": {"data": [{"id": "gpt-6.1-sol"}]}}))
        return completed(argv, "model: gpt-6.1-sol\nreasoning effort: high\nok",
                         "model: other-model\nreasoning effort: low\n")

    result = review.execute("codex", "gpt-6.1-sol", "high", "openai", "/repo",
                            "review", runner=runner)
    assert result["status"] == "failed"
    assert result["review_output"] is None


def test_claude_json_null_is_structured_failure():
    result = review.execute("claude", "sonnet", "high", "anthropic", "/repo",
                            "review",
                            runner=lambda argv, **kwargs: completed(argv, "null"))
    assert result["status"] == "failed"
    assert "execution-error" in result["reason"]
    assert result["next_action"] == "Inspect Claude CLI diagnostics privately."


@pytest.mark.parametrize("stage", ["probe", "review"])
def test_claude_zero_exit_error_result_never_completes_or_leaks(stage):
    marker = "SYNTHETIC_PRIVATE_MARKER"
    calls = []

    def runner(argv, **kwargs):
        calls.append(argv)
        error = stage == "probe" or len(calls) == 2
        payload = {"type": "result", "is_error": error,
                   "result": marker if error else "ok",
                   "modelUsage": {"claude-sonnet-4-5": {}}}
        return completed(argv, json.dumps(payload))

    result = review.execute("claude", "sonnet", "high", "anthropic", "/repo",
                            marker, runner=runner)
    assert len(calls) == (1 if stage == "probe" else 2)
    assert result["status"] == "failed"
    assert result["reason"] == "execution-error: claude result reports error"
    assert result["next_action"] == "Inspect Claude CLI diagnostics privately."
    assert result["review_output"] is None
    assert marker not in json.dumps(result)


def test_codex_discovery_ignores_non_object_json_lines():
    result = review.discover("codex", "/repo",
                             runner=lambda argv, **kwargs: completed(argv, "null\n[]\n"))
    assert result["status"] == "failed"
    assert result["reason"].startswith("discovery-error:")


@pytest.mark.parametrize("error_type, expected", [
    (OSError, "unknown error"),
    (FileNotFoundError, "executor-not-installed"),
])
def test_discovery_and_execution_exceptions_do_not_echo_private_text(
        error_type, expected, tmp_path):
    secret = "PRIVATE_DIAGNOSTIC_DO_NOT_ECHO"
    scope = str(tmp_path)

    def runner(*args, **kwargs):
        raise error_type(secret)

    discovered = review.discover("codex", scope, runner=runner)
    executed = review.execute("claude", "sonnet", "high", "anthropic", scope,
                              "review", runner=runner)
    assert discovered["reason"] == f"discovery-error: {expected}"
    assert executed["reason"] == f"execution-error: {expected}"
    assert executed["next_action"]
    assert secret not in json.dumps(discovered)
    assert secret not in json.dumps(executed)


@pytest.mark.parametrize("executor", ["codex", "agy"])
def test_discovery_missing_review_root_reports_root_without_leaking_path(
        executor, tmp_path):
    scope = str(tmp_path / "PRIVATE_MISSING_REVIEW_ROOT")
    secret = "PRIVATE_DIAGNOSTIC_DO_NOT_ECHO"

    def runner(argv, **kwargs):
        assert kwargs["cwd"] == scope
        raise FileNotFoundError(errno.ENOENT, secret, scope)

    result = review.discover(executor, scope, runner=runner)
    assert result["status"] == "failed"
    assert result["reason"] == "discovery-error: review-root-not-found"
    assert result["candidates"] == []
    assert scope not in json.dumps(result)
    assert secret not in json.dumps(result)


@pytest.mark.parametrize("executor", ["codex", "agy"])
def test_missing_root_is_rejected_before_real_discovery_spawn(executor, tmp_path,
                                                              monkeypatch):
    scope = str(tmp_path / "PRIVATE_MISSING_REVIEW_ROOT")
    monkeypatch.setattr(subprocess, "Popen", lambda *a, **k: pytest.fail("spawned"))
    result = review.discover(executor, scope)
    assert result["reason"] == "discovery-error: review-root-not-found"
    assert result["status"] == "failed"
    assert scope not in json.dumps(result)


@pytest.mark.parametrize("executor, model, family", [
    ("codex", "gpt-6.1-sol", "openai"), ("agy", "gemini-2.5-pro", "google"),
    ("claude", "sonnet", "anthropic"),
])
def test_missing_root_is_rejected_before_real_execution_spawn(
        executor, model, family, tmp_path, monkeypatch):
    scope = str(tmp_path / "PRIVATE_MISSING_REVIEW_ROOT")
    monkeypatch.setattr(subprocess, "Popen", lambda *a, **k: pytest.fail("spawned"))
    result = review.execute(executor, model, "high", family, scope,
                            "review")
    assert result["reason"] == "execution-error: review-root-not-found"
    assert result["status"] == "failed"
    assert result["review_output"] is None
    assert scope not in json.dumps(result)


@pytest.mark.parametrize("executor", ["codex", "agy"])
@pytest.mark.parametrize("filename", ["executable", "unspecified"])
def test_discovery_rechecks_root_after_enoent(executor, filename, tmp_path):
    scope_dir = tmp_path / "review-root"
    scope_dir.mkdir()
    scope = str(scope_dir)

    def runner(argv, **kwargs):
        scope_dir.rmdir()
        raise FileNotFoundError(errno.ENOENT, "private diagnostic",
                                argv[0] if filename == "executable" else None)

    result = review.discover(executor, scope, runner=runner)
    assert result["reason"] == "discovery-error: review-root-not-found"
    assert result["status"] == "failed"
    assert "private diagnostic" not in json.dumps(result)


@pytest.mark.parametrize("executor, model, family", [
    ("codex", "gpt-6.1-sol", "openai"), ("agy", "gemini-2.5-pro", "google"),
    ("claude", "sonnet", "anthropic"),
])
@pytest.mark.parametrize("filename", ["executable", "unspecified"])
def test_execution_rechecks_root_after_enoent(executor, model, family, filename, tmp_path):
    scope_dir = tmp_path / "review-root"
    scope_dir.mkdir()
    scope = str(scope_dir)

    def runner(argv, **kwargs):
        scope_dir.rmdir()
        raise FileNotFoundError(errno.ENOENT, "private diagnostic",
                                argv[0] if filename == "executable" else None)

    result = review.execute(executor, model, "high", family, scope,
                            "review", runner=runner)
    assert result["reason"] == "execution-error: review-root-not-found"
    assert result["status"] == "failed"
    assert result["review_output"] is None
    assert "private diagnostic" not in json.dumps(result)


def test_claude_discovery_returns_documented_aliases_for_existing_root(tmp_path):
    scope = str(tmp_path)
    result = review.discover("claude", scope,
                             runner=lambda *a, **k: pytest.fail("spawned"))
    assert result["status"] == "completed"
    assert result["reason"] is None
    assert result["candidates"] == ["opus", "sonnet", "haiku"]


def test_execution_missing_review_root_reports_root_without_completing(tmp_path):
    scope = str(tmp_path / "PRIVATE_MISSING_REVIEW_ROOT")
    secret = "PRIVATE_DIAGNOSTIC_DO_NOT_ECHO"

    def runner(argv, **kwargs):
        assert kwargs["cwd"] == scope
        raise FileNotFoundError(errno.ENOENT, secret, scope)

    result = review.execute("claude", "sonnet", "high", "anthropic", scope,
                            "review", runner=runner)
    assert result["status"] == "failed"
    assert result["reason"] == "execution-error: review-root-not-found"
    assert result["next_action"] == "Ask the user to restore the review root."
    assert result["review_output"] is None
    assert result["evidence_level"] == "none"
    assert scope not in json.dumps(result)
    assert secret not in json.dumps(result)


def test_valid_review_root_with_missing_executable_keeps_cli_reason(tmp_path):
    scope = str(tmp_path)

    def runner(argv, **kwargs):
        assert kwargs["cwd"] == scope
        raise FileNotFoundError(errno.ENOENT, "PRIVATE_DIAGNOSTIC_DO_NOT_ECHO", argv[0])

    discovered = review.discover("codex", scope, runner=runner)
    executed = review.execute("claude", "sonnet", "high", "anthropic", scope,
                              "review", runner=runner)
    assert discovered["status"] == executed["status"] == "failed"
    assert discovered["reason"] == "discovery-error: executor-not-installed"
    assert executed["reason"] == "execution-error: executor-not-installed"
    assert executed["next_action"] == "Ask the user to install Claude CLI."
    assert executed["review_output"] is None
    assert "PRIVATE_DIAGNOSTIC_DO_NOT_ECHO" not in json.dumps((discovered, executed))


def test_discovery_json_rpc_error_does_not_echo_private_text():
    secret = "PRIVATE_JSON_RPC_ERROR_DO_NOT_ECHO"
    response = {"id": 2, "error": {"code": -32000, "message": secret}}
    result = review.discover("codex", "/repo",
                             runner=lambda argv, **kwargs: completed(argv, json.dumps(response)))
    assert result["reason"] == "discovery-error: codex model/list error: unknown error"
    assert secret not in json.dumps(result)


def test_claude_alias_uses_explicit_flags_and_reports_accepted_level():
    calls = []

    def runner(argv, **kwargs):
        calls.append(argv)
        assert argv[:2] == ["claude", "-p"]
        for flag in ("--safe-mode", "--restricted", "--strict-mcp-config"):
            assert flag in argv
        assert argv[argv.index("--autocompact") + 1] == "auto"
        assert "--add-dir" not in argv
        assert argv[argv.index("--tools") + 1] == "Read,Glob,Grep"
        assert argv[argv.index("--permission-prompts") + 1] == "none"
        assert argv[argv.index("--model") + 1] == "sonnet"
        assert argv[argv.index("--effort") + 1] == "high"
        output = {"result": "ok" if len(calls) == 1 else "verdict: PASS",
                  "modelUsage": {"claude-sonnet-4-5": {"inputTokens": 2}}}
        return completed(argv, json.dumps(output))

    result = review.execute("claude", "sonnet", "high", "anthropic", "/repo",
                            "review", runner=runner)
    assert result["status"] == "completed"
    assert result["evidence_level"] == "accepted-explicit-settings"
    assert result["observed_model"] == "claude-sonnet-4-5"
    assert result["observed_effort"] is None
    assert result["filesystem_boundary"] == "Claude model file tools confined to review root; CLI startup writes outside root not excluded"
    assert json.loads(result["probe"]["stdout"])["result"] == "ok"
    assert len(calls) == 2


@pytest.mark.parametrize("stage, exit_code", [("probe", 1), ("review", 0)])
def test_claude_rapid_refill_is_bounded_failed_result(stage, exit_code):
    secret = "PRIVATE PROMPT AND VERDICT"
    calls = []

    def runner(argv, **kwargs):
        calls.append(argv)
        if stage == "review" and len(calls) == 1:
            return completed(argv, json.dumps({"result": "ok", "modelUsage": {"claude-sonnet-4-5": {}}}))
        return completed(argv, json.dumps({"type": "result", "is_error": True,
                                           "terminal_reason": "rapid_refill_breaker",
                                           "result": secret}), secret, rc=exit_code)

    result = review.execute("claude", "sonnet", "high", "anthropic", "/repo",
                            secret, runner=runner)
    assert result["status"] == "failed"
    assert result["reason"] == f"{stage}-rapid-refill-breaker"
    assert result["review_output"] is None
    assert result["next_action"] == "Inspect Claude CLI diagnostics privately."
    assert secret not in json.dumps(result)
    assert len(calls) == (1 if stage == "probe" else 2)


def test_claude_optional_budget_applies_to_both_stages():
    calls = []

    def runner(argv, **kwargs):
        calls.append(argv)
        assert float(argv[argv.index("--max-budget-usd") + 1]) == 6
        return completed(argv, json.dumps({"result": "ok", "modelUsage": {"claude-sonnet-4-5": {}}}))

    result = review.execute("claude", "sonnet", "high", "anthropic", "/repo",
                            "review", runner=runner, max_budget_usd=6)
    assert result["status"] == "completed"
    assert len(calls) == 2


@pytest.mark.parametrize("http_status, message, expected", [
    (429, "You've hit your session limit · resets 4am (Asia/Taipei)",
     "Claude session limit (HTTP 429)"),
    (503, "Service unavailable", "Claude API HTTP 503"),
])
def test_claude_structured_api_error_reports_bounded_reason_without_review_material(
        http_status, message, expected):
    secret = "private review prompt and verdict: PASS"
    calls = []

    def runner(argv, **kwargs):
        calls.append(argv)
        failure = {"type": "result", "is_error": True,
                   "api_error_status": http_status, "terminal_reason": "api_error",
                   "result": f"{message}. {secret}"}
        return completed(argv, json.dumps(failure), secret, rc=1)

    result = review.execute("claude", "sonnet", "high", "anthropic", "/repo",
                            secret, runner=runner)
    assert result["status"] == "failed"
    assert result["review_output"] is None
    assert result["reason"] == f"probe-exit-1: {expected}"
    action = ("Ask the user whether to wait for the Claude session limit to reset."
              if http_status == 429 else
              "Check Claude API status locally.")
    assert result["next_action"] == action
    assert result["probe"] == {"returncode": 1, "timeout_seconds": 45}
    assert secret not in json.dumps(result)
    assert len(calls) == 1


def test_nonzero_untrusted_stdout_does_not_become_failure_reason():
    prompt = "secret prompt"
    calls = []

    def runner(argv, **kwargs):
        calls.append(argv)
        if len(calls) == 1:
            return completed(argv, json.dumps({"result": "ok " + prompt, "modelUsage":
                                               {"claude-sonnet-4-5": {}}}))
        return completed(argv, json.dumps({"type": "assistant", "is_error": True,
                                           "terminal_reason": "api_error",
                                           "api_error_status": 429,
                                           "result": "session limit " + prompt}),
                         prompt, rc=1)

    result = review.execute("claude", "sonnet", "high", "anthropic", "/repo",
                            prompt, runner=runner)
    assert result["status"] == "failed"
    assert result["review_output"] is None
    assert result["reason"] == "review-exit-1: unknown error"
    assert result["next_action"] == "Run claude doctor locally; inspect CLI diagnostics privately."
    assert result["diagnostic"] == {"stage": "review", "exit_code": 1,
                                    "stdout_present": True, "stderr_present": True,
                                    "stdout_json_parseable": True}
    assert prompt not in json.dumps(result)


@pytest.mark.parametrize("stderr, expected, action", [
    ("Error: unsupported effort high", "unsupported effort",
     "Ask the user to choose a supported Claude effort."),
    ("Error: authentication required", "authentication error",
     "Ask the user to sign in to Claude."),
    ("Error: You've hit your session limit · resets 4am", "Claude session limit",
     "Ask the user whether to wait for the Claude session limit to reset."),
    ("unrecognized diagnostic", "unknown error",
     "Run claude doctor locally; inspect CLI diagnostics privately."),
])
def test_claude_empty_stdout_classifies_only_known_stderr(stderr, expected, action):
    result = review.execute("claude", "sonnet", "high", "anthropic", "/repo",
                            "review",
                            runner=lambda argv, **kwargs: completed(argv, "", stderr, rc=2))
    assert result["status"] == "failed"
    assert result["review_output"] is None
    assert result["reason"] == f"probe-exit-2: {expected}"
    assert result["next_action"] == action
    assert stderr not in json.dumps(result)


def test_nonzero_empty_diagnostic_is_explicitly_unknown():
    result = review.execute("claude", "sonnet", "high", "anthropic", "/repo",
                            "review",
                            runner=lambda argv, **kwargs: completed(argv, "", rc=2))
    assert result["status"] == "failed"
    assert result["review_output"] is None
    assert result["reason"] == "probe-exit-2: unknown error"
    assert result["next_action"] == "Run claude doctor locally; inspect CLI diagnostics privately."
    assert result["diagnostic"] == {"stage": "probe", "exit_code": 2,
                                    "stdout_present": False, "stderr_present": False,
                                    "stdout_json_parseable": False}
    assert result["probe"] == {"returncode": 2, "timeout_seconds": 45}


def test_agy_model_list_and_explicit_pair():
    calls = []

    def runner(argv, **kwargs):
        calls.append(argv)
        if argv == ["agy", "models"]:
            return completed(argv, "gemini-2.5-pro\nclaude-sonnet-4-5\n")
        assert argv[:5] == ["agy", "--add-dir", "/repo", "-p",
                            review.PROBE_PROMPT if len(calls) == 2 else "review"]
        assert kwargs["input"] == ""
        assert kwargs["cwd"] == "/repo"
        assert "--sandbox" in argv
        assert "--disable-slash-commands" in argv
        assert argv[argv.index("--mode") + 1] == "plan"
        assert argv[argv.index("--effort") + 1] == "high"
        return completed(argv, "ok" if len(calls) == 2 else "verdict: PASS")

    result = review.execute("agy", "gemini-2.5-pro", "high", "google", "/repo",
                            "review", runner=runner)
    assert result["status"] == "completed"
    assert result["evidence_level"] == "accepted-explicit-settings"
    assert result["observed_model"] is None
    assert len(calls) == 3


def test_agy_nonzero_stderr_reason_stays_bounded():
    def runner(argv, **kwargs):
        if argv == ["agy", "models"]:
            return completed(argv, "gemini-2.5-pro\n")
        return completed(argv, "", "Error: unsupported effort high " + "x" * 301, rc=2)

    result = review.execute("agy", "gemini-2.5-pro", "high", "google", "/repo",
                            "review", runner=runner)
    assert result["status"] == "failed"
    assert result["review_output"] is None
    assert result["reason"] == "probe-exit-2: unsupported effort"
    assert "x" * 301 not in json.dumps(result)


def test_agy_relative_review_root_stops_before_discovery():
    result = review.execute("agy", "gemini-2.5-pro", "high", "google", "repo",
                            "review",
                            runner=lambda *a, **k: pytest.fail("spawned"))
    assert result["reason"] == "scope-must-be-absolute"


def test_agy_cross_family_selection_is_refused_before_probe():
    calls = []

    def runner(argv, **kwargs):
        calls.append(argv)
        return completed(argv, "gemini-2.5-pro\n")

    result = review.execute("agy", "gemini-2.5-pro", "high", "anthropic", "/repo",
                            "review", runner=runner)
    assert result["reason"] == "selected-provider-family-mismatch-or-unknown"
    assert calls == []


def test_agy_can_run_any_listed_family_after_discovery():
    calls = []

    def runner(argv, **kwargs):
        calls.append(argv)
        if argv == ["agy", "models"]:
            return completed(argv, "gemini-2.5-pro\nclaude-sonnet-4-5\n")
        return completed(argv, "ok")

    assert review.discover("agy", "/repo", runner=runner)["status"] == "completed"
    result = review.execute("agy", "claude-sonnet-4-5", "high", "anthropic",
                            "/repo", "review", runner=runner)
    assert result["status"] == "completed"
    assert len(calls) == 4


def test_claude_model_usage_family_mismatch_rejects_review():
    calls = []

    def runner(argv, **kwargs):
        calls.append(argv)
        return completed(argv, json.dumps({"result": "ok", "modelUsage": {"gpt-6": {}}}))

    result = review.execute("claude", "sonnet", "high", "anthropic", "/repo",
                            "review", runner=runner)
    assert result["status"] == "failed"
    assert "family mismatch" in result["reason"]
    assert len(calls) == 1


def test_claude_explicit_id_must_be_observed_exactly():
    calls = []

    def runner(argv, **kwargs):
        calls.append(argv)
        return completed(argv, json.dumps({"result": "ok", "modelUsage": {"claude-other": {}}}))

    result = review.execute("claude", "claude-sonnet-4-5", "high", "anthropic", "/repo",
                            "review", runner=runner)
    assert result["status"] == "failed"
    assert "model mismatch" in result["reason"]
    assert len(calls) == 1


@pytest.mark.parametrize("case", ["missing", "mismatch", "timeout", "rejected", "header-mismatch"])
def test_failed_selection_or_execution_never_falls_back(case):
    calls = []

    def runner(argv, **kwargs):
        calls.append(argv)
        if argv[:2] == ["codex", "app-server"]:
            models = [] if case == "missing" else [{"id": "gpt-6.1-sol"}]
            return completed(argv, json.dumps({"id": 2, "result": {"data": models}}))
        if case == "timeout":
            raise subprocess.TimeoutExpired(argv, kwargs["timeout"])
        if case == "rejected":
            return completed(argv, "", "unsupported effort high PRIVATE_CODEX_ERROR", 2)
        model = "other-model" if case == "header-mismatch" else "gpt-6.1-sol"
        return completed(argv, "ok", f"model: {model}\nreasoning effort: high\n")

    family = "google" if case == "mismatch" else "openai"
    result = review.execute("codex", "gpt-6.1-sol", "high", family, "/repo",
                            "review", runner=runner)
    assert result["status"] == "failed"
    assert result["review_output"] is None
    if case == "rejected":
        assert result["reason"] == "probe-exit-2: unsupported effort"
        assert "PRIVATE_CODEX_ERROR" not in json.dumps(result)
    assert len(calls) <= 2


# Hang guard for the fakes below: far above a slow Python start, but below the
# 60 s after which they exit by themselves.
HANG_GUARD = 45


def start_limit_when_ready(monkeypatch, ready):
    """Keep a fake CLI's start-up out of the product's time limit.

    The product starts its clock once Popen returns, so Popen here returns only
    when the fake has written `ready` or has exited.
    """
    import time
    popen = subprocess.Popen

    def popen_when_ready(*args, **kwargs):
        proc = popen(*args, **kwargs)
        give_up = time.monotonic() + HANG_GUARD
        while proc.poll() is None and not (ready.exists() and ready.read_text()):
            if time.monotonic() > give_up:
                proc.kill()
                pytest.fail(f"fake CLI did not start within {HANG_GUARD}s")
            time.sleep(0.02)
        return proc

    monkeypatch.setattr(subprocess, "Popen", popen_when_ready)


_FAKE_CODEX = """#!{python}
import json, os, select, sys, time
open({pidfile!r}, "w").write(str(os.getpid()))
for _ in range(3):
    sys.stdin.readline()
if {mode!r} == "hang":
    time.sleep(60)
ready, _, _ = select.select([sys.stdin], [], [], 0.3)
if ready and sys.stdin.readline() == "":
    sys.exit(0)  # real app-server: stdin EOF before model/list answer
print(json.dumps({{"jsonrpc": "2.0", "id": 1, "result": {{}}}}))
print(json.dumps({{"jsonrpc": "2.0", "method": "note", "params": {{}}}}))
print("not json")
print(json.dumps({{"id": 2, "result": {{"data": [{{"id": "gpt-a"}}, {{"id": "gpt-b"}}]}}}}), flush=True)
time.sleep(60)
"""


def _fake_codex(tmp_path, monkeypatch, mode):
    import sys
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    pidfile = tmp_path / "pid"
    script = bin_dir / "codex"
    script.write_text(_FAKE_CODEX.format(python=sys.executable, pidfile=str(pidfile), mode=mode))
    script.chmod(0o755)
    monkeypatch.setenv("PATH", f"{bin_dir}:/usr/bin:/bin")
    start_limit_when_ready(monkeypatch, pidfile)
    return pidfile


def _assert_reaped(pidfile):
    import os
    pid = int(pidfile.read_text())
    with pytest.raises(ProcessLookupError):
        os.kill(pid, 0)


def test_codex_discovery_keeps_stdin_open_for_model_list(tmp_path, monkeypatch):
    pidfile = _fake_codex(tmp_path, monkeypatch, "answer")
    result = review.discover("codex", str(tmp_path))
    assert result["candidates"] == ["gpt-a", "gpt-b"], result
    _assert_reaped(pidfile)


def test_list_mode_runs_without_a_record(tmp_path, monkeypatch):
    pidfile = _fake_codex(tmp_path, monkeypatch, "answer")
    code, result = run_main(str(tmp_path), "--list-candidates")
    assert (code, result["status"]) == (0, "completed"), result
    assert result["candidates"] == ["gpt-a", "gpt-b"]
    _assert_reaped(pidfile)


def test_codex_discovery_times_out_when_app_server_never_answers(tmp_path, monkeypatch):
    pidfile = _fake_codex(tmp_path, monkeypatch, "hang")
    monkeypatch.setattr(review, "CODEX_DISCOVERY_TIMEOUT", 1)
    result = review.discover("codex", str(tmp_path))
    assert result["reason"] == "discovery-timeout: 1s"
    _assert_reaped(pidfile)


_FAKE_CLI = """#!{python}
import json, os, subprocess, sys, time
mode = {mode!r}
if mode == "codex-exit":
    sys.exit(3)
if mode == "codex-exit0":
    sys.exit(0)
if mode == "codex-exit-orphan":
    child = subprocess.Popen(["/bin/sleep", "60"])
    open({pidfile!r}, "w").write(str(child.pid))
    sys.exit(3)
probed = {pidfile!r} + "-probed"
if mode == "claude" and not os.path.exists(probed):  # the first run is the probe
    open(probed, "w").close()
    print(json.dumps({{"result": "ok", "modelUsage": {{"claude-sonnet-4-5": {{}}}}}}))
    sys.exit(0)
print("gemini-2.5-pro", flush=True)
child = subprocess.Popen(["/bin/sleep", "60"])
open({pidfile!r}, "w").write(str(child.pid))
if mode != "exit-early":
    time.sleep(60)
"""


def _fake_cli(tmp_path, monkeypatch, name, mode):
    import sys
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    pidfile = tmp_path / "pid"
    script = bin_dir / name
    script.write_text(_FAKE_CLI.format(python=sys.executable, pidfile=str(pidfile), mode=mode))
    script.chmod(0o755)
    monkeypatch.setenv("PATH", f"{bin_dir}:/usr/bin:/bin")
    return pidfile


def _assert_descendant_gone(pidfile):
    import os
    import time
    pid = int(pidfile.read_text())
    for _ in range(50):
        try:
            os.kill(pid, 0)
        except ProcessLookupError:
            return
        time.sleep(0.05)
    pytest.fail("descendant still running")


def test_agy_discovery_times_out_when_descendant_holds_stdout(tmp_path, monkeypatch):
    import time
    pidfile = _fake_cli(tmp_path, monkeypatch, "agy", "hang")
    start_limit_when_ready(monkeypatch, pidfile)
    monkeypatch.setattr(review, "AGY_DISCOVERY_TIMEOUT", 1)
    start = time.monotonic()
    result = review.discover("agy", str(tmp_path))
    assert result["reason"] == "discovery-timeout: 1s"
    assert time.monotonic() - start < HANG_GUARD
    _assert_descendant_gone(pidfile)


def test_agy_discovery_exit_with_lingering_descendant_is_not_timeout(tmp_path, monkeypatch):
    import time
    pidfile = _fake_cli(tmp_path, monkeypatch, "agy", "exit-early")
    # Waiting out the limit instead of noticing the exit must reach the guard.
    monkeypatch.setattr(review, "AGY_DISCOVERY_TIMEOUT", HANG_GUARD)
    start = time.monotonic()
    result = review.discover("agy", str(tmp_path))
    assert result["candidates"] == ["gemini-2.5-pro"], result
    assert time.monotonic() - start < HANG_GUARD
    _assert_descendant_gone(pidfile)


def test_review_stage_times_out_when_descendant_holds_stdout(tmp_path, monkeypatch):
    import time
    pidfile = _fake_cli(tmp_path, monkeypatch, "claude", "claude")
    start_limit_when_ready(monkeypatch, pidfile)
    start = time.monotonic()
    result = review.execute("claude", "sonnet", "high", "anthropic", str(tmp_path),
                            "review",
                            probe_timeout=2, review_timeout=3)
    assert result["reason"] == "execution-timeout: 3s", result
    assert time.monotonic() - start < HANG_GUARD
    _assert_descendant_gone(pidfile)


@pytest.mark.parametrize("mode,code", [("codex-exit", 3), ("codex-exit0", 0),
                                       ("codex-exit-orphan", 3)])
def test_codex_exit_before_answer_reports_exit_code(tmp_path, monkeypatch, mode, code):
    import time
    pidfile = _fake_cli(tmp_path, monkeypatch, "codex", mode)
    # Waiting out the limit instead of noticing the exit must reach the guard.
    monkeypatch.setattr(review, "CODEX_DISCOVERY_TIMEOUT", HANG_GUARD)
    start = time.monotonic()
    result = review.discover("codex", str(tmp_path))
    assert result["reason"] == f"discovery-error: codex model/list failed: exit {code}"
    executed = review.execute("codex", "gpt-a", "high", "openai", str(tmp_path), "review")
    assert executed["reason"] == f"execution-error: codex model/list failed: exit {code}"
    assert time.monotonic() - start < HANG_GUARD
    if pidfile.exists():  # an exited codex's lingering descendant is killed too
        _assert_descendant_gone(pidfile)


def test_review_timeout_default_is_thirty_minutes(monkeypatch):
    timeouts = []

    def runner(argv, **kwargs):
        timeouts.append(kwargs["timeout"])
        if argv[:2] == ["codex", "app-server"]:
            return completed(argv, json.dumps({"id": 2, "result": {"data": [{"id": "gpt-6.1-sol"}]}}))
        return completed(argv, "ok", "model: gpt-6.1-sol\nreasoning effort: high\n")

    result = review.execute("codex", "gpt-6.1-sol", "high", "openai", "/repo", "review",
                            runner=runner)
    assert result["status"] == "completed", result
    assert timeouts[-1] == 1800
    execute, seen = review.execute, {}
    monkeypatch.setattr(review, "execute", lambda *a, **k: seen.update(k) or {"status": "failed"})
    review.main(["--executor", "codex", "--scope", "/repo",
                 "--model", "m", "--effort", "high", "--family", "openai"],
                stdin=__import__("io").StringIO(""), out=__import__("io").StringIO())
    assert seen["review_timeout"] == 1800
    result = execute("codex", "gpt-6.1-sol", "high", "openai", "/repo", "review",
                            runner=lambda *a, **k: pytest.fail("spawned"),
                            review_timeout=1801)
    assert result["reason"] == "invalid-explicit-profile"


def _progress_lines(text):
    return [line for line in text.splitlines() if line.startswith("external-review:")]


_FAKE_CLAUDE_STEPS = """#!{python}
import json, sys
text = sys.stdin.read()
exec({probe!r} if "single word ok" in text else {review!r})
print(json.dumps({{"result": "ok", "modelUsage": {{"claude-sonnet-4-5": {{}}}}}}), flush=True)
"""


def _execute_claude(tmp_path, monkeypatch, *, probe_code="", review_code="",
                    probe_timeout=45, review_timeout=60):
    """Run review.execute against a fake `claude` CLI; each step runs its code first."""
    import sys
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    script = bin_dir / "claude"
    script.write_text(_FAKE_CLAUDE_STEPS.format(python=sys.executable, probe=probe_code,
                                                review=review_code))
    script.chmod(0o755)
    monkeypatch.setenv("PATH", f"{bin_dir}:/usr/bin:/bin")
    return review.execute("claude", "sonnet", "high", "anthropic", str(tmp_path),
                          "REVIEW-PACKET",
                          probe_timeout=probe_timeout, review_timeout=review_timeout)


def _closing_seconds(line, outcome):
    """(total, longest silence) in seconds from one step's closing line."""
    match = re.fullmatch(rf"external-review: {outcome} after (\d+)s · longest silence (\d+)s",
                         line)
    assert match, line
    return int(match.group(1)), int(match.group(2))


def test_review_step_prints_progress_each_interval(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(review, "PROGRESS_INTERVAL", 0.3)
    result = _execute_claude(tmp_path, monkeypatch,
                             review_code="import time; time.sleep(1.1)")
    assert result["status"] == "completed", result
    lines = _progress_lines(capsys.readouterr().err)
    running = [line for line in lines if "review still running" in line]
    assert len(running) >= 2, lines
    assert all(re.fullmatch(r"external-review: review still running · \d+s elapsed"
                            r" · (last output \d+s ago|no output yet)", line)
               for line in running), running


def test_step_shorter_than_interval_prints_no_progress(tmp_path, monkeypatch, capsys):
    result = _execute_claude(tmp_path, monkeypatch)
    assert result["status"] == "completed", result
    lines = _progress_lines(capsys.readouterr().err)
    assert not [line for line in lines if "still running" in line], lines
    assert [line.split(" after ")[0] for line in lines] == [
        "external-review: probe exited 0", "external-review: review exited 0"], lines


def test_closing_line_reports_longest_silence(tmp_path, monkeypatch, capsys):
    result = _execute_claude(tmp_path, monkeypatch, review_code=(
        "import time; print('a', flush=True); time.sleep(1.3);"
        " print('b', flush=True); sys.exit(3)"))
    assert result["reason"].startswith("review-exit-3"), result
    lines = _progress_lines(capsys.readouterr().err)
    closing = [line for line in lines if line.startswith("external-review: review ")]
    assert len(closing) == 1, lines
    total, silence = _closing_seconds(closing[0], "review exited 3")
    assert total >= 1 and 1 <= silence <= total, closing


def test_timeout_prints_timed_out_closing_line(tmp_path, monkeypatch, capsys):
    result = _execute_claude(tmp_path, monkeypatch, probe_code="import time; time.sleep(10)",
                             probe_timeout=1, review_timeout=2)
    assert result["reason"] == "execution-timeout: 1s", result
    lines = _progress_lines(capsys.readouterr().err)
    assert len(lines) == 1, lines
    total, silence = _closing_seconds(lines[0], "probe timed out")
    assert total >= 1 and 1 <= silence <= total, lines


_FAKE_CLAUDE_OK = """#!{python}
import json, sys
sys.stdin.read()
print(json.dumps({{"result": "SECRET-REVIEW-TEXT", "modelUsage": {{"claude-sonnet-4-5": {{}}}}}}))
"""


def test_json_result_unchanged_with_progress(tmp_path, monkeypatch, capsys):
    import io
    import sys
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    script = bin_dir / "claude"
    script.write_text(_FAKE_CLAUDE_OK.format(python=sys.executable))
    script.chmod(0o755)
    monkeypatch.setenv("PATH", f"{bin_dir}:/usr/bin:/bin")
    out = io.StringIO()
    code = review.main(["--executor", "claude", "--scope", str(tmp_path),
                        "--model", "sonnet",
                        "--effort", "high", "--family", "anthropic"],
                       stdin=io.StringIO("PACKET-TEXT"), out=out)
    result = json.loads(out.getvalue())
    assert code == 0 and result["status"] == "completed", result
    assert result["review_output"] == "SECRET-REVIEW-TEXT"
    assert "external-review:" not in out.getvalue()
    err = capsys.readouterr().err
    lines = _progress_lines(err)
    assert [line.split(" after ")[0] for line in lines] == [
        "external-review: probe exited 0", "external-review: review exited 0"], lines
    assert "PACKET-TEXT" not in err and "SECRET-REVIEW-TEXT" not in err


def test_discovery_prints_no_progress(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(review, "PROGRESS_INTERVAL", 0.1)
    monkeypatch.setattr(review, "AGY_DISCOVERY_TIMEOUT", HANG_GUARD)
    _fake_cli(tmp_path, monkeypatch, "agy", "exit-early")
    result = review.discover("agy", str(tmp_path))
    assert result["candidates"] == ["gemini-2.5-pro"], result
    assert _progress_lines(capsys.readouterr().err) == []


def _execute_section():
    from pathlib import Path
    skill = (Path(review.__file__).resolve().parents[1] / "skills"
             / "external-review" / "SKILL.md").read_text()
    match = re.search(r"^## Execute$.*?(?=^## |\Z)", skill, re.M | re.S)
    assert match, "## Execute missing"
    return " ".join(match.group(0).lower().split())


def _affirms_relay(text):
    return affirms(text, "relay", "progress line", "user", "visible")


def _affirms_one_json_stdout(text):
    return affirms(text, "stdout", "one json result")


def test_execute_section_names_progress_relay():
    assert _affirms_relay(_execute_section())


def test_execute_section_still_names_one_json_result():
    assert _affirms_one_json_stdout(_execute_section())


def test_execute_section_preserves_failed_review_boundary():
    section = _execute_section()
    assert affirms(section, "failed", "leg", "verdict")
    assert "provider fallback" in section
    assert affirms("record the failed leg with its verdict absent.",
                   "failed", "leg", "verdict")
    assert not affirms("do not record the failed leg with its verdict absent.",
                       "failed", "leg", "verdict")


def test_execute_section_pins_reject_negated_samples():
    assert _affirms_relay("keep the error stream visible and relay each progress line"
                          " to the user.")
    assert not _affirms_relay("keep the error stream visible but do not relay progress"
                              " lines to the user; wait silently.")
    assert _affirms_one_json_stdout("stdout remains the one json result.")
    assert not _affirms_one_json_stdout("stdout no longer remains the one json result.")
