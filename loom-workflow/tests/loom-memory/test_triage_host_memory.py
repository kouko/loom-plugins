# concern: host-memory triage can corrupt summaries, mis-deduplicate AGENTS.md refs, or emit non-portable hook paths.
"""Behavioral tests for loom-memory's read-only host-memory triage script."""
from __future__ import annotations

import json
import os
import subprocess
import sys
import time
from pathlib import Path

import pytest

PLUGIN = Path(__file__).resolve().parents[2]
SCRIPT = PLUGIN / "skills" / "loom-memory" / "scripts" / "triage_host_memory.py"
HOOKS_JSON = PLUGIN / "hooks" / "hooks.json"


def _slug(path: Path) -> str:
    return str(path.resolve()).replace("/", "-")


def _make_memory_dir(config_dir: Path, repo: Path) -> Path:
    memdir = config_dir / "projects" / _slug(repo) / "memory"
    memdir.mkdir(parents=True, exist_ok=True)
    return memdir


def _run_script(
    args: list[str],
    *,
    stdin: str = "",
    config_dir: Path | None = None,
    state_file: Path | None = None,
) -> subprocess.CompletedProcess[str]:
    env = {k: v for k, v in os.environ.items() if k not in {"CLAUDE_CONFIG_DIR", "LOOM_MEMORY_TRIAGE_STATE"}}
    if config_dir is not None:
        env["CLAUDE_CONFIG_DIR"] = str(config_dir)
    if state_file is not None:
        env["LOOM_MEMORY_TRIAGE_STATE"] = str(state_file)
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args],
        input=stdin,
        capture_output=True,
        text=True,
        env=env,
    )


def test_scan_extracts_summaries_and_deduplicates(tmp_path):
    repo = tmp_path / "repo"
    (repo / "docs" / "loom" / "memory").mkdir(parents=True)
    (repo / "docs" / "loom" / "memory" / "already-in-store.md").write_text("stored\n", encoding="utf-8")
    (repo / "AGENTS.md").write_text("See `already-in-agents.md` for details.\n", encoding="utf-8")

    config = tmp_path / "claude"
    memdir = _make_memory_dir(config, repo)
    (memdir / "fm-desc.md").write_text(
        "---\nname: fm-name\ndescription: Frontmatter summary\n---\nbody\n",
        encoding="utf-8",
    )
    (memdir / "fm-name-only.md").write_text("---\nname: Name Only Summary\n---\nbody\n", encoding="utf-8")
    (memdir / "plain.md").write_text("\nFirst plain line summary\nSecond line\n", encoding="utf-8")
    (memdir / "already-in-store.md").write_text("dup store\n", encoding="utf-8")
    (memdir / "already-in-agents.md").write_text("dup agents\n", encoding="utf-8")

    state = tmp_path / "state.json"
    proc = _run_script(["--repo", str(repo)], config_dir=config, state_file=state)
    assert proc.returncode == 0
    data = json.loads(proc.stdout)
    by_name = {n["filename"]: n for n in data["notes"]}

    assert by_name["fm-desc.md"]["summary"] == "Frontmatter summary"
    assert by_name["fm-name-only.md"]["summary"] == "Name Only Summary"
    assert by_name["plain.md"]["summary"] == "First plain line summary"
    assert by_name["fm-desc.md"]["mtime"].endswith("+00:00")
    assert by_name["fm-desc.md"]["duplicate"] is False
    assert by_name["already-in-store.md"]["duplicate"] is True
    assert by_name["already-in-agents.md"]["duplicate"] is True
    assert data["pending_count"] == 3
    assert data["duplicate_count"] == 2

    # Explicit --memory-dir override resolves cleanly too.
    proc_override = _run_script(["--repo", str(repo), "--memory-dir", str(memdir)], state_file=state)
    assert proc_override.returncode == 0
    assert json.loads(proc_override.stdout)["total_count"] == 5


def test_excludes_index_and_missing_dir(tmp_path):
    repo = tmp_path / "repo"
    repo.mkdir()
    config = tmp_path / "claude"
    state = tmp_path / "state.json"

    # Missing memory directory returns empty cleanly.
    proc_missing = _run_script(["--repo", str(repo)], config_dir=config, state_file=state)
    assert proc_missing.returncode == 0
    missing_data = json.loads(proc_missing.stdout)
    assert missing_data["memory_dir_exists"] is False
    assert missing_data["notes"] == []
    assert missing_data["pending_count"] == 0

    # MEMORY.md variants are excluded regardless of case.
    memdir = _make_memory_dir(config, repo)
    for name in ("MEMORY.md", "Memory.md", "memory.MD"):
        (memdir / name).write_text("index\n", encoding="utf-8")
    (memdir / "keep.md").write_text("actual note\n", encoding="utf-8")

    proc = _run_script(["--repo", str(repo)], config_dir=config, state_file=state)
    assert proc.returncode == 0
    names = [n["filename"] for n in json.loads(proc.stdout)["notes"]]
    assert names == ["keep.md"]


