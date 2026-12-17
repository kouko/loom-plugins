# Herdr native permission recovery — plan
intent: 2026-12-17-herdr-codex-sandbox-recovery@5f8299eb
charter: 1.1

## Current State Evidence
- Forward: `loom-workflow/skills/loom-herdr/SKILL.md` §2 loads installed Herdr instructions before operations.
- Reverse: `loom-workflow/skills/loom-herdr/README.md` advertises Codex sandbox help; inspect/search/conversation references retain their own operation boundaries.
- Error: `loom-workflow/skills/loom-herdr/SKILL.md` §Codex sandbox currently forbids retry after `Operation not permitted`.
- Data: `docs/loom/2026-12-17-herdr-codex-sandbox-recovery/evidence/host-permissions.md` records successful Codex recovery, local versions, official sources, and unverified host behavior.
- Boundary: `loom-workflow/skills/loom-herdr/references/inspect.md` requires read-only inspection; installed Herdr instructions require inspecting ambiguous mutation outcomes before repeating operations.

## Task DAG

### Wave 1

**W1-01 Correct permission recovery guidance and host notes** acceptance: 1, 2, 3, 4
- Files: `loom-workflow/skills/loom-herdr/SKILL.md`, `loom-workflow/skills/loom-herdr/README.md`, `loom-workflow/tests/loom-herdr/test_herdr_permissions.py`, `loom-workflow/tests/loom-herdr/test_skill_md.py`, `docs/loom/2026-12-17-herdr-codex-sandbox-recovery/evidence/host-permissions.md`
- Test: A1 positive: codex-native-retry; boundary: already-escalated. A2 positive: preserve-authority; negative: policy-denial-and-ambiguous-mutation. A3 positive: per-command-recovery; negative: mandatory-global-network. A4 positive: sourced-host-notes; boundary: unverified-live-schemas.
- Test maintenance: replace legacy `test_skill_md.py` stop/network-setting requirements with recognizable-error and native-retry expectations; preserve environment and installed-instruction coverage. Run the full Herdr test folder, including adversarial bounded-stop checks.
- Risk: agent-decided — keep recovery in the existing skill section; no wrapper or new runtime module. New focused contract cases cover escalation, explicit denial, ambiguous mutation, and host-specific limits absent from existing inspection/search tests. Build's full-package run exposed RED in `test_operation_not_permitted_message` and `test_no_retry`: these legacy pins still encoded the intentionally reversed stop/network contract. A scoped search covered the Herdr skill, its tests and this change's docs; only these two assertions retained those requirements.

### Wave 2

**W2-01 Release loom-workflow with synchronized metadata** after: W1-01 acceptance: 1, 2, 3, 4
- Files: `loom-workflow/.claude-plugin/plugin.json`, `loom-workflow/.codex-plugin/plugin.json`, `loom-workflow/CHANGELOG.md`, `loom-workflow/README.md`, `loom-workflow/README.ja.md`, `loom-workflow/README.zh-TW.md`, `README.md`, `loom-workflow/tests/scripts/test_release_metadata.py`
- Test: A1 positive: release-metadata-pins; negative: split-version. A2 positive: release-metadata-pins; negative: split-version. A3 positive: release-metadata-pins; negative: split-version. A4 positive: release-metadata-pins; negative: split-version. Run manifest synchronization and existing release tests.
- Risk: agent-decided — patch release because this fixes an existing non-station skill instruction; preserve unrelated changes. Use Claude manifest as version source; rewrite release pin and add changelog entry in the same commit.

## Simplicity check
- none found

## Questions asked
① — what — 這符合你的意思嗎？回答「是」也授權我在測試與審查通過後推送分支並建立待合併 PR；不包含合併，你也可以指定只做本機修改。

## Risks
1. Agent-decided — the user's confirmation also explicitly requested investigation of Claude Code, OpenCode, and agy. Acceptance 4 records that additional obligation before planning; their request supplies authorization, with no live-agent execution claimed.
2. Agent-decided — authority changes use native host approval only. No persistent permission change. Only sandbox-blocked operations qualify; explicit denial stops, and potentially applied mutations require state inspection before repetition.
3. Agent-decided — host documentation supports potential restrictions, not reproduced Herdr failures on Claude/OpenCode/agy. Live tool schemas and effective settings remain unverified and must be labeled accordingly.
4. User-decided — confirmed the scoped fix and automatic branch push/Ready PR on 2026-12-17; merge remains a separate decision.
