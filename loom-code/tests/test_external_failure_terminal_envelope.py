# concern: Nonterminal Claude JSON must not impersonate a trusted API failure.
"""Only a terminal CLI result may establish a failure reason."""

import json
import subprocess

import external_review as review
import pytest


@pytest.mark.parametrize("terminal_reason", ["api_error", "rapid_refill_breaker"])
def test_claude_assistantenvelope_unknown(terminal_reason):
    """An assistant message carrying error-like keys is not CLI error evidence."""
    def runner(argv, **kwargs):
        output = {"type": "assistant", "is_error": True,
                  "terminal_reason": terminal_reason, "api_error_status": 429,
                  "result": "session limit"}
        return subprocess.CompletedProcess(argv, 1, json.dumps(output), "")

    result = review.execute("claude", "sonnet", "high", "anthropic",
                            "/repo", "review", runner=runner)
    assert result["status"] == "failed"
    assert result["reason"] == "probe-exit-1: unknown error"
