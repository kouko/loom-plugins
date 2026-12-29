"""Adversarial probes for the agy language anchor's current-turn look-back.

``hooks/agy_adapter.py`` now scans back to the latest USER_INPUT step and
anchors on the latest loom SKILL.md ``read_file`` in that span. These probes
feed hostile or boundary transcripts through the real adapter (subprocess,
TMPDIR isolated) and require: at most one anchor per skill read in the current
turn, never an anchor for an earlier turn, no crash, and first-turn session
context never lost. A failing probe is a finding against the change.
"""
from __future__ import annotations

import importlib.util
import json
import os
import subprocess
import sys
from pathlib import Path

PLUGIN_ROOT = Path(__file__).resolve().parents[1]
ADAPTER = PLUGIN_ROOT / "hooks" / "agy_adapter.py"
_spec = importlib.util.spec_from_file_location("loom_language_anchor",
                                               PLUGIN_ROOT / "hooks" / "language-anchor.py")
_anchor = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_anchor)
ANCHOR_TEXT = _anchor.ANCHOR_TEXT
JA_TURN = "この変更が仕様に合っているかどうかを確認してください。よろしくお願いします。"
SKILL_A = "/Users/u/.gemini/config/plugins/loom-code/skills/build/SKILL.md"
SKILL_B = "/Users/u/.gemini/config/plugins/loom-workflow/skills/recap-state/SKILL.md"
OTHER_SKILL = "/Users/u/.gemini/config/plugins/other-plugin/skills/build/SKILL.md"


def _run(payload: dict, tmp_path: Path, timeout: int = 60) -> dict:
    env = {k: v for k, v in os.environ.items()
           if k not in ("LOOM_CODE_MODE", "ANTIGRAVITY_CONVERSATION_ID")}
    env["TMPDIR"] = str(tmp_path)
    result = subprocess.run([sys.executable, str(ADAPTER), "pre-invocation"],
                            input=json.dumps(payload), capture_output=True, text=True,
                            cwd=str(PLUGIN_ROOT), env=env, timeout=timeout)
    assert result.returncode == 0, result.stderr
    return json.loads(result.stdout)


def _user(text: str, index=None) -> dict:
    step = {"source": "USER_EXPLICIT", "type": "USER_INPUT",
            "content": f"<USER_REQUEST>\n{text}\n</USER_REQUEST>"}
    if index is not None:
        step["step_index"] = index
    return step


def _view(path: str, index=None, quoted: bool = False) -> dict:
    value = json.dumps(path) if quoted else path
    step = {"source": "MODEL", "type": "PLANNER_RESPONSE",
            "tool_calls": [{"name": "read_file", "args": {"Path": value}}]}
    if index is not None:
        step["step_index"] = index
    return step


def _result(index=None) -> dict:
    step = {"source": "MODEL", "type": "GENERIC", "content": "File Path: SKILL.md"}
    if index is not None:
        step["step_index"] = index
    return step


def _write(tmp_path: Path, steps: list, tail: str = "") -> Path:
    path = tmp_path / "transcript.jsonl"
    with path.open("w", encoding="utf-8") as fh:
        for step in steps:
            fh.write(json.dumps(step, ensure_ascii=False) + "\n")
        fh.write(tail)
    return path


def _payload(transcript: Path, num: int = 1, initial: int = 5) -> dict:
    return {"conversationId": "conv-adv", "workspacePaths": [], "invocationNum": num,
            "initialNumSteps": initial, "transcriptPath": str(transcript)}


def _anchors(out: dict) -> int:
    steps = out.get("injectSteps", [])
    for s in steps:
        assert "ephemeralMessage" not in s, s
    return sum((s.get("systemMessage") or {}).get("systemMessage") == ANCHOR_TEXT for s in steps)


def test_anchor_no_user_input_anchors_once(tmp_path):
    """A transcript with a skill read but no USER_INPUT at all exits cleanly with one anchor:
    no user text is needed now that nothing is detected."""
    transcript = _write(tmp_path, [_view(SKILL_A, 0), _result(1)])
    assert _anchors(_run(_payload(transcript), tmp_path)) == 1


def test_anchor_earlier_turn_read_with_steps_after_new_turn_silent(tmp_path):
    """A current turn without a read never anchors on an earlier turn's read,
    even when model steps already follow the user's message."""
    transcript = _write(tmp_path, [_user(JA_TURN, 0), _view(SKILL_A, 1), _result(2),
                                   _user(JA_TURN, 3), _user(JA_TURN, 4), _result(5)])
    assert _run(_payload(transcript), tmp_path) == {}


