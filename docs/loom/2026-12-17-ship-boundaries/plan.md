# Isolate Ship procedures — plan
intent: 2026-12-17-ship-boundaries@aad4be1d
charter: 1.1

## Current State Evidence
- Forward: loom-code/skills/ship/SKILL.md:19 checks publication authorization.
- Reverse: loom-code/tests/test_ship_station_text.py:19 reads the entry directly.
- Error: loom-code/skills/ship/SKILL.md:165 routes recovery.
- Data: loom-code/skills/ship/SKILL.md:60 defines PR sections.
- Boundary: loom-code/skills/ship/SKILL.md:87 reaches into planning for risk criteria.

## Task DAG
### Wave 1 — Procedure ownership

**W1-01 Route Ship procedures and migrate consumers** after: none acceptance: 1, 2, 3, 4, 5
- Files: loom-code/skills/ship/, loom-code/tests/test_ship*, loom-code/tests/local/, affected direct consumers and tests
- Test: A1 positive: routed-owner; negative: missing-stop. A2 positive: local-risk; negative: external-path. A3 positive: edit; negative: leak. A4 positive: CI-only; boundary: land-only. A5 positive: authorized; negative: revoked. Extend test_ship_station_text.py with route checks.
- Risk: agent-decided — Keep publication authorization and sequencing visible, defer procedure details. Preserve test_ship_worktree_merge.py and test_ship_risk_section_agent_decided_door.py coverage. Copy required risk guidance locally for portability.

### Wave 2 — Isolation and evidence

**W2-01 Exercise isolation and measure reading** after: W1-01 acceptance: 1, 2, 3, 4, 5
- Files: tests/test_skill_capability_boundaries.py, tests/fixtures/station-obligations/ship/, loom-code/tests/test_ship*, docs/loom/2026-12-17-ship-boundaries/evidence/
- Test: A1 positive: owner; negative: misplaced. A2 positive: standalone-parity; negative: drift. A3 positive: change-add-remove; negative: pre-collection-relocation. A4 positive: path-counts; boundary: all-guides. A5 positive: normal-recovery; negative: unauthorized. Extend test_skill_capability_boundaries.py for Ship.
- Risk: agent-decided — Reuse mutation checks and independent obligations. Compare identical scenarios against 13b0f9c5c including denial and recovery. Record selected word counts, regressions and limits.

### Wave 3 — Release

**W3-01 Synchronize loom-code 3.107.0** after: W2-01 acceptance: 5
- Files: loom-code/.claude-plugin/plugin.json, generated manifests, loom-code/CHANGELOG.md, loom-code/README*, README.md, loom-code/tests/test_write_plan_station_text.py
- Test: A5 positive: synchronized-release; negative: stale-pin. Reuse test_current_release_metadata_is_synchronized.
- Risk: agent-decided — Minor bump for station guidance. Update CHANGELOG and release pin in test_write_plan_station_text.py together with generated manifests.

## Simplicity check
- none found

## Questions asked
① — what — 確認依照以上範圍執行嗎？

## Risks
1. agent-decided — Keep executable tools and public handoffs stable. Separate publication consent from merge approval to avoid unintended delivery.
2. agent-decided — Check local copies against their source to bound drift without runtime coupling.
3. agent-decided — Main released coding-style as 3.106.0 in #223 during Build. Move Ship to 3.107.0 to avoid reusing that version. Keep 13b0f9c5c as the measurement baseline.
