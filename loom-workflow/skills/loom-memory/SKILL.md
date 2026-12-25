---
name: loom-memory
description: |
  Record repo-wide lessons when saving to your own memory or asked to remember; recall, reconcile, or forget them when a task needs it.
---

# loom-memory

The only public surface for durable repository lessons: an OKF v0.2-compatible
Markdown concept directory with generated `index.md`. Use repository-root
`docs/loom/memory/` unless this repository already keeps its store elsewhere.
Record initializes it there when absent. Exactly four operations exist.
All work wherever skills and repository files are available, independently
of other plugins, without host-private paths/APIs.

`git-memory` instead owns commit/PR-bound Decision, Learning and Gotcha
carriers, captured per change and retrieved through Git/PR history. Neither
skill depends on the other or transfers content automatically: a `Gotcha:`
trailer becomes a concept only through deliberate Record.

## When this skill activates

Three passive triggers, in any language:
1. Explicit user request to remember, recall, reconcile or retire knowledge.
2. About to save a lesson to host-managed memory on any host: classify through
   Record first; save repo-wide lessons here as well, others only in host memory.
3. Agent identifies concrete need for prior repository experience, never a
   hunch or completeness ritual.

Except trigger 2, reaching a workflow point alone never triggers this skill;
it installs no fixed-station calling convention or gate on another process.

## Select the operation

Read the selected procedure in full before acting; read destination procedures
on handoff, without loading unrelated operations.

| Operation and trigger | Full procedure |
|---|---|
| Recall: request or prior experience needed | `references/recall.md` |
| Record: request, host-memory save or discovery worth keeping beyond this change | `references/record.md` |
| Reconcile: equivalent, contradictory or narrowing lesson | `references/reconcile.md` |
| Retire: no longer true, no replacement value | `references/retire.md` |

## Shared safeguards

Use `AGENTS.md` as the concise index with targeted search (`grep` or
single-file read) inside `docs/loom/memory/`; do not load the full `index.md`
into context, open all bodies, or guess filenames. Absent store/empty Recall
match is normal no-memory; concepts without index are corruption: stop
explicitly, direct to validation or explicit legacy migration, never bypass
store validation. Record classifies before store access; Retire requires
explicit user approval before deletion. Other operations may run on agent
judgement of need.

Stop the requested operation on malformed frontmatter, missing required fields,
duplicate concept identity, index drift or broken targets; name every offender,
never just the first. Never install plugins or block unrelated work.
After writes regenerate then validate the index; clean validation is required.

Legacy detection: `README.md` has `## Index`, generated `index.md` absent;
concepts may use `origin` instead of `sources`. Report explicit migration
required without modifying files. No operation reads/writes legacy format;
migration is separate, on request, never implicit at installation, session
start, Recall or another station.

## Host-memory triage

Triggered automatically by the `SessionStart` hook when un-triaged Claude Code
host memory notes exist, or manually by running
`${CLAUDE_PLUGIN_ROOT}/skills/loom-memory/scripts/triage_host_memory.py`
(read-only). The script scans the repository's Claude Code memory directory
(`~/.claude/projects/<slug>/memory/*.md`), extracts summaries, and deduplicates
against `docs/loom/memory/` and `AGENTS.md`.

Present the pending items as a 3-column proposal: `repo-worthy` /
`keep local` / `likely stale`. Never write to `docs/loom/memory/` or
`AGENTS.md`, or delete host memory files, before explicit user confirmation.
After confirmation, desensitize local paths and personal info before writing
the approved lesson to `docs/loom/memory/` and adding a one-line link in
`AGENTS.md`. When `entry_file_status` is `claude_md_missing_import`, warn the
user that Claude Code may not read `AGENTS.md`, and add `@AGENTS.md` only after
explicit user confirmation. Once the user finishes reviewing the batch (including items kept
local or skipped as stale), run
`${CLAUDE_PLUGIN_ROOT}/skills/loom-memory/scripts/triage_host_memory.py --mark-triaged`
so those unchanged notes do not re-trigger after the 24h cooldown. When
`references/record.md` mentions checking the index, use `AGENTS.md` and
targeted search inside `docs/loom/memory/` instead of reading the full
`index.md`. Unsupported hosts: `codex` (internal SQLite v1/v2 skipped), `agy`
and `opencode` (no per-repo memory store).

## Resources and paths

All paths here are skill-relative; reference-file paths are reference-relative.
`scripts/loom_memory.py` implements `init <store>`, `validate <store>` and
`regenerate-index <store>`. `scripts/triage_host_memory.py` implements the
read-only host-memory inventory and `--hook` trigger. Run these commands
through those bundled scripts. `${CLAUDE_PLUGIN_ROOT}` is the plugin root on
Claude Code; on any other host it is two levels above this SKILL.md. Thus the
scripts are `${CLAUDE_PLUGIN_ROOT}/skills/loom-memory/scripts/loom_memory.py`
and `${CLAUDE_PLUGIN_ROOT}/skills/loom-memory/scripts/triage_host_memory.py`,
not adopting-repository paths.

- `references/okf-profile.md`: pinned OKF compatibility, minimum schema,
  body contract and omitted `log.md`; read when authoring concepts.
- `references/operations.md`: compatibility route index.
- `templates/memory-store-README.md`, `templates/memory-store-index.md`:
  bundled init templates for store `README.md`, `index.md`.

MIT — see repository root `LICENSE`.
