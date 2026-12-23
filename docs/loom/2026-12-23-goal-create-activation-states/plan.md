# goal-create activation states — plan
intent: 2026-12-23-goal-create-activation-states@5aab886ab
charter: 1.1

## Current State Evidence
- Forward: `loom-workflow/skills/goal-create/references/claude-activation.md` calls `ProposeGoal`, reports pending on the confirmation path, then sends every "non-success result" to the manual `/goal` command.
- Reverse: `SKILL.md` Host activation table routes Claude Code here; the three goal-create READMEs summarise the same manual fallback in their own language.
- Error: a pending approval is also a non-success result, so both reports apply together; no text covers a decline or silence.
- Data: `sdk-tools.d.ts` 2.1.356 returns only `condition` and `askUser`; with a Goal already active the approval dialog appears even for `ask_user: false`.
- Boundary: `test_skill_md.py` host-layout tests forbid naming `ProposeGoal` in `SKILL.md` or the Codex adapter; `test_readmes.py` requires it near `/goal` in each README.

## Task DAG

### Wave 0

**W0-01 Replace the pending and failure prose with one state table; release**  after: none  acceptance: 1, 2, 3, 4, 5, 6, 7
- Files: `loom-workflow/skills/goal-create/references/claude-activation.md`, `loom-workflow/skills/goal-create/README*.md`, `loom-workflow/tests/goal-create/test_skill_md.py`, `loom-workflow/CHANGELOG.md`, `loom-workflow/.claude-plugin/plugin.json` and derived manifests, `README.md` and `loom-workflow/README*.md`, `loom-workflow/tests/scripts/test_release_metadata.py`
- Test: A1 positive: activation-table-equals-expected; negative: any-row-changed. A2 positive: activation-table-equals-expected; negative: any-row-changed. A3 positive: activation-table-equals-expected; negative: any-row-changed. A4 positive: activation-table-equals-expected; negative: any-row-changed. A5 positive: activation-table-equals-expected; negative: any-row-changed. A6 positive: activation-table-equals-expected; negative: any-row-changed. A7 positive: discovery-names-host-goal-tools; negative: missing-host-tool.
- Risk: Existing host-layout tests stay. agent-decided: one equality test over the parsed table, because sentence pins let a wrapping negation pass; README agreement is review-only; patch bump to 5.40.1, because no station, field or rule id changes.

## Simplicity check
- One whole-table equality test instead of fourteen cases — taken
- No new README test; change only the fallback condition there — taken

## Questions asked
- none

## Risks
1. user-decided — a declined Goal gets no manual command; the complete condition is already shown above and can be copied.
2. The real approval dialog is not exercised; how the host reports a later approval or decline is not in the published tool result.
