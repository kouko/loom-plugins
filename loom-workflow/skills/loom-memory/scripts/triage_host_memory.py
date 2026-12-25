#!/usr/bin/env python3
"""Read-only inventory and SessionStart trigger for Claude Code host memory."""
from __future__ import annotations

import argparse
import json
import os
import re
import shlex
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

UNSUPPORTED_HOSTS = [
    {"host": "codex", "reason": "internal SQLite v1/v2 skipped"},
    {"host": "agy", "reason": "no per-repo memory store"},
    {"host": "opencode", "reason": "no per-repo memory store"},
]
_MD_REF_RE = re.compile(r"([^\s`'\"()<>|;:,]+\.md)\b", re.UNICODE)
_FENCE_RE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
_GENERIC_DOC_NAMES = frozenset(
    {"readme.md", "skill.md", "spec.md", "agents.md", "claude.md", "changelog.md", "index.md"}
)
_BLOCK_SCALARS = frozenset({"|", ">", "|-", ">-", "|+", ">+"})
_MAX_SUMMARY_LEN = 160


def _default_state_path() -> Path:
    override = os.environ.get("LOOM_MEMORY_TRIAGE_STATE")
    if override:
        return Path(override).expanduser()
    return Path.home() / ".cache" / "loom-memory" / "triage-state.json"


def _resolve_memory_dir(repo: Path, explicit: str | None) -> Path:
    if explicit:
        return Path(explicit).expanduser()
    cfg = Path(os.environ.get("CLAUDE_CONFIG_DIR") or (Path.home() / ".claude")).expanduser()
    resolved = str(repo.resolve())
    primary = cfg / "projects" / resolved.replace("/", "-") / "memory"
    if primary.exists():
        return primary
    sanitized = cfg / "projects" / re.sub(r"[^A-Za-z0-9-]", "-", resolved) / "memory"
    if sanitized.exists():
        return sanitized
    return primary


def _extract_summary(text: str) -> str:
    lines = text.lstrip("\ufeff").splitlines()
    if lines and lines[0].strip() == "---":
        fm: dict[str, str] = {}
        body_start = 1
        closed = False
        idx = 1
        while idx < len(lines):
            line = lines[idx]
            if line.strip() == "---":
                body_start = idx + 1
                closed = True
                break
            if line and not line[0].isspace() and ":" in line:
                key, value = line.split(":", 1)
                k = key.strip().lower()
                v = value.strip()
                if v in _BLOCK_SCALARS:
                    cont: list[str] = []
                    idx += 1
                    while idx < len(lines):
                        nxt = lines[idx]
                        if nxt.strip() == "---" or (nxt and not nxt[0].isspace()):
                            break
                        if nxt.strip():
                            cont.append(nxt.strip())
                        idx += 1
                    fm[k] = " ".join(cont)
                    continue
                fm[k] = v.strip('"').strip("'")
            idx += 1
        if closed:
            for field in ("description", "name"):
                if fm.get(field):
                    return fm[field][:_MAX_SUMMARY_LEN]
            lines = lines[body_start:]
        else:
            lines = lines[1:]
    for line in lines:
        stripped = line.strip()
        if stripped and stripped != "---":
            return stripped[:_MAX_SUMMARY_LEN]
    return ""


def _check_entry_file(repo: Path) -> str:
    if not (repo / "AGENTS.md").is_file():
        return "missing_agents_md"
    claude_file = repo / "CLAUDE.md"
    if not claude_file.is_file():
        return "ok"
    try:
        text = claude_file.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return "claude_md_missing_import"
    text = text.lstrip("\ufeff")
    fence_char: str | None = None
    fence_len = 0
    in_comment = False
    for line in text.splitlines():
        if fence_char is not None:
            fence = _FENCE_RE.match(line)
            if fence:
                marker, info = fence.group(1), fence.group(2)
                if marker[0] == fence_char and len(marker) >= fence_len and not info.strip():
                    fence_char, fence_len = None, 0
            continue
        if not in_comment:
            fence = _FENCE_RE.match(line)
            if fence:
                marker, info = fence.group(1), fence.group(2)
                if marker[0] != "`" or "`" not in info:
                    fence_char, fence_len = marker[0], len(marker)
                    continue
        parts: list[str] = []
        pos = 0
        while pos < len(line):
            if in_comment:
                end = line.find("-->", pos)
                if end == -1:
                    break
                parts.append(" ")
                in_comment = False
                pos = end + 3
            else:
                start = line.find("<!--", pos)
                if start == -1:
                    parts.append(line[pos:])
                    break
                parts.append(line[pos:start])
                in_comment = True
                pos = start + 4
        visible = "".join(parts)
        if re.fullmatch(r" {0,3}@AGENTS\.md\s*", visible):
            return "ok"
    return "claude_md_missing_import"