def test_hook_triggers_on_pending_notes(tmp_path):
    repo = tmp_path / "repo"
    repo.mkdir()
    config = tmp_path / "claude"
    memdir = _make_memory_dir(config, repo)
    (memdir / "new-lesson.md").write_text("Lesson body\n", encoding="utf-8")
    state = tmp_path / "state.json"

    payload = json.dumps({"hook_event_name": "SessionStart", "cwd": str(repo)})
    proc = _run_script(["--hook"], stdin=payload, config_dir=config, state_file=state)
    assert proc.returncode == 0
    out = json.loads(proc.stdout)
    spec = out["hookSpecificOutput"]
    assert spec["hookEventName"] == "SessionStart"
    ctx = spec["additionalContext"]
    assert "triage_host_memory.py" in ctx
    assert "建議進 repo" in ctx
    assert "留在個人本機" in ctx
    assert "疑似過時" in ctx
    assert "without explicit user confirmation" in ctx


def test_hook_silent_under_threshold_or_cooldown(tmp_path):
    repo = tmp_path / "repo"
    repo.mkdir()
    config = tmp_path / "claude"
    state = tmp_path / "state.json"
    payload = json.dumps({"hook_event_name": "SessionStart", "cwd": str(repo)})

    # No notes -> silent.
    proc_empty = _run_script(["--hook"], stdin=payload, config_dir=config, state_file=state)
    assert (proc_empty.returncode, proc_empty.stdout) == (0, "")

    # Below --min-new -> silent.
    memdir = _make_memory_dir(config, repo)
    (memdir / "one.md").write_text("one\n", encoding="utf-8")
    proc_below = _run_script(["--hook", "--min-new", "2"], stdin=payload, config_dir=config, state_file=state)
    assert (proc_below.returncode, proc_below.stdout) == (0, "")

    # First trigger succeeds, second within cooldown is silent.
    proc_first = _run_script(
        ["--hook", "--min-new", "1", "--cooldown-hours", "24"],
        stdin=payload,
        config_dir=config,
        state_file=state,
    )
    assert proc_first.returncode == 0 and proc_first.stdout.strip() != ""
    proc_cool = _run_script(
        ["--hook", "--min-new", "1", "--cooldown-hours", "24"],
        stdin=payload,
        config_dir=config,
        state_file=state,
    )
    assert (proc_cool.returncode, proc_cool.stdout) == (0, "")

    # Expired cooldown triggers again.
    saved = json.loads(state.read_text(encoding="utf-8"))
    for entry in saved["repos"].values():
        entry["last_reminded_at"] = time.time() - 25 * 3600
    state.write_text(json.dumps(saved), encoding="utf-8")
    proc_after = _run_script(
        ["--hook", "--min-new", "1", "--cooldown-hours", "24"],
        stdin=payload,
        config_dir=config,
        state_file=state,
    )
    assert proc_after.returncode == 0 and proc_after.stdout.strip() != ""


def test_never_mutates_repo_or_host_notes(tmp_path):
    repo = tmp_path / "repo"
    mem_store = repo / "docs" / "loom" / "memory"
    mem_store.mkdir(parents=True)
    store_file = mem_store / "existing.md"
    store_file.write_text("orig store\n", encoding="utf-8")
    agents = repo / "AGENTS.md"
    agents.write_text("orig agents\n", encoding="utf-8")

    config = tmp_path / "claude"
    memdir = _make_memory_dir(config, repo)
    host_note = memdir / "note.md"
    host_note.write_text("orig host\n", encoding="utf-8")
    state = tmp_path / "state.json"

    # Scan and hook must leave repo and host files completely unchanged.
    _run_script(["--repo", str(repo)], config_dir=config, state_file=state)
    payload = json.dumps({"hook_event_name": "SessionStart", "cwd": str(repo)})
    proc = _run_script(["--hook"], stdin=payload, config_dir=config, state_file=state)

    assert sorted(p.name for p in mem_store.iterdir()) == ["existing.md"]
    assert store_file.read_text(encoding="utf-8") == "orig store\n"
    assert agents.read_text(encoding="utf-8") == "orig agents\n"
    assert host_note.read_text(encoding="utf-8") == "orig host\n"
    ctx = json.loads(proc.stdout)["hookSpecificOutput"]["additionalContext"]
    assert "never" in ctx.lower() and "without explicit user confirmation" in ctx.lower()


