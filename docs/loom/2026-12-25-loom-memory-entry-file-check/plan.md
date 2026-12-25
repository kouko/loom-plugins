# Check CLAUDE.md imports @AGENTS.md during loom-memory triage — plan
intent: 2026-12-25-loom-memory-entry-file-check@8624d6dcd
charter: 1.1

## Current State Evidence
- Forward: `loom-workflow/skills/loom-memory/scripts/triage_host_memory.py` scans Claude Code host memory notes and emits CLI JSON plus `SessionStart` hook `additionalContext`.
- Reverse: `loom-workflow/skills/loom-memory/SKILL.md` directs agents to add promoted links in `AGENTS.md`, assuming Claude Code loads it.
- Error: Adopting repos with `CLAUDE.md` missing `@AGENTS.md` silently miss `AGENTS.md` memory links on Claude Code; neither the script nor `SKILL.md` detects this gap.
- Data: `AGENTS.md` and `CLAUDE.md` sit at repo root; HTML comments and fenced code blocks must not count as active `@AGENTS.md` imports.
- Boundary: `loom-workflow/.claude-plugin/plugin.json` is at `5.45.0`; `AGENTS.md` requires a patch bump (`5.45.0` -> `5.45.1`), synced manifests, READMEs, CHANGELOG, and pin test.

## Task DAG

### Wave 0
**W0-01 Add read-only entry-file import check and SKILL.md note**  acceptance: 1, 2, 3, 4
- Files: loom-workflow/skills/loom-memory/scripts/triage_host_memory.py, loom-workflow/skills/loom-memory/SKILL.md, loom-workflow/tests/loom-memory/test_triage_host_memory.py
- Test: A1 positive: test_entry_file_status_states; negative: test_entry_file_ignores_fenced_or_commented_import. A2 positive: test_hook_warns_when_claude_md_missing_import; negative: test_hook_no_warning_when_entry_ok. A3 positive: test_entry_check_never_modifies_claude_or_agents_md; boundary: test_missing_agents_md_without_claude_md. A4 positive: test_triage_host_memory_suite; boundary: test_entry_check_leaves_existing_fields_intact.
- Risk: Keeps script and hook strictly read-only; agent-decided to strip fenced blocks and HTML comments before checking for a standalone `@AGENTS.md` line and emit `entry_file_status` in CLI JSON.

### Wave 1
**W1-01 Bump loom-workflow patch version and sync release metadata**  after: W0-01  acceptance: 4
- Files: loom-workflow/.claude-plugin/plugin.json, loom-workflow/CHANGELOG.md, loom-workflow/README.md, loom-workflow/README.ja.md, loom-workflow/README.zh-TW.md, README.md, loom-workflow/tests/scripts/test_release_metadata.py
- Test: A4 positive: test_release_metadata_synchronized; boundary: test_all_eligible_codex_manifests_in_sync.
- Risk: AGENTS.md requires patch bump (`5.45.0` -> `5.45.1`), `scripts/sync_codex_manifests.py --all`, README updates, CHANGELOG entry, and pin test.

## Simplicity check
- none found

## Questions asked
- ① — consequence — 是否同意「偵測到缺失時提醒、你確認後才加上 `@AGENTS.md`」（而非無聲自動修改）？

## Risks
1. Check must remain strictly read-only and never edit `CLAUDE.md` or create `AGENTS.md` without explicit user confirmation.
2. Only `loom-workflow` and root `README.md` are modified; `loom-code` and `loom-design` stay untouched.
