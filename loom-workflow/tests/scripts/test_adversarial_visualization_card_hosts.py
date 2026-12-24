"""Adversarial probes for `hooks/visualization-card --host=codex`.

Codex marks a hook failed when its JSON carries keys beside
`hookSpecificOutput`, so on Codex the output must be exactly that one key.
"""

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

PLUGIN_ROOT = Path(__file__).resolve().parents[2]
HOOK = PLUGIN_ROOT / "hooks" / "visualization-card"
ASSETS = PLUGIN_ROOT / "skills" / "loom-visualization" / "assets"
FULL = (ASSETS / "trigger-card.md").read_text(encoding="utf-8")
STRIP = ("CLAUDE_CONFIG_DIR", "CLAUDE_PROJECT_DIR", "CLAUDE_PLUGIN_ROOT", "PLUGIN_ROOT")


def _env(tmp_path):
    config = tmp_path / "home" / ".claude"
    (config / "plugins").mkdir(parents=True, exist_ok=True)
    project = tmp_path / "project"
    project.mkdir(exist_ok=True)
    env = {k: v for k, v in os.environ.items() if k not in STRIP}
    env.update(CLAUDE_CONFIG_DIR=str(config), CLAUDE_PROJECT_DIR=str(project))
    return env


def _run(args, env, stdin=b"{}", hook=HOOK, cwd=None):
    return subprocess.run([sys.executable, str(hook), *args], input=stdin,
                          capture_output=True, env=env, cwd=cwd)


def _codex_payload(proc):
    assert proc.returncode == 0, proc.stderr
    lines = proc.stdout.decode("utf-8").splitlines()
    assert len(lines) == 1, lines
    data = json.loads(lines[0])
    assert list(data) == ["hookSpecificOutput"], data.keys()
    assert set(data["hookSpecificOutput"]) == {"hookEventName", "additionalContext"}
    assert data["hookSpecificOutput"]["hookEventName"] == "UserPromptSubmit"
    return data["hookSpecificOutput"]["additionalContext"]


@pytest.mark.parametrize(
    "stdin",
    [b"", b"not json", b"[1,2]", b"\xff\xfe\x00", b'{"cwd": 7}', b"{" * 100000],
    ids=["empty", "text", "array", "binary", "bad-cwd", "deep"],
)
def test_visualization_card_codex_malformed_stdin_single_key(tmp_path, stdin):
    assert _codex_payload(_run(["--host=codex"], _env(tmp_path), stdin=stdin)) == FULL


@pytest.mark.parametrize(
    "args",
    [["--host=codex", "--extra"], ["--verbose", "--host=codex"], ["--host=codex"] * 2],
    ids=["trailing-arg", "leading-arg", "repeated"],
)
def test_visualization_card_codex_extra_args_single_key(tmp_path, args):
    assert _codex_payload(_run(args, _env(tmp_path))) == FULL


@pytest.mark.parametrize(
    "args",
    [["--host", "codex"], ["--host=Codex"], ["--host=claude"], ["--bogus"]],
    ids=["space-form", "capitalised", "other-host", "bogus"],
)
def test_visualization_card_unrecognised_host_form_claude_shape_exit0(tmp_path, args):
    """Only the exact `--host=codex` token selects Codex; any other spelling
    falls back to the Claude three-key shape without crashing (the committed
    Codex hook uses the exact token)."""
    proc = _run(args, _env(tmp_path))
    assert proc.returncode == 0
    data = json.loads(proc.stdout)
    assert set(data) == {"hookSpecificOutput", "additional_context", "additionalContext"}


def test_visualization_card_codex_assets_missing_empty_context_exit0(tmp_path):
    """A hook copied away from its assets with no plugin-root env still exits 0
    with the single Codex key (empty context, never a traceback)."""
    lonely = tmp_path / "plugin" / "hooks" / "visualization-card"
    lonely.parent.mkdir(parents=True)
    lonely.write_bytes(HOOK.read_bytes())
    proc = _run(["--host=codex"], _env(tmp_path), hook=lonely)
    assert _codex_payload(proc) == ""
    assert proc.stderr == b""