@pytest.mark.parametrize("stdin", ["", "not json", "[]", "{}", json.dumps({"cwd": 123})])
def test_hook_fail_open_on_malformed_input(tmp_path, stdin):
    state = tmp_path / "state.json"
    proc = _run_script(["--hook"], stdin=stdin, config_dir=tmp_path / "claude", state_file=state)
    assert (proc.returncode, proc.stdout) == (0, "")


def test_session_start_hook_wired():
    hooks = json.loads(HOOKS_JSON.read_text(encoding="utf-8"))["hooks"]
    entries = hooks.get("SessionStart", [])
    commands = [h.get("command", "") for entry in entries for h in entry.get("hooks", [])]
    assert '"${CLAUDE_PLUGIN_ROOT}/skills/loom-memory/scripts/triage_host_memory.py" --hook' in commands
    assert os.access(SCRIPT, os.X_OK)


def test_unsupported_hosts_reported(tmp_path):
    repo = tmp_path / "repo"
    repo.mkdir()
    state = tmp_path / "state.json"
    proc = _run_script(["--repo", str(repo)], config_dir=tmp_path / "claude", state_file=state)
    assert proc.returncode == 0
    hosts = {item["host"]: item["reason"] for item in json.loads(proc.stdout)["unsupported_hosts"]}
    assert "codex" in hosts and "sqlite" in hosts["codex"].lower()
    assert "agy" in hosts
    assert "opencode" in hosts


def test_summary_blockscalar_readable(tmp_path):
    """YAML block-scalar descriptions must yield summary text, not '|'."""
    repo = tmp_path / "repo"
    repo.mkdir()
    config = tmp_path / "claude"
    memdir = _make_memory_dir(config, repo)
    (memdir / "block.md").write_text(
        "---\ndescription: |\n  Actual multiline summary\n---\nBody\n",
        encoding="utf-8",
    )
    proc = _run_script(["--repo", str(repo)], config_dir=config, state_file=tmp_path / "state.json")
    assert proc.returncode == 0
    note = json.loads(proc.stdout)["notes"][0]
    assert note["summary"] == "Actual multiline summary"


def test_dedup_nonascii_matches(tmp_path):
    """Non-ASCII filenames referenced in AGENTS.md must deduplicate."""
    repo = tmp_path / "repo"
    repo.mkdir()
    (repo / "AGENTS.md").write_text("See `筆記.md` for details.\n", encoding="utf-8")
    config = tmp_path / "claude"
    memdir = _make_memory_dir(config, repo)
    (memdir / "筆記.md").write_text("CJK note\n", encoding="utf-8")
    proc = _run_script(["--repo", str(repo)], config_dir=config, state_file=tmp_path / "state.json")
    assert proc.returncode == 0
    note = json.loads(proc.stdout)["notes"][0]
    assert note["duplicate"] is True


def test_hook_commandpath_portable(tmp_path):
    """Hook additionalContext must not emit a bare loom-workflow/ repo-root path."""
    repo = tmp_path / "adopting-repo"
    repo.mkdir()
    config = tmp_path / "claude"
    memdir = _make_memory_dir(config, repo)
    (memdir / "pending.md").write_text("Pending note\n", encoding="utf-8")
    payload = json.dumps({"hook_event_name": "SessionStart", "cwd": str(repo)})
    proc = _run_script(["--hook"], stdin=payload, config_dir=config, state_file=tmp_path / "state.json")
    assert proc.returncode == 0
    ctx = json.loads(proc.stdout)["hookSpecificOutput"]["additionalContext"]
    assert "`loom-workflow/skills/loom-memory/scripts/triage_host_memory.py`" not in ctx


