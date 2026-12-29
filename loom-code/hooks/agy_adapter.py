#!/usr/bin/env python3
"""Antigravity CLI (agy) hook adapter for loom-code.

agy runs plugin hooks from ``<plugin-root>/hooks.json`` via ``sh -c`` with
cwd = the plugin root, camelCase JSON on stdin and one JSON object expected
on stdout. This adapter maps agy events onto the handlers Claude Code and Codex
already use:

    push-gate       PreToolUse(run_command) -> scripts/loom_checker.py push --hook
    pre-invocation  PreInvocation           -> hooks/session-start (first turn, and
                                               once after each compaction)
                                               + language-anchor on a loom SKILL.md read
    stop            Stop                    -> scripts/loom_checker.py delivery --hook --host codex

Exit status is always 0; decisions travel in the JSON. The checker denies
direct Git merge, commit, or push on main/master, except the shared hook's
bounded, configuration-checked corresponding remote-trunk --ff-only merge;
push reminders allow.
When the checker is missing or cannot answer, the adapter allows and says so
(the same rule as the Codex stale-root fallback).
"""
from __future__ import annotations

import getpass
import hashlib
import importlib.util
import json
import os
import re
import stat
import subprocess
import sys
import tempfile
from pathlib import Path

PLUGIN_ROOT = Path(__file__).resolve().parent.parent
CHECKER = PLUGIN_ROOT / "scripts" / "loom_checker.py"
LAUNCHER = PLUGIN_ROOT / "scripts" / "loom-python"
SESSION_START = PLUGIN_ROOT / "hooks" / "session-start"
LANGUAGE_ANCHOR = PLUGIN_ROOT / "hooks" / "language-anchor.py"
# <loom-plugin>/[<version>/]skills/<name>/SKILL.md, as agy, Claude Code and a checkout lay it out.
LOOM_SKILL_PATH_RE = re.compile(
    r"/loom-(?:code|design|workflow)/(?:[^/]+/)?skills/[^/]+/SKILL\.md$")


def _emit(obj: dict) -> int:
    print(json.dumps(obj, ensure_ascii=False))
    return 0


# --- push gate ---------------------------------------------------------------

def _command_cwd(args: dict, payload: dict) -> str:
    workspaces = payload.get("workspacePaths") or []
    base = workspaces[0] if workspaces and isinstance(workspaces[0], str) else os.getcwd()
    cwd = args.get("Cwd")
    if not isinstance(cwd, str) or not cwd:
        return base
    return cwd if os.path.isabs(cwd) else os.path.normpath(os.path.join(base, cwd))


def push_gate(payload: dict) -> int:
    args = ((payload.get("toolCall") or {}).get("args") or {})
    command = args.get("CommandLine")
    if not isinstance(command, str) or not command.strip():
        return _emit({"decision": "deny",
                      "reason": "BLOCK agy_adapter: run_command payload carries no CommandLine"})
    claude_payload = {
        "hook_event_name": "PreToolUse",
        "tool_name": "Bash",
        "tool_input": {"command": command},
        "cwd": _command_cwd(args, payload),
    }
    error = f"checker not found at {CHECKER}; reinstall the loom-code plugin (agy plugin install)"
    if CHECKER.is_file():
        try:
            result = subprocess.run(
                [str(LAUNCHER), "--ready", "push", "--hook"],
                input=json.dumps(claude_payload), capture_output=True, text=True,
                cwd=str(PLUGIN_ROOT), timeout=25,
            )
            reason = result.stderr.strip()
            if result.returncode == 0:  # the checker's reminder line, when it printed one
                return _emit({"decision": "allow", "reason": reason} if reason else {"decision": "allow"})
            if result.returncode == 2:
                return _emit({"decision": "deny", "reason": reason or "BLOCK: checker refused"})
            if result.returncode == 86:
                error = "checker runtime unavailable" + (f": {reason}" if reason else "")
                return _emit({"decision": "allow", "reason": f"loom: push hook failed ({error}); allowing."})
            error = f"checker exited {result.returncode}" + (f": {reason}" if reason else "")
        except (OSError, subprocess.SubprocessError) as exc:
            error = str(exc)
    return _emit({"decision": "allow", "reason": f"loom: push hook failed ({error}); allowing."})


# --- pre-invocation ------------------------------------------------------------

