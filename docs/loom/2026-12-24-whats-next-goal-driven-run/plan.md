# Refactor whats-next into goal-driven single-branch execution — plan
intent: 2026-12-24-whats-next-goal-driven-run@0ac6f4e55
charter: 1.1

## Current State Evidence
- Forward: `loom-workflow/skills/whats-next/SKILL.md` (131 lines, 1,138 words) recommends a single next action and continues authorized work without mapping the full remaining path to the current branch's completion.
- Reverse: `loom-workflow/tests/whats-next/test_contract.py` pins inline `Before claiming completion`, `roadmap` link, `using-loom-workflow` routing, and no subfolder beside `SKILL.md`.
- Error: `loom-workflow/skills/whats-next/SKILL.md:128-131` holds an orphan evaluation note (`Output samples and description-only selection...`) and repeats continuation rules across four sections.
- Data: Effective agent planning anchors on end-state acceptance criteria, sequences remaining steps with checks, runs authorized steps continuously, and stops only at real authorization or blocker boundaries.
- Boundary: `loom-workflow/.claude-plugin/plugin.json` is at `5.44.1`; `AGENTS.md` requires a patch bump, CHANGELOG entry, synced manifests, README updates, and pin tests.

## Task DAG

### Wave 0
**W0-01 Refactor whats-next SKILL.md for goal-driven single-branch runs**  acceptance: 1, 2, 3, 4
- Files: loom-workflow/skills/whats-next/SKILL.md, loom-workflow/tests/whats-next/test_contract.py
- Test: A1 positive: test_goal_driven_continuation_and_boundaries; negative: test_goal_driven_continuation_and_boundaries. A2 positive: test_goal_driven_continuation_and_boundaries; negative: test_goal_driven_continuation_and_boundaries. A3 positive: test_trimmed_structure_and_word_cap; boundary: test_pre_completion_checks_cover_each_artifact_type_inline. A4 positive: test_skill_is_discoverable_and_self_contained; boundary: test_planning_owner_is_linked_from_advice_and_router.
- Risk: Must preserve `test_contract.py` invariants (inline `Before claiming completion`, 5 table rows, `roadmap` link, no subfolder) and stay <= 1,138 words. Agent-decided: express end-goal cap, remaining-step run, and stop rules in plain words inline.

### Wave 1
**W1-01 Bump loom-workflow patch version and sync release metadata**  after: W0-01  acceptance: 4
- Files: loom-workflow/.claude-plugin/plugin.json, loom-workflow/CHANGELOG.md, loom-workflow/README.md, loom-workflow/README.ja.md, loom-workflow/README.zh-TW.md, README.md, loom-workflow/tests/scripts/test_release_metadata.py
- Test: A4 positive: test_release_metadata_synchronized; boundary: test_all_eligible_codex_manifests_in_sync.
- Risk: AGENTS.md requires patch bump (`5.44.1` -> `5.44.2`), synced manifests via `scripts/sync_codex_manifests.py --all`, README updates, CHANGELOG entry, and pin test check before attestation.

## Simplicity check
- Use plain end-goal cap, remaining-step run, and stop rules without framework labels, and consolidate new checks into two tests — taken

## Questions asked
- ① — what — 這樣的需求與驗收條件是否符合你的意思？確認後我就建立分支、定案並繼續往下規劃與實作。

## Risks
1. Rewriting `whats-next/SKILL.md` must preserve all existing `test_contract.py` inline assertions, `Before claiming completion` rows, and authorization stop boundaries.
2. Only `loom-workflow` is modified; `loom-code` and `loom-design` stay untouched.
