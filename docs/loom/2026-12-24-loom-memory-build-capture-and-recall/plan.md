# Re-center loom-memory on AGENTS.md and auto-trigger read-only host-memory triage — plan
intent: 2026-12-24-loom-memory-build-capture-and-recall@d2632104a
charter: 1.1

## Current State Evidence
- Forward: `loom-workflow/skills/loom-memory/SKILL.md` and `references/recall.md` require reading `docs/loom/memory/index.md` (currently 165 KB across 320 files).
- Reverse: `loom-workflow/hooks/hooks.json` registers `UserPromptSubmit` (`visualization-card`) and `PostToolUse` (`memory-mirror-reminder`), with no session-start inventory hook.
- Error: `memory-mirror-reminder` only reminds on single writes and never scans, deduplicates, or proposes a triage table; 37 Claude Code notes accumulated un-triaged.
- Data: Local Claude Code stores per-repo Markdown notes under `~/.claude/projects/<slug>/memory/*.md`; Codex mixes SQLite v1/v2; agy and OpenCode have no per-repo memory store.
- Boundary: `loom-workflow/tests/loom-memory/test_memory_mirror_hook.py` pins `PostToolUse` matchers and `memory-mirror-reminder` text; `loom-workflow/.claude-plugin/plugin.json` is at `5.44.2`.

## Task DAG

### Wave 0
**W0-01 Add read-only triage script with --hook mode and SessionStart wiring**  acceptance: 1, 2, 3, 5
- Files: loom-workflow/skills/loom-memory/scripts/triage_host_memory.py, loom-workflow/hooks/hooks.json, loom-workflow/tests/loom-memory/test_triage_host_memory.py
- Test: A1 positive: test_scan_extracts_summaries_and_deduplicates; negative: test_excludes_index_and_missing_dir. A2 positive: test_hook_triggers_on_pending_notes; negative: test_hook_silent_under_threshold_or_cooldown. A3 positive: test_never_mutates_repo_or_host_notes; boundary: test_hook_fail_open_on_malformed_input. A5 positive: test_session_start_hook_wired; boundary: test_unsupported_hosts_reported.
- Risk: Stdlib-only script; must not alter `PostToolUse` entries tested by `test_memory_mirror_hook.py`. Agent-decided: single script with `--hook` mode (default threshold=1, 24h cooldown) and external state file.

### Wave 1
**W1-01 Re-center loom-memory on AGENTS.md with inline triage section**  after: W0-01  acceptance: 3, 4, 5
- Files: loom-workflow/skills/loom-memory/SKILL.md, loom-workflow/skills/loom-memory/references/recall.md, loom-workflow/tests/loom-memory/test_skill_contract.py
- Test: A3 positive: test_triage_requires_user_confirmation_and_desensitization; negative: test_triage_forbids_unconfirmed_writes. A4 positive: test_agents_md_index_and_targeted_recall; negative: test_no_mandatory_full_index_read. A5 positive: test_skill_contract_suite; boundary: test_existing_memory_tools_unchanged.
- Risk: Preserves existing `loom_memory.py` compatibility; agent-decided to inline `## Host-memory triage` in `SKILL.md` and update `test_skill_contract.py` only where `index.md`-first wording changes.

### Wave 2
**W2-01 Bump loom-workflow minor version and sync release metadata**  after: W1-01  acceptance: 5
- Files: loom-workflow/.claude-plugin/plugin.json, loom-workflow/CHANGELOG.md, loom-workflow/README.md, loom-workflow/README.ja.md, loom-workflow/README.zh-TW.md, README.md, loom-workflow/tests/scripts/test_release_metadata.py
- Test: A5 positive: test_release_metadata_synchronized; boundary: test_all_eligible_codex_manifests_in_sync.
- Risk: AGENTS.md requires minor bump (`5.44.2` -> `5.45.0`) for new hook/script capability, plus `scripts/sync_codex_manifests.py --all`, READMEs, CHANGELOG, and pin test.

## Simplicity check
- Merge W0-02 wrapper script and test file into W0-01 via `--hook` mode — taken
- Inline `## Host-memory triage` directly in `SKILL.md` instead of adding `references/triage.md` — taken

## Questions asked
- ① — what — 這樣的需求與驗收條件是否符合你的意思？確認後我就建立分支、定案並開始規劃與實作。

## Risks
1. Hook and triage script must never modify `docs/loom/memory/`, `AGENTS.md`, or delete host memory notes before explicit user confirmation.
2. Only `loom-workflow` and root `README.md` are modified; `loom-code`, `loom-design`, and `digest.py` stay untouched.