def test_anchor_previous_turn_read_then_english_turn_silent(tmp_path):
    """Anchored read in turn 1, then an English turn with no read: no repeat anchor."""
    steps = [_user(JA_TURN, 0), _view(SKILL_A, 1), _result(2)]
    assert _anchors(_run(_payload(_write(tmp_path, steps)), tmp_path)) == 1
    steps += [_user("Please confirm that this change matches the specification.", 3)]
    assert _run(_payload(_write(tmp_path, steps), num=0), tmp_path) == {}


def test_anchor_partial_last_line_still_anchors(tmp_path):
    """A half-written trailing line neither crashes nor hides the read."""
    path = _write(tmp_path, [_user(JA_TURN, 0), _view(SKILL_A, 1), _result(2)],
                  tail='{"type": "USER_INPUT", "content": "')
    assert _anchors(_run(_payload(path), tmp_path)) == 1


def test_anchor_two_skills_one_turn_once_each(tmp_path):
    """Two different loom skills in one turn: one anchor per read, then silence."""
    steps = [_user(JA_TURN, 0), _view(SKILL_A, 1), _result(2)]
    counts = [_anchors(_run(_payload(_write(tmp_path, steps)), tmp_path))]
    steps += [_view(SKILL_B, 3, quoted=True), _result(4)]
    counts.append(_anchors(_run(_payload(_write(tmp_path, steps), num=2), tmp_path)))
    counts.append(_anchors(_run(_payload(_write(tmp_path, steps), num=3), tmp_path)))
    assert counts == [1, 1, 0]


def test_anchor_same_skill_duplicate_step_index_once(tmp_path):
    """The same skill read twice under a duplicated step_index anchors only once."""
    steps = [_user(JA_TURN, 0), _view(SKILL_A, 1), _result(2)]
    first = _anchors(_run(_payload(_write(tmp_path, steps)), tmp_path))
    steps += [_view(SKILL_A, 1), _result(2)]
    second = _anchors(_run(_payload(_write(tmp_path, steps), num=2), tmp_path))
    assert (first, second) == (1, 0)


def test_anchor_interleaved_non_loom_skill_still_anchors_once(tmp_path):
    """A non-loom SKILL.md read after the loom read neither hides nor repeats the anchor."""
    steps = [_user(JA_TURN, 0), _view(SKILL_A, 1), _view(OTHER_SKILL, 2), _result(3)]
    first = _anchors(_run(_payload(_write(tmp_path, steps)), tmp_path))
    steps += [_view(OTHER_SKILL, 4), _result(5)]
    second = _anchors(_run(_payload(_write(tmp_path, steps), num=2), tmp_path))
    assert (first, second) == (1, 0)


def test_anchor_null_step_index_across_turns_anchors_each_turn(tmp_path):
    """Explicit null step_index must not make a later turn's read look already anchored."""
    steps = [_user(JA_TURN, None), _view(SKILL_A, None), _result(None)]
    for step in steps:
        step["step_index"] = None
    first = _anchors(_run(_payload(_write(tmp_path, steps)), tmp_path))
    later = [_user(JA_TURN), _view(SKILL_B), _result()]
    for step in later:
        step["step_index"] = None
    second = _anchors(_run(_payload(_write(tmp_path, steps + later), num=1), tmp_path))
    assert (first, second) == (1, 1)


def test_anchor_non_integer_step_index_no_crash(tmp_path):
    """A dict-valued step_index is tolerated: one anchor, then silence."""
    steps = [_user(JA_TURN, 0), _view(SKILL_A, {"x": [1, "二"]}), _result("3")]
    first = _anchors(_run(_payload(_write(tmp_path, steps)), tmp_path))
    second = _anchors(_run(_payload(_write(tmp_path, steps), num=2), tmp_path))
    assert (first, second) == (1, 0)


def test_anchor_malformed_later_step_still_anchors(tmp_path):
    """A MODEL step with non-list tool_calls after the loom read must not drop the anchor."""
    steps = [_user(JA_TURN, 0), _view(SKILL_A, 1), {"source": "MODEL", "type": "GENERIC",
                                                    "step_index": 2, "tool_calls": 5}]
    assert _anchors(_run(_payload(_write(tmp_path, steps)), tmp_path)) == 1
