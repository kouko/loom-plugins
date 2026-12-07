"""Codex publication hook lifecycle regression tests.

The retained hook command must remain useful after its versioned plugin root
has disappeared: commands stay available and each one says the hook failed.
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

from loom_runtime_link import link_runtime_python


ROOT = Path(__file__).resolve().parents[2]
CODEX_HOOKS = ROOT / "loom-code/hooks/hooks-codex.json"


def _command() -> str:
    hooks = json.loads(CODEX_HOOKS.read_text(encoding="utf-8"))["hooks"]
    return hooks["PreToolUse"][0]["hooks"][0]["command"]


def _payload(command: str) -> str:
    return json.dumps(
        {
            "cwd": str(ROOT),
            "hook_event_name": "PreToolUse",
            "tool_name": "Bash",
            "tool_input": {"command": command},
        }
    )


def _run(command: str, plugin_root: Path) -> subprocess.CompletedProcess[str]:
    env = dict(os.environ, PLUGIN_ROOT=str(plugin_root))
    return subprocess.run(
        _command(),
        shell=True,
        input=_payload(command),
        text=True,
        capture_output=True,
        env=env,
    )


@pytest.mark.parametrize(
    "command",
    [
        "git status --short --branch",
        "git log -3 --oneline",
        "git diff --check",
        "git show --stat HEAD",
        "git branch --list 'codex/*'",
        "ls -la loom-code",
        "cat -n loom-code/hooks/hooks.json",
        "rg -n PLUGIN_ROOT loom-code",
        "find loom-code -maxdepth 2 -type f -print",
    ],
)
def test_codex_hook_missing_root_allows_closed_read_only_set(
    tmp_path: Path, command: str
) -> None:
    missing = tmp_path / "removed-version"
    result = _run(command, missing)
    assert result.returncode == 0, result.stderr


def test_codex_hook_missing_root_names_missing_checker_and_restart(tmp_path: Path) -> None:
    missing = tmp_path / "removed-version"
    result = _run("pytest -q", missing)
    assert result.returncode == 0, result.stderr
    assert str(missing / "scripts/loom_checker.py") in result.stderr
    assert "restart Codex" in result.stderr


def test_codex_hook_present_root_delegates_every_bash_payload(tmp_path: Path) -> None:
    root = tmp_path / "installed"
    script = root / "scripts/loom_checker.py"
    script.parent.mkdir(parents=True)
    script.write_text(
        "import sys\n"
        "data = sys.stdin.read()\n"
        "print('delegated:' + data)\n"
        "raise SystemExit(17)\n",
        encoding="utf-8",
    )
    launcher = root / "scripts/loom-python"
    launcher.write_bytes((ROOT / "loom-code/scripts/loom-python").read_bytes())
    launcher.chmod(0o755)
    runtime = tmp_path / "cache/loom-code/python-3.11-pyyaml-6.0.2-v1/bin"
    runtime.mkdir(parents=True)
    link_runtime_python(runtime / "python")
    env = dict(os.environ, PLUGIN_ROOT=str(root), XDG_CACHE_HOME=str(tmp_path / "cache"))
    result = subprocess.run(_command(), shell=True, input=_payload("git status"),
                            text=True, capture_output=True, env=env)
    assert result.returncode == 17
    assert "delegated:" in result.stdout


def test_codex_hook_missing_root_ignores_sibling_checker(
    tmp_path: Path,
) -> None:
    missing = tmp_path / "cache" / "2.0.7"
    sibling = tmp_path / "cache" / "2.0.8" / "scripts"
    sibling.mkdir(parents=True)
    marker = tmp_path / "executed"
    (sibling / "loom_checker.py").write_text(
        f"from pathlib import Path\nPath({str(marker)!r}).write_text('sibling')\n",
        encoding="utf-8",
    )
    env = dict(os.environ, PLUGIN_ROOT=str(missing))
    result = subprocess.run(
        _command(), shell=True, input=_payload("./git status"), text=True,
        capture_output=True, env=env,
    )
    assert result.returncode == 0, result.stderr
    assert not marker.exists()