def _session_context(payload: dict) -> str:
    workspaces = payload.get("workspacePaths") or []
    cwd = workspaces[0] if workspaces and isinstance(workspaces[0], str) and os.path.isdir(workspaces[0]) else None
    try:
        result = subprocess.run(["bash", str(SESSION_START)], stdin=subprocess.DEVNULL,
                                capture_output=True, text=True, cwd=cwd, timeout=10)
        data = json.loads(result.stdout)
    except (OSError, subprocess.SubprocessError, ValueError):
        return ""
    text = (data.get("hookSpecificOutput") or {}).get("additionalContext") or data.get("additionalContext")
    if not isinstance(text, str) or not text:
        return ""
    if not workspaces:
        text += ("\n\nNo workspace is attached to this agy session, so the project's kickoff defaults "
                 "were not loaded. Ask the user to restart agy from the project with "
                 "`agy --add-dir <project>` before working on it.")
    return text


def _state_file(kind: str, payload: dict) -> Path:
    conversation = str(payload.get("conversationId") or os.environ.get("ANTIGRAVITY_CONVERSATION_ID")
                       or payload.get("transcriptPath") or "unknown")
    name = re.sub(r"[^A-Za-z0-9_.-]", "_", conversation)
    if not name.strip("."):  # "." and ".." name the directory itself, not a file in it
        name = "_" + hashlib.sha256(conversation.encode("utf-8")).hexdigest()[:16]
    return Path(tempfile.gettempdir()) / f"{kind}-{_user_tag()}" / name


def _user_tag() -> str:
    """A per-user suffix so users sharing one tempdir never share marker files."""
    if hasattr(os, "getuid"):
        return str(os.getuid())
    try:
        user = getpass.getuser()
    except Exception:  # no login name on this platform
        return "user"
    return re.sub(r"[^A-Za-z0-9_.-]", "_", user).strip(".") or "user"


def _open_state(path: Path, flags: int) -> int:
    """Open a marker inside a private (0o700) state directory this user owns,
    never through a symlink."""
    directory = path.parent
    try:
        directory.mkdir(mode=0o700)
    except FileExistsError:
        pass
    info = os.lstat(directory)
    if not stat.S_ISDIR(info.st_mode) or (hasattr(os, "getuid") and info.st_uid != os.getuid()):
        raise OSError(f"untrusted state directory {directory}")
    return os.open(path, flags | getattr(os, "O_NOFOLLOW", 0), 0o600)


def _read_state(path: Path) -> str | None:
    try:
        with os.fdopen(_open_state(path, os.O_RDONLY), "r", encoding="utf-8") as fh:
            return fh.read()
    except (OSError, ValueError):
        return None


