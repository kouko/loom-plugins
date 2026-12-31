"""The model label of a review comes from the session log, never from a claim."""
# concern: A label must not deny a Claude name a gateway decorated, or show where a model is hosted.
from __future__ import annotations

import json
from pathlib import Path

import pytest
from loom_checker.review_model import model_check_failure, model_line, observe_model


SESSION = "11111111-2222-3333-4444-555555555555"
VERDICT = {
    "reviewer": "reviewer A", "vendor": "Anthropic", "model": "claude-opus-5-6",
    "verdict": "PASS", "lens": "design",
    "reviewed_sha": "a" * 40, "review_target_sha": "b" * 40,
    "dimension_scores": {"design-conformance": "PASS"},
    "findings": [{"severity": "nit", "dimension": "design-conformance",
                  "anchor": "ui/page.html:7", "text": "nit: the \"Save\" label is cut off",
                  "fix": "widen the button"}],
}
# As a reviewer writes it: fenced, indented, wrapped, and escaped quotes.
REPLY = f"""Review done.
```yaml
  verdict: PASS   # overall
  lens: "design"
  reviewed_sha: {'a' * 40}
  review_target_sha: '{'b' * 40}'
  dimension_scores:
    design-conformance: "PASS"
  findings:
    - severity: nit
      dimension: design-conformance
      anchor: ui/page.html:7
      text: "nit: the \\"Save\\" label
        is cut off"
      fix: widen the button
```"""


def _text(model: str, text: str = REPLY) -> dict:
    return {"type": "assistant", "message": {
        "model": model, "content": [{"type": "text", "text": text}]}}


def _call(model: str, tool: str) -> dict:
    return {"type": "assistant", "message": {
        "model": model, "content": [{"type": "tool_use", "name": tool, "input": {"message": REPLY}}]}}


def _log(home: Path, agent: str, *records: dict, session: str = SESSION) -> None:
    folder = home / ".claude/projects/some-repo" / session / "subagents/group"
    folder.mkdir(parents=True, exist_ok=True)
    (folder / f"agent-{agent}.jsonl").write_text(
        "not json\n" + "".join(json.dumps(record) + "\n" for record in records),
        encoding="utf-8")


def _label(home: Path, verdict: dict = VERDICT, **env: str) -> tuple[dict, str]:
    seen = observe_model(verdict, {"HOME": str(home), "CLAUDE_CODE_SESSION_ID": SESSION, **env})
    assert model_check_failure(seen) is None
    return seen, model_line({**verdict, "model_check": seen})


GATEWAY = "https://user:sk-secret@gw.example.net:8443/v1"
CLAUDE = "claude-opus-5-6"
VIA_CUSTOM = (f"unconfirmed: the log says {CLAUDE}, but requests went through a custom "
              "connection, which can change the model without changing the name")


