# concern: A Claude alias must not accept a different observed model tier.
# concern: A Codex model/list JSON-RPC error must fail discovery.
# concern: A codex descendant holding stdout must not defeat the discovery timeout.
# concern: the time limit is bypassed when the outside CLI does not read a large prompt from stdin
"""Graduated external-review regressions from independent review probes."""

import json
import os
import stat
import subprocess
import sys
from pathlib import Path

import pytest
import yaml

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS))
import external_review  # noqa: E402
from loom_checker import reviewers  # noqa: E402
from test_external_review import HANG_GUARD, start_limit_when_ready  # noqa: E402


def test_outside_receipt_preserves_optional_swift_mapping() -> None:
    target = "b" * 40
    fields = {"verdict": "PASS", "lens": "plan", "reviewed_sha": target,
              "review_target_sha": target, "dimension_scores": {"deletion-first": "PASS"},
              "findings": [], "notes": []}
    confirmation = {"artifact": "checks/Boundary.swift", "reviewed_sha": target,
                    "quote": "✔ Test cancellation() passed after 0.01 seconds."}
    mapping = {"suite": "CancelChecks", "test": "cancellation"}
    native = {"run_id": "bundle-root", "snapshot_digest": "a" * 64,
              "artifact": confirmation["artifact"], "target": "AppTests",
              "test_id": "First/repeated()", "source_blob": "c" * 40,
              "build_sha": target, "provenance": "evidence/run.md", "provenance_blob": "d" * 40}
    for extra, accepted in (({"source_to_test": mapping}, True), ({}, True),
                            ({"native_run": native}, True),
                            ({"native_run": {k: v for k, v in native.items() if k != "provenance"}}, False),
                            ({"native_run": {**native, "snapshot_digest": ""}}, False),
                            ({"native_run": {**native, "artifact": "other.swift"}}, False),
                            ({"native_run": native, "source_to_test": mapping}, False),
                            ({"native_run": None}, False),
                            ({"source_to_test": {"suite": "CancelChecks"}}, False),
                            ({"source_to_test": {**mapping, "test": ""}}, False),
                            ({"source_to_test": None}, False)):
        fields["probe_confirmations"] = [{**confirmation, **extra}]
        outside = {**fields, "reviewer": "outside", "vendor": "anthropic", "model": "sonnet",
                   "external_review": {"status": "completed", "reason": None,
                       "executor": "claude", "requested_model": "sonnet",
                       "requested_effort": "high", "requested_family": "anthropic",
                       "evidence_level": "accepted-explicit-settings",
                       "observed_model": "claude-sonnet-4-5", "observed_effort": None,
                       "review_output": yaml.safe_dump(fields)}}
        prepared, failure = reviewers.attach_outside_receipt(
            [{"vendor": "openai", "lens": "plan"}, outside], "anthropic", target)
        assert (failure is None) is accepted, failure
        if accepted:
            assert prepared[1]["probe_confirmations"] == fields["probe_confirmations"]
            if "native_run" in extra:
                outside["probe_confirmations"] = [{**confirmation, "native_run": {**native, "run_id": "forged"}}]
                _, mismatch = reviewers.attach_outside_receipt(
                    [{"vendor": "openai", "lens": "plan"}, outside], "anthropic", target)
                assert mismatch and "differs" in mismatch
        else:
            assert "malformed probe confirmations" in failure


def test_sonnet_alias_cannot_accept_opus_observation():
    calls = []

    def runner(argv, **kwargs):
        calls.append(argv)
        output = {"result": "ok", "modelUsage": {"claude-opus-4-1": {}}}
        return subprocess.CompletedProcess(argv, 0, json.dumps(output), "")

    result = external_review.execute("claude", "sonnet", "high", "anthropic",
                                     "/repo", "review", runner=runner)
    assert result["status"] == "failed"
    assert result["review_output"] is None
    assert len(calls) == 1


def test_model_list_error_is_failed_discovery():
    def runner(argv, **kwargs):
        response = {"jsonrpc": "2.0", "id": 2,
                    "error": {"code": -32000, "message": "not initialized"}}
        return subprocess.CompletedProcess(argv, 0, json.dumps(response), "")

    result = external_review.discover("codex", "/repo", runner=runner)
    assert result["status"] == "failed"
    assert result["reason"].startswith("discovery-error:")
    assert "not initialized" in result["reason"]


DRIVER = """
import io, os, sys
sys.path.insert(0, sys.argv[1])
import external_review as er
er.CODEX_DISCOVERY_TIMEOUT = 2
out = io.StringIO()
er.main(["--list-candidates", "--executor", "codex", "--scope", os.getcwd()], out=out)
print(out.getvalue())
"""


def test_codex_app_server_descendant_holds_stdout_times_out(tmp_path):
    """A codex whose child keeps stdout open must still time out promptly."""
    fake = tmp_path / "bin" / "codex"
    fake.parent.mkdir()
    fake.write_text("#!/bin/sh\nsleep 60 &\nsleep 60\n")
    fake.chmod(fake.stat().st_mode | stat.S_IEXEC)
    env = dict(os.environ, PATH=f"{fake.parent}{os.pathsep}{os.environ['PATH']}")
    try:
        out = subprocess.run([sys.executable, "-c", DRIVER, str(SCRIPTS)],
                             env=env, cwd=tmp_path, capture_output=True,
                             text=True, timeout=45)  # below the fake's 60 s
    except subprocess.TimeoutExpired:
        raise AssertionError("discovery hung past its 2s timeout")
    assert json.loads(out.stdout)["reason"] == "discovery-timeout: 2s", out


def test_unreadPromptOverPipeBuffer_timesOutAtLimit(tmp_path, monkeypatch):
    """A CLI that never reads the review prompt must still stop at the limit.

    The prompt (1 MiB) exceeds the pipe buffer, so writing it blocks until
    the child reads or exits. The fake answers its first run, the probe;
    its second run, the review, sleeps 60 s without reading anything.
    """
    import io
    import time
    fake = tmp_path / "bin" / "claude"
    started = tmp_path / "review-started"
    fake.parent.mkdir()
    probed = tmp_path / "probed"
    fake.write_text(
        f"#!{sys.executable}\nimport json, os, sys, time\n"
        f"if not os.path.exists({str(probed)!r}):\n"
        f"    open({str(probed)!r}, 'w').close()\n"
        "    print(json.dumps({'result': 'ok', 'modelUsage': {'claude-sonnet-4-5': {}}}))\n"
        "    sys.exit(0)\n"
        f"open({str(started)!r}, 'w').write(str(os.getpid()))\n"
        "time.sleep(60)\n")
    fake.chmod(fake.stat().st_mode | stat.S_IEXEC)
    monkeypatch.setenv("PATH", f"{fake.parent}{os.pathsep}{os.environ['PATH']}")
    start_limit_when_ready(monkeypatch, started)
    out = io.StringIO()
    start = time.monotonic()
    external_review.main(
        ["--executor", "claude", "--model", "sonnet", "--effort", "high",
         "--family", "anthropic", "--scope", str(tmp_path),
         "--probe-timeout-seconds", "2", "--review-timeout-seconds", "3"],
        stdin=io.StringIO("x" * (1 << 20)), out=out)
    assert json.loads(out.getvalue())["reason"] == "execution-timeout: 3s", out.getvalue()
    assert started.exists(), "review must reach the blocked-input branch before timing out"
    with pytest.raises(ProcessLookupError):
        os.kill(int(started.read_text()), 0)
    assert time.monotonic() - start < HANG_GUARD
