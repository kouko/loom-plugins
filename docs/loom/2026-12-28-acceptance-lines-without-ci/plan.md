# Keep suite and CI results out of Acceptance — plan
intent: 2026-12-28-acceptance-lines-without-ci@d41441cd9
charter: 1.1

## Current State Evidence
- Forward: `loom-design/skills/capture-intent/SKILL.md` Step 2 Acceptance bullet and `loom-code/skills/write-plan/references/confirm-intent.md` "Acceptance holds each" guide drafting; neither mentions suite or CI results.
- Reverse: `write-plan` reads `confirm-intent.md` only when loom-design is absent, so both places need the rule.
- Error: `land.py` `_close_out_blocker` refuses any Acceptance status other than `works`; PR #285 line 5 was `not_verified`.
- Data: `loom-code/agents/acceptance-tester.md` step 4 forbids running the full suite; the report is committed before the PR and its CI exist.
- Boundary: a change whose outcome is test or CI behaviour still needs that behaviour in Acceptance.

## Task DAG

### Wave 1

**W1-01 State the rule in both drafting places**  after: none  acceptance: 1, 2, 3
- Files: loom-design/skills/capture-intent/SKILL.md, loom-code/skills/write-plan/references/confirm-intent.md, loom-design/tests/spec/test_capture_intent_contract.py
- Test: A1 positive: shared-rule-text; negative: rule-missing. A2 positive: shared-rule-text; negative: copies-differ. A3 positive: shared-rule-text; negative: exception-missing. One test function decides all.
- Risk: agent-decided: identical text in both files, one drift test; no template edit, since both drafting paths read these files. Existing text coverage preserved. No earlier decision found against it.

### Wave 2

**W2-01 Release loom-design 2.41.0 and loom-code 3.133.0**  after: W1-01  acceptance: 1, 2
- Files: loom-design/**/p*.json, loom-code/**/p*.json, loom-*/*.md, README.md, loom-design/tests/spec/test_capture_intent_contract.py, loom-code/tests/test_write_plan_station_text.py
- Test: A1 positive: loom-design-release-metadata; negative: stale-version. A2 positive: loom-code-release-metadata; negative: stale-version.
- Risk: agent-decided: minor bumps for station guidance; manifests derived by `scripts/sync_codex_manifests.py --all`. CHANGELOG entry and version pins in both existing tests included.

## Simplicity check
- One test asserting the same full rule text in both files instead of six cases — taken

## Questions asked
① — what — 這是你要的嗎？

## Risks
1. user-decided — put the rule in the drafting instructions rather than only in one agent's memory.
2. user-decided — a suite or CI requirement the user states goes to Constraints, and the rest of a mixed line stays in Acceptance.
3. Prose cannot force compliance; acceptance testing drafts real intents with fresh agents from the changed text, once per plugin setup.