def test_entry_file_status_states(tmp_path):
    """entry_file_status classifies AGENTS.md / CLAUDE.md root pairs accurately."""
    config = tmp_path / "claude"
    state = tmp_path / "state.json"

    # AGENTS.md only -> ok
    repo_agents_only = tmp_path / "agents-only"
    repo_agents_only.mkdir()
    (repo_agents_only / "AGENTS.md").write_text("# Agents\n", encoding="utf-8")
    proc = _run_script(["--repo", str(repo_agents_only)], config_dir=config, state_file=state)
    assert proc.returncode == 0
    assert json.loads(proc.stdout)["entry_file_status"] == "ok"

    # AGENTS.md + CLAUDE.md with standalone @AGENTS.md (whitespace + CRLF) -> ok
    repo_imported = tmp_path / "imported"
    repo_imported.mkdir()
    (repo_imported / "AGENTS.md").write_text("# Agents\n", encoding="utf-8")
    (repo_imported / "CLAUDE.md").write_bytes(b"# Claude\r\n  @AGENTS.md  \r\n")
    proc = _run_script(["--repo", str(repo_imported)], config_dir=config, state_file=state)
    assert proc.returncode == 0
    assert json.loads(proc.stdout)["entry_file_status"] == "ok"

    # AGENTS.md + CLAUDE.md without @AGENTS.md -> claude_md_missing_import
    repo_missing_import = tmp_path / "missing-import"
    repo_missing_import.mkdir()
    (repo_missing_import / "AGENTS.md").write_text("# Agents\n", encoding="utf-8")
    (repo_missing_import / "CLAUDE.md").write_text("# Claude only\n", encoding="utf-8")
    proc = _run_script(["--repo", str(repo_missing_import)], config_dir=config, state_file=state)
    assert proc.returncode == 0
    assert json.loads(proc.stdout)["entry_file_status"] == "claude_md_missing_import"

    # Missing AGENTS.md (with and without CLAUDE.md) -> missing_agents_md
    for name, with_claude in (("no-agents-no-claude", False), ("no-agents-with-claude", True)):
        repo = tmp_path / name
        repo.mkdir()
        if with_claude:
            (repo / "CLAUDE.md").write_text("@AGENTS.md\n", encoding="utf-8")
        proc = _run_script(["--repo", str(repo)], config_dir=config, state_file=state)
        assert proc.returncode == 0
        assert json.loads(proc.stdout)["entry_file_status"] == "missing_agents_md"


def test_entry_file_ignores_fenced_or_commented_import(tmp_path):
    """@AGENTS.md in code fences, HTML comments, or inline text is not active."""
    repo = tmp_path / "repo"
    repo.mkdir()
    (repo / "AGENTS.md").write_text("# Agents\n", encoding="utf-8")
    (repo / "CLAUDE.md").write_text(
        "# Claude\n"
        "See @AGENTS.md for details.\n"
        "```\n@AGENTS.md\n```\n"
        "~~~\n@AGENTS.md\n~~~\n"
        "<!--\n@AGENTS.md\n-->\n",
        encoding="utf-8",
    )
    proc = _run_script(["--repo", str(repo)], config_dir=tmp_path / "claude", state_file=tmp_path / "state.json")
    assert proc.returncode == 0
    assert json.loads(proc.stdout)["entry_file_status"] == "claude_md_missing_import"


def test_hook_warns_when_claude_md_missing_import(tmp_path):
    """--hook warns about missing @AGENTS.md import even with zero pending notes, respecting cooldown."""
    config = tmp_path / "claude"
    state = tmp_path / "state.json"

    # Case 1: pending_count == 0
    repo_zero = tmp_path / "repo-zero"
    repo_zero.mkdir()
    (repo_zero / "AGENTS.md").write_text("# Agents\n", encoding="utf-8")
    (repo_zero / "CLAUDE.md").write_text("# Claude\n", encoding="utf-8")
    payload_zero = json.dumps({"hook_event_name": "SessionStart", "cwd": str(repo_zero)})
    proc = _run_script(["--hook"], stdin=payload_zero, config_dir=config, state_file=state)
    assert proc.returncode == 0
    ctx = json.loads(proc.stdout)["hookSpecificOutput"]["additionalContext"]
    assert "CLAUDE.md" in ctx
    assert "@AGENTS.md" in ctx
    assert "without explicit user confirmation" in ctx
    assert "un-triaged" not in ctx

    # Cooldown suppresses repeat warning
    proc_cool = _run_script(["--hook"], stdin=payload_zero, config_dir=config, state_file=state)
    assert (proc_cool.returncode, proc_cool.stdout) == (0, "")

    # Case 2: pending_count > 0 includes both notices
    repo_both = tmp_path / "repo-both"
    repo_both.mkdir()
    (repo_both / "AGENTS.md").write_text("# Agents\n", encoding="utf-8")
    (repo_both / "CLAUDE.md").write_text("# Claude\n", encoding="utf-8")
    memdir = _make_memory_dir(config, repo_both)
    (memdir / "lesson.md").write_text("Lesson\n", encoding="utf-8")
    payload_both = json.dumps({"hook_event_name": "SessionStart", "cwd": str(repo_both)})
    proc_both = _run_script(["--hook"], stdin=payload_both, config_dir=config, state_file=state)
    assert proc_both.returncode == 0
    ctx_both = json.loads(proc_both.stdout)["hookSpecificOutput"]["additionalContext"]
    assert "un-triaged" in ctx_both
    assert "CLAUDE.md" in ctx_both
    assert "@AGENTS.md" in ctx_both