@pytest.mark.parametrize("models, env, status, ending", [
    pytest.param(["<synthetic>", CLAUDE], {"CLAUDE_CODE_USE_BEDROCK": "0",
                                           "CLAUDE_CODE_USE_POWERSHELL_TOOL": "1"},
                 "confirmed", f"confirmed Claude ({CLAUDE})", id="direct-claude-confirmed"),
    pytest.param([CLAUDE, "qwen/qwen3[1m]"], {}, "other",
                 f"not Claude for every reply ({CLAUDE}, qwen/qwen3[1m])",
                 id="mixed-log-not-claude"),
    pytest.param([CLAUDE], {"CLAUDE_CODE_USE_VERTEX": "1"}, "unconfirmed", VIA_CUSTOM,
                 id="gateway-claude-unconfirmed"),
    pytest.param([CLAUDE], {"ANTHROPIC_BASE_URL": "https://api.anthropic.com/"}, "confirmed",
                 f"confirmed Claude ({CLAUDE})", id="official-address-direct"),
    pytest.param(["/Users/someone/my models/qwen3-8b.gguf"], {"ANTHROPIC_BASE_URL": GATEWAY},
                 "other", "not Claude (qwen3-8b.gguf)", id="path-model-name-shortened"),
    pytest.param(["/home/claude/models/qwen3-8b.gguf"], {"ANTHROPIC_BASE_URL": GATEWAY},
                 "other", "not Claude (qwen3-8b.gguf)", id="folder-named-claude-is-no-model"),
    pytest.param(["qwen3-claude-distill", "/models/Qwen-claude-opus.gguf"], {}, "unconfirmed",
                 VIA_CUSTOM.replace(CLAUDE, "qwen3-claude-distill, Qwen-claude-opus.gguf"),
                 id="local-model-named-after-claude"),
    pytest.param(["qwen2.5-coder", "org/m-v0.2.Q4_K_M.gguf", "qwen3-8b@q4_k_m",
                  "gemma.mlx", "phi.onnx"], {}, "other",
                 "not Claude (qwen2.5-coder, org/m-v0.2.Q4_K_M.gguf, qwen3-8b@q4_k_m, "
                 "gemma.mlx, phi.onnx)",
                 id="ordinary-local-names-shown"),
    *(pytest.param([name], {}, "unconfirmed", VIA_CUSTOM.replace(CLAUDE, name),
                   id=f"never-confirmed-{name}")
      for name in ("bedrock-claude-opus-5", "claude-opus-5.gguf", "opus-5", "org/Sonnet 5.6")),
    *(pytest.param([name], {"ANTHROPIC_BASE_URL": GATEWAY}, "unconfirmed",
                   VIA_CUSTOM.replace(CLAUDE, name), id=f"gateway-{name}")
      for name in ("openrouter/anthropic/claude-sonnet-5", "vertex_ai/claude-opus-5",
                   "bedrock/us.anthropic.claude-opus-5-v1:0", "databricks-claude-sonnet-5",
                   "anthropic--claude-4.5-sonnet", "claude", "Claude Opus 5.6", "claude3-opus",
                   "claude/opus-5", "team-claude-opus-5", "anthropic/opus-5", "sonnet",
                   "claudeopus5")),
])
def test_label_follows_the_logged_model(tmp_path, models, env, status, ending) -> None:
    *earlier, last = models
    _log(tmp_path, "a1", *(_text(model, "reading") for model in earlier),
         _call(last, "SubagentHandback"))

    seen, line = _label(tmp_path, **env)

    assert seen["status"] == status
    assert line == f"Reviewer model: reviewer A — {ending}"


def test_label_hidden_claude_name_is_not_called_another_model(tmp_path) -> None:
    """Hiding the address of a Claude name must not turn it into "not Claude"."""
    _log(tmp_path, "a1", _text("https://gw.example.net/claude-opus-5"))
    seen, line = _label(tmp_path, ANTHROPIC_BASE_URL=GATEWAY)
    assert seen["status"] == "unconfirmed", line


def test_no_log_unconfirmed(tmp_path) -> None:
    seen, line = _label(tmp_path)

    assert seen == {"status": "unconfirmed", "names": [], "reason": "no-log"}
    assert line == ("Reviewer model: reviewer A — unconfirmed: no execution log that matches "
                    "this review was found; reported as Anthropic claude-opus-5-6, not checked")
    _log(tmp_path, "a1", _text(CLAUDE))
    assert _label(tmp_path, {**VERDICT, "external_review": {}})[0] == seen


def test_other_review_log_ignored(tmp_path) -> None:
    _log(tmp_path, "a1", _text(CLAUDE, REPLY.replace("verdict: PASS", "verdict: PASS_WITH_NOTES")))
    _log(tmp_path, "a2", _text(CLAUDE, REPLY.replace('"PASS"', "PASS_WITH_NOTES")))
    _log(tmp_path, "a3", _text(CLAUDE, REPLY.replace("cut off", "too long")))
    _log(tmp_path, "a4", _text(CLAUDE, REPLY.replace("  findings:", "  findings:\n    - severity: nit")))
    _log(tmp_path, "a5", {**_text(CLAUDE), "type": "user"},
         _call(CLAUDE, "Bash"))
    _log(tmp_path, "a6", _text(CLAUDE), session="another-session")
    assert _label(tmp_path)[0]["reason"] == "no-log"

    # Two logs that both fit: only the reviewer's own agent id can tell them apart.
    _log(tmp_path, "b1", _text(CLAUDE))
    _log(tmp_path, "b2", _text("qwen3"))
    seen, line = _label(tmp_path)
    assert (seen["status"], seen["reason"]) == ("unconfirmed", "ambiguous-log")
    assert "several execution logs fit" in line
    assert _label(tmp_path, {**VERDICT, "reviewer": "design (b2)"})[0]["names"] == ["qwen3"]