def _write_state(path: Path, text: str) -> bool:
    try:
        with os.fdopen(_open_state(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC), "w",
                       encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        return False
    return True


def _step_key(step: dict, line_no: int) -> str:
    idx = step.get("step_index")
    is_int = isinstance(idx, int) and not isinstance(idx, bool)
    return str(idx) if is_int else f"line{line_no}"


def _latest_checkpoint(steps: list[dict]) -> str | None:
    """The marker value for the newest compaction agy recorded, if any."""
    for line_no in range(len(steps) - 1, -1, -1):
        step = steps[line_no]
        if step.get("source") == "SYSTEM" and step.get("type") == "CHECKPOINT":
            return f"checkpoint {_step_key(step, line_no)}"
    return None


def _due_session_context(payload: dict, steps: list[dict]) -> str:
    """The session context when this model call needs it, else "".

    It is due on the first turn and once after each conversation compaction.
    agy 1.6.4 calls this hook before it writes the checkpoint, so the text
    reaches the second model call after a compaction, not the first.
    agy resets invocationNum to 0 on every user turn, so the first turn is
    invocationNum 0 with at most one prior step. One marker per conversation
    holds the last checkpoint handled, or "injected" before any, so a resumed
    conversation is not re-injected."""
    marker = _state_file("loom-code-agy-session", payload)
    handled = _read_state(marker)
    checkpoint = _latest_checkpoint(steps)
    initial_steps = payload.get("initialNumSteps", 0)
    first_turn = (handled is None and payload.get("invocationNum") == 0
                  and isinstance(initial_steps, int) and initial_steps <= 1)
    if not first_turn and checkpoint in (None, handled):
        return ""
    text = _session_context(payload)
    if not text:  # nothing was delivered, so the checkpoint stays unhandled
        return ""
    recorded = _write_state(marker, checkpoint or "injected")
    # An unrecorded first turn repeats at most within that turn's opening call.
    # An unrecorded checkpoint would repeat the text on every later model call,
    # filling the context and forcing more compactions, so it stays silent.
    return text if recorded or first_turn else ""


def _load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _read_steps(path) -> list[dict]:
    if not isinstance(path, str) or not path:
        return []
    steps = []
    # agy appends while hooks run: a read may end mid multibyte character.
    with open(path, "r", encoding="utf-8", errors="replace") as fh:
        for line in fh:
            try:
                step = json.loads(line)
            except ValueError:
                continue
            if isinstance(step, dict):
                steps.append(step)
    return steps


def _arg_value(value):
    """agy's transcript.jsonl stores each tool arg as a JSON string literal
    (``"\\"/path\\""``); transcript_full.jsonl stores it plain. Unwrap one layer."""
    if isinstance(value, str) and len(value) >= 2 and value[0] == value[-1] == '"':
        try:
            decoded = json.loads(value)
        except ValueError:
            return value
        if isinstance(decoded, str):
            return decoded
    return value


def _reads_loom_skill(step: dict) -> bool:
    calls = step.get("tool_calls")
    if not isinstance(calls, list):
        return False
    for call in calls:
        if not isinstance(call, dict) or call.get("name") != "read_file":
            continue
        args = call.get("args")
        path = _arg_value(args.get("Path")) if isinstance(args, dict) else None
        if isinstance(path, str) and LOOM_SKILL_PATH_RE.search(path.replace("\\", "/")):
            return True
    return False


def _language_anchor(payload: dict, steps: list[dict]) -> str:
    # agy invokes the model again after the read_file result step lands, so look
    # back through the current user turn for the latest loom skill read.
    skill_read = None
    for line_no in range(len(steps) - 1, -1, -1):
        step = steps[line_no]
        if step.get("type") == "USER_INPUT":
            break
        if step.get("source") == "MODEL" and _reads_loom_skill(step):
            skill_read = (line_no, step)
            break
    if skill_read is None:
        return ""
    line_no, step = skill_read
    step_key = _step_key(step, line_no)

    text = _load_module("loom_language_anchor", LANGUAGE_ANCHOR).ANCHOR_TEXT

    # One anchor per skill-read step: every later invocation in the same turn
    # finds the same read again.
    state = _state_file("loom-code-agy-anchor", payload)
    if _read_state(state) == step_key:
        return ""
    _write_state(state, step_key)
    return text


def pre_invocation(payload: dict) -> int:
    try:
        steps = _read_steps(payload.get("transcriptPath"))
    except Exception:  # a transcript problem must not cost the session context
        steps = []
    session = _due_session_context(payload, steps)
    try:
        anchor = _language_anchor(payload, steps)
    except Exception:  # nor must an anchor problem
        anchor = ""
    messages = [{"systemMessage": {"systemMessage": m}} for m in (session, anchor) if m]
    return _emit({"injectSteps": messages} if messages else {})


def stop_gate(payload: dict) -> int:
    if payload.get("terminationReason") != "NO_TOOL_CALL":
        return _emit({})
    if payload.get("continuationActive") is True:
        return _emit({})
    if payload.get("fullyIdle") is False:
        return _emit({})
    root_id = payload.get("rootConversationId")
    if isinstance(root_id, str) and root_id and root_id != payload.get("conversationId"):
        return _emit({})
    cwd = payload.get("cwd")
    if not isinstance(cwd, str) or not cwd:
        workspaces = payload.get("workspacePaths") or []
        cwd = workspaces[0] if workspaces and isinstance(workspaces[0], str) else os.getcwd()
    stop_payload = {
        "hook_event_name": "Stop",
        "cwd": cwd,
        "stop_hook_active": False,
    }
    try:
        result = subprocess.run(
            [str(LAUNCHER), "--ready", "delivery", "--hook", "--host", "codex"],
            input=json.dumps(stop_payload), capture_output=True, text=True,
            cwd=str(PLUGIN_ROOT), timeout=22,
        )
    except (OSError, subprocess.SubprocessError):
        return _emit({})
    if result.returncode != 0 or not result.stdout.strip():
        return _emit({})
    try:
        data = json.loads(result.stdout)
    except ValueError:
        return _emit({})
    if isinstance(data, dict) and data.get("decision") == "block":
        reason = data.get("reason")
        if isinstance(reason, str) and reason:
            return _emit({"decision": "continue", "reason": reason})
    return _emit({})


def main(argv: list[str]) -> int:
    mode = argv[0] if argv else ""
    try:
        payload = json.loads(sys.stdin.read())
        if not isinstance(payload, dict):
            raise ValueError("payload is not an object")
        if mode == "push-gate":
            return push_gate(payload)
        if mode == "pre-invocation":
            return pre_invocation(payload)
        if mode == "stop":
            return stop_gate(payload)
    except Exception as exc:  # never crash the agent loop; an unreadable payload is denied
        if mode == "push-gate":
            return _emit({"decision": "deny", "reason": f"BLOCK agy_adapter: agy adapter error: {exc}"})
        return _emit({})
    return _emit({"decision": "deny", "reason": f"agy_adapter: unknown mode {mode!r}"} if mode == "push-gate" else {})


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