def test_hook_no_warning_when_entry_ok(tmp_path):
    """--hook emits no CLAUDE.md warning when entry_file_status is ok."""
    repo = tmp_path / "repo"
    repo.mkdir()
    (repo / "AGENTS.md").write_text("# Agents\n", encoding="utf-8")
    (repo / "CLAUDE.md").write_text("@AGENTS.md\n", encoding="utf-8")
    config = tmp_path / "claude"
    memdir = _make_memory_dir(config, repo)
    (memdir / "lesson.md").write_text("Lesson\n", encoding="utf-8")
    payload = json.dumps({"hook_event_name": "SessionStart", "cwd": str(repo)})
    proc = _run_script(["--hook"], stdin=payload, config_dir=config, state_file=tmp_path / "state.json")
    assert proc.returncode == 0
    ctx = json.loads(proc.stdout)["hookSpecificOutput"]["additionalContext"]
    assert "CLAUDE.md" not in ctx


def test_entry_check_never_modifies_claude_or_agents_md(tmp_path):
    """CLI and --hook never modify CLAUDE.md or create AGENTS.md."""
    config = tmp_path / "claude"
    state = tmp_path / "state.json"

    repo_missing_import = tmp_path / "missing-import"
    repo_missing_import.mkdir()
    agents = repo_missing_import / "AGENTS.md"
    claude = repo_missing_import / "CLAUDE.md"
    agents.write_text("# Agents orig\n", encoding="utf-8")
    claude.write_text("# Claude orig\n", encoding="utf-8")
    _run_script(["--repo", str(repo_missing_import)], config_dir=config, state_file=state)
    payload = json.dumps({"hook_event_name": "SessionStart", "cwd": str(repo_missing_import)})
    _run_script(["--hook"], stdin=payload, config_dir=config, state_file=state)
    assert agents.read_text(encoding="utf-8") == "# Agents orig\n"
    assert claude.read_text(encoding="utf-8") == "# Claude orig\n"

    repo_no_agents = tmp_path / "no-agents"
    repo_no_agents.mkdir()
    _run_script(["--repo", str(repo_no_agents)], config_dir=config, state_file=state)
    payload_no = json.dumps({"hook_event_name": "SessionStart", "cwd": str(repo_no_agents)})
    _run_script(["--hook"], stdin=payload_no, config_dir=config, state_file=state)
    assert not (repo_no_agents / "AGENTS.md").exists()
    assert not (repo_no_agents / "CLAUDE.md").exists()


def test_entryfile_bom_recognized(tmp_path):
    """A UTF-8 BOM before @AGENTS.md must still be recognized as an active import."""
    repo = tmp_path / "repo"
    repo.mkdir()
    (repo / "AGENTS.md").write_text("# Agents\n", encoding="utf-8")
    (repo / "CLAUDE.md").write_bytes(b"\xef\xbb\xbf@AGENTS.md\n")
    proc = _run_script(["--repo", str(repo)], config_dir=tmp_path / "claude", state_file=tmp_path / "state.json")
    assert proc.returncode == 0
    assert json.loads(proc.stdout)["entry_file_status"] == "ok"


def test_entryfile_fencedcomment_preservesimport(tmp_path):
    """Comment markers inside fenced code blocks must not swallow an active @AGENTS.md line."""
    repo = tmp_path / "repo"
    repo.mkdir()
    (repo / "AGENTS.md").write_text("# Agents\n", encoding="utf-8")
    (repo / "CLAUDE.md").write_text(
        "```html\n<!-- example\n```\n\n@AGENTS.md\n\n```html\n-->\n```\n",
        encoding="utf-8",
    )
    proc = _run_script(["--repo", str(repo)], config_dir=tmp_path / "claude", state_file=tmp_path / "state.json")
    assert proc.returncode == 0
    assert json.loads(proc.stdout)["entry_file_status"] == "ok"


def test_entryfile_unclosedcomment_rejected(tmp_path):
    """@AGENTS.md after an unclosed HTML comment must not be classified as active."""
    repo = tmp_path / "repo"
    repo.mkdir()
    (repo / "AGENTS.md").write_text("# Agents\n", encoding="utf-8")
    (repo / "CLAUDE.md").write_text("# Claude\n<!-- unclosed comment\n@AGENTS.md\n", encoding="utf-8")
    proc = _run_script(["--repo", str(repo)], config_dir=tmp_path / "claude", state_file=tmp_path / "state.json")
    assert proc.returncode == 0
    assert json.loads(proc.stdout)["entry_file_status"] == "claude_md_missing_import"