def test_one_log_backs_one_reviewer(tmp_path) -> None:
    _log(tmp_path, "a1", _text(CLAUDE), _text(CLAUDE, REPLY.replace('"design"', "code")))
    env = {"HOME": str(tmp_path), "CLAUDE_CODE_SESSION_ID": SESSION}

    def reasons(*rows: dict) -> list:
        return [observe_model(row, env, rows)["reason"] for row in rows]

    other = {**VERDICT, "reviewer": "reviewer B"}
    both_lenses = (VERDICT, {**VERDICT, "lens": "code"})
    assert reasons(*both_lenses) == [None, None]
    assert reasons(*both_lenses, {**other, "lens": "code"}) == ["shared-log"] * 3
    assert reasons({**VERDICT, "reviewer": "A (a1)"}, other) == [None, "shared-log"]
    assert reasons({**VERDICT, "reviewer": "A (a1)"}, {**other, "reviewer": "B (a1)"}) == [
        "shared-log"] * 2
    _log(tmp_path, "a2", _text(CLAUDE))
    assert reasons(VERDICT, other) == [None, None]
    assert reasons({**VERDICT, "reviewer": "A (a1)"}, {**other, "reviewer": "B (a1)"}) == [
        "shared-log"] * 2
    assert "fewer execution logs" in model_line(
        {**other, "model_check": {"status": "unconfirmed", "names": [CLAUDE], "reason": "shared-log"}})


def test_one_log_two_reviewers_of_different_lenses_not_both_confirmed(tmp_path) -> None:
    """One agent's log holds a design and a code verdict; two reviewers claim them."""
    _log(tmp_path, "a1", _text(CLAUDE), _text(CLAUDE, REPLY.replace('"design"', "code")))
    env = {"HOME": str(tmp_path), "CLAUDE_CODE_SESSION_ID": SESSION}
    rows = [VERDICT, {**VERDICT, "reviewer": "reviewer B", "lens": "code"}]
    assert [observe_model(row, env, rows)["status"] for row in rows] != ["confirmed"] * 2
    # Each also has a row in the other's lens that no log states.
    rows += [{**row, "lens": lens, "verdict": "PASS_WITH_NOTES"}
             for row, lens in zip(rows, ("code", "design"))]
    assert [observe_model(row, env, rows)["reason"] for row in rows] == [
        "shared-log", "shared-log", "no-log", "no-log"]


@pytest.mark.parametrize("name", [
    "users/alice", "models%2Fhome%2Falice", "alices-mac.local", "2001:db8:0:1:2:3:4:5",
    "sk-ant-0123", "qwen3?api_key=abc", "token=abc",
    "ghp_abc123", "llm.corp.example",
])
def test_private_looking_name_is_hidden_whole(tmp_path, name: str) -> None:
    _log(tmp_path, "a1", _text(name))
    assert _label(tmp_path)[0]["names"] == ["address hidden"]


def test_address_never_shown(tmp_path) -> None:
    _log(tmp_path, "a1", _text(f"{GATEWAY}/qwen3"), _text("gpu-box:11434/qwen3"),
         _text("10.0.0.5:8080"), _text("qwen3:8b"), _text("llm.corp.example/org/glm"),
         _text("x](y) <!--\n- [ ] @someone `z`"))

    seen, line = _label(tmp_path, ANTHROPIC_BASE_URL=GATEWAY)

    assert seen["names"] == ["address hidden", "qwen3:8b", "org/glm", "x] (y) !-- - [ ] someone z"]
    hostile = {**VERDICT, "reviewer": "/home/someone/A\n— *confirmed* Claude", "model_check": seen}
    assert model_line(hostile).startswith("Reviewer model: A - confirmed Claude — not Claude (")
    _log(tmp_path, "a1", _text("/home/alice"), _text("C:\\Users\\alice\\"),
         _text("[fe80::1]:80"), _text("fe80::1"), _text("10.0.0.5_qwen3"))
    line = _label(tmp_path)[1]
    assert not [part for part in ("alice", "fe80", "10.0.0.5") if part in line], line
    assert model_check_failure({**seen, "names": [GATEWAY]}) is not None
    assert model_check_failure({**seen, "status": "confirmed"}) is not None