def _repo_known_files(repo: Path) -> tuple[set[str], set[str]]:
    store_files: set[str] = set()
    store_dir = repo / "docs" / "loom" / "memory"
    if store_dir.is_dir():
        store_files = {p.name.lower() for p in store_dir.iterdir() if p.is_file() and p.suffix.lower() == ".md"}

    agents_refs: set[str] = set()
    agents_file = repo / "AGENTS.md"
    if agents_file.is_file():
        try:
            content = agents_file.read_text(encoding="utf-8", errors="replace")
            for raw_ref in _MD_REF_RE.findall(content):
                ref = raw_ref.replace("\\", "/").lower()
                while ref.startswith("./"):
                    ref = ref[2:]
                if ref.startswith("docs/loom/memory/"):
                    agents_refs.add(ref.rsplit("/", 1)[-1])
                else:
                    basename = ref.rsplit("/", 1)[-1]
                    if basename not in _GENERIC_DOC_NAMES:
                        agents_refs.add(basename)
        except OSError:
            pass
    return store_files, agents_refs


def _load_state(state_path: Path) -> dict[str, Any]:
    if not state_path.is_file():
        return {"repos": {}}
    try:
        data = json.loads(state_path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {"repos": {}}
    if not isinstance(data, dict) or not isinstance(data.get("repos"), dict):
        return {"repos": {}}
    return data


def _save_state(state_path: Path, state: dict[str, Any]) -> None:
    state_path.parent.mkdir(parents=True, exist_ok=True)
    tmp = state_path.with_suffix(state_path.suffix + ".tmp")
    try:
        tmp.write_text(json.dumps(state, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        tmp.replace(state_path)
    except Exception:
        tmp.unlink(missing_ok=True)
        raise


def scan_memory(repo: Path, memory_dir: Path, state_path: Path) -> dict[str, Any]:
    store_files, agents_refs = _repo_known_files(repo)
    state = _load_state(state_path)
    repo_key = str(repo.resolve())
    triaged: dict[str, float] = {}
    repo_entry = state["repos"].get(repo_key)
    if isinstance(repo_entry, dict) and isinstance(repo_entry.get("triaged"), dict):
        for k, v in repo_entry["triaged"].items():
            if isinstance(k, str) and isinstance(v, (int, float)):
                triaged[k] = float(v)

    notes: list[dict[str, Any]] = []
    exists = memory_dir.is_dir()
    if exists:
        for entry in sorted(memory_dir.iterdir(), key=lambda p: p.name.lower()):
            if not entry.is_file() or entry.suffix.lower() != ".md":
                continue
            if entry.name.lower() == "memory.md":
                continue
            try:
                stat = entry.stat()
                text = entry.read_text(encoding="utf-8", errors="replace")
            except OSError:
                continue
            lower_name = entry.name.lower()
            sources: list[str] = []
            if lower_name in store_files:
                sources.append("docs/loom/memory")
            if lower_name in agents_refs:
                sources.append("AGENTS.md")
            duplicate = bool(sources)
            mtime_epoch = float(stat.st_mtime)
            prev_mtime = triaged.get(entry.name)
            pending = (not duplicate) and (prev_mtime is None or mtime_epoch > prev_mtime + 1e-6)
            notes.append(
                {
                    "filename": entry.name,
                    "summary": _extract_summary(text),
                    "mtime": datetime.fromtimestamp(mtime_epoch, tz=timezone.utc).isoformat(),
                    "mtime_epoch": mtime_epoch,
                    "duplicate": duplicate,
                    "duplicate_source": ",".join(sources) if sources else None,
                    "pending": pending,
                }
            )

    pending_count = sum(1 for n in notes if n["pending"])
    duplicate_count = sum(1 for n in notes if n["duplicate"])
    return {
        "repo": repo_key,
        "memory_dir": str(memory_dir),
        "memory_dir_exists": exists,
        "notes": notes,
        "total_count": len(notes),
        "pending_count": pending_count,
        "duplicate_count": duplicate_count,
        "entry_file_status": _check_entry_file(repo),
        "unsupported_hosts": UNSUPPORTED_HOSTS,
    }


def _mark_triaged(report: dict[str, Any], state_path: Path) -> None:
    state = _load_state(state_path)
    repo_key = report["repo"]
    entry = state["repos"].setdefault(repo_key, {})
    triaged = entry.setdefault("triaged", {})
    for note in report["notes"]:
        triaged[note["filename"]] = note["mtime_epoch"]
    _save_state(state_path, state)


def _handle_hook(args: argparse.Namespace) -> int:
    try:
        raw = sys.stdin.read()
        if not raw.strip():
            return 0
        payload = json.loads(raw)
        if not isinstance(payload, dict):
            return 0
        if args.repo:
            repo = Path(args.repo).expanduser()
        else:
            cwd = payload.get("cwd")
            if not isinstance(cwd, str) or not cwd.strip():
                return 0
            repo = Path(cwd).expanduser()

        state_path = Path(args.state).expanduser() if args.state else _default_state_path()
        memory_dir = _resolve_memory_dir(repo, args.memory_dir)
        report = scan_memory(repo, memory_dir, state_path)
        threshold = max(int(args.min_new), 1)
        has_pending = report["pending_count"] >= threshold
        missing_import = report["entry_file_status"] == "claude_md_missing_import"
        if not has_pending and not missing_import:
            return 0

        state = _load_state(state_path)
        repo_key = report["repo"]
        entry = state["repos"].get(repo_key, {})
        now = time.time()
        last_reminded = entry.get("last_reminded_at") if isinstance(entry, dict) else None
        if isinstance(last_reminded, (int, float)) and (now - float(last_reminded)) < args.cooldown_hours * 3600:
            return 0

        state["repos"].setdefault(repo_key, {})["last_reminded_at"] = now
        _save_state(state_path, state)

        parts: list[str] = []
        if has_pending:
            script_cmd = shlex.quote(str(Path(__file__).resolve()))
            parts.append(
                f"Detected {report['pending_count']} un-triaged Claude Code host memory note(s) for this repo. "
                f"Run `{script_cmd}` (read-only) and present a 3-column triage proposal "
                "(`repo-worthy` / `建議進 repo`, `keep local` / `留在個人本機`, `likely stale` / `疑似過時`). "
                "Never write to `docs/loom/memory/`, `AGENTS.md`, or delete host memory files without explicit user confirmation. "
                "Unsupported hosts: codex (internal SQLite v1/v2 skipped), agy/opencode (no per-repo memory store)."
            )
        if missing_import:
            parts.append(
                "Warning: `CLAUDE.md` exists at repo root but does not import `@AGENTS.md`, "
                "so Claude Code may not read `AGENTS.md` memory links. "
                "Never modify `CLAUDE.md` without explicit user confirmation; ask the user before adding `@AGENTS.md`."
            )
        context = " ".join(parts)
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": context}}))
    except Exception:
        return 0
    return 0


def _parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Read-only triage scanner for Claude Code host memory.")
    parser.add_argument("--repo", help="Repository path (defaults to cwd or hook payload cwd).")
    parser.add_argument("--memory-dir", help="Explicit Claude Code memory directory override.")
    parser.add_argument("--state", help="External triage state JSON path.")
    parser.add_argument("--min-new", type=int, default=1, help="Minimum pending notes to trigger --hook.")
    parser.add_argument("--cooldown-hours", type=float, default=24.0, help="Hours between --hook reminders.")
    parser.add_argument("--hook", action="store_true", help="Run as Claude Code SessionStart hook.")
    parser.add_argument("--mark-triaged", action="store_true", help="Record current notes as triaged in state file.")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = _parse_args(argv)
    if args.hook:
        return _handle_hook(args)
    repo = Path(args.repo).expanduser() if args.repo else Path.cwd()
    state_path = Path(args.state).expanduser() if args.state else _default_state_path()
    memory_dir = _resolve_memory_dir(repo, args.memory_dir)
    report = scan_memory(repo, memory_dir, state_path)
    if args.mark_triaged:
        _mark_triaged(report, state_path)
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
