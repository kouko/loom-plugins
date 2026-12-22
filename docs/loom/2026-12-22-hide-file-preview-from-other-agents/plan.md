# Offer file-preview only to Claude Code — plan
intent: 2026-12-22-hide-file-preview-from-other-agents@ef3373899
charter: 1.1

## Current State Evidence

- Forward: `.claude-plugin/marketplace.json:23` lists `file-preview`; Codex falls back to this file because `.agents/plugins/marketplace.json` is absent.
- Reverse: `scripts/run_package_tests.py:55`, `.github/workflows/loom-workflow-ci.yml:45`, `tests/test_file_preview_registration.py:14`, `tests/test_sync_codex_manifests.py:289`, `README.md:20` and `AGENTS.md:65` name the current folder.
- Error: Codex 0.179.0 `plugin add file-preview@loom` succeeds; `agy plugin install <repo>` installs four plugins. Both reproduced in isolated homes on 2026-12-22.
- Data: `scripts/sync_codex_manifests.py:79-83` already separates `CODEX_ELIGIBLE` from `CLAUDE_ONLY`.
- Boundary: agy installs every top-level plugin folder regardless of any marketplace file; a plugin one folder deeper was skipped in an isolated trial.

## Task DAG

**W1-01 Publish file-preview to Claude Code only**  after: none  acceptance: 1, 2, 3, 4, 5
- Files: `claude-only/file-preview/`, `.agents/plugins/marketplace.json`, `.claude-plugin/marketplace.json`, `scripts/`, `tests/`, `.github/workflows/loom-workflow-ci.yml`, `AGENTS.md`, `README.md`
- Test: A1 positive: codex-list-shared; negative: codex-list-claude-only. A2 positive: top-level-shared; negative: top-level-claude-only. A3 positive: claude-list-four; negative: claude-source-missing. A4 positive: version-pins; boundary: old-path-gone. A5 positive: lists-agree; negative: lists-diverge.
- Risk: Moves every path consumer; `tests/test_sync_codex_manifests.py`, `tests/test_file_preview_registration.py` and `tests/test_run_package_tests.py` coverage is preserved, then widened. Bump file-preview to 0.2.2. agent-decided.

## Simplicity check

- Keep the folder, delete its plugin.json and hold the version in the Claude marketplace entry — declined: breaks the AGENTS.md rule that plugin.json is each plugin's version source, and the user confirmed the move.

## Questions asked

① — what — 這是你要的嗎？
① — consequence — 要不要順便移除你電腦上 Antigravity 裡的 `file-preview`？

## Risks

1. An installed copy may not follow the changed marketplace source; acceptance testing updates a real 0.2.1 install in an isolated Claude Code config.
2. agent-decided — hand-write the three-entry Codex list and guard it by test; generating it adds code for data that rarely changes.
3. agent-decided — move the folder rather than document per-plugin installs; agy reads no list, so documentation cannot stop a whole-repository install.
4. user-decided — remove the maintainer's own Antigravity copy of file-preview, only after the pull request merges, because their updater reinstalls it from main.
