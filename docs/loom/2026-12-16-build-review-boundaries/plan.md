# Separate Build and Closing Review — plan
intent: 2026-12-16-build-review-boundaries@72f2e320
charter: 1.1

## Current State Evidence
- Forward: loom-code/skills/build/SKILL.md:143 loads the review station's recipe selector.
- Reverse: loom-code/agents/reviewer.md:181 depends on that selector for Swift evidence.
- Error: loom-code/skills/build/SKILL.md:194 reads another station's recovery bound.
- Data: loom-code/skills/closing-review/SKILL.md:384 assembles verdict and probe data.
- Boundary: loom-code/tests/test_dispatch_profile_contract.py:67 checks whole-plugin availability.

## Task DAG
### Wave 1 — Probe ownership

**W1-01 Separate probe production from evidence interpretation** after: none acceptance: 1, 5
- Files: loom-code/skills/build/, loom-code/skills/closing-review/, loom-code/agents/, loom-code/tests/test_adversary*, affected adversary routing consumers and tests
- Test: A1 positive: recipe-routing; negative: review-private-recipe. A5 positive: Swift-evidence; negative: unverified-probe. Extend test_adversary_routing.py for producer isolation.
- Risk: agent-decided — Move recipes to Build and retain evidence interpretation at Review to avoid dual ownership. Preserve test_adversary_protocol.py and test_adversary_routing.py cases.

### Wave 2 — Station procedures

**W2-01 Route Build procedures** after: W1-01 acceptance: 1, 2, 3, 4, 5
- Files: loom-code/skills/build/, loom-code/tests/test_build*, affected Build consumers and tests
- Test: A1 positive: implementation; negative: review-internals. A2 positive: standalone; negative: missing-guide. A3 positive: change-route; negative: leak. A4 positive: normal; boundary: recovery. A5 positive: rerun; negative: failed-check. Extend test_build_recovery_rules.py for local limits.
- Risk: agent-decided — Keep ordering visible and defer independent procedures and exceptional recovery. Use local guides for host independence. Preserve test_build_mechanical_checks.py and test_build_recovery_rules.py coverage.

**W2-02 Route Closing Review procedures** after: W1-01 acceptance: 1, 2, 3, 4, 5
- Files: loom-code/skills/closing-review/, loom-code/tests/test_review*, loom-code/tests/test_closing*, affected Review consumers and tests
- Test: A1 positive: verdict; negative: producer-internals. A2 positive: isolated; negative: external-guide. A3 positive: change-route; negative: leak. A4 positive: ordinary; boundary: recovery. A5 positive: retry; negative: exhausted. Extend test_review_convergence_contract.py for moved limits.
- Risk: agent-decided — Keep prerequisites and stop conditions visible, load complete procedures before use. Preserve test_review_convergence_contract.py and test_closing_review_recovery_rules.py coverage.

### Wave 3 — Combined verification

**W3-01 Exercise isolated entries and measure reading** after: W2-01, W2-02 acceptance: 1, 2, 3, 4, 5
- Files: tests/test_skill_capability_boundaries.py, loom-code/tests/, docs/loom/2026-12-16-build-review-boundaries/evidence/, affected contract checks and consumers
- Test: A1 positive: handoff; negative: crossed-owner. A2 positive: parity; negative: drift. A3 positive: edit-add-delete; negative: misplaced-rule. A4 positive: word-count; boundary: recovery-cost. A5 positive: preserved-output; negative: unauthorized-skip. Extend boundary tests for station-specific isolation.
- Risk: agent-decided — Reuse existing mutation checks where compatible, preserve test_dispatch_profile_contract.py obligations. Count selected procedures and entries to expose hidden cost.

**W3-03 Follow routed sections in joint consumers** after: W2-01, W2-02 acceptance: 1, 5
- Files: scripts/controlled_role_dogfood.py (entry: role contract extraction), tests/test_controlled_role_dogfood.py, loom-code/tests/, affected cross-station consumers
- Test: A1 positive: loaded-contract; negative: missing-anchor. A5 positive: both-stations; negative: missing-stop. Reuse test_controlled_role_dogfood.py and existing cross-station cases.
- Risk: agent-decided — Existing excerpts read both entries by section. Follow the new owners while preserving test_controlled_role_dogfood.py and test_simplified_station_text.py coverage.

**W3-02 Publish synchronized loom-code metadata** after: W3-01, W3-03 acceptance: 5
- Files: loom-code/.claude-plugin/plugin.json, generated manifests, loom-code/CHANGELOG.md, loom-code/README*, README.md, loom-code/tests/test_write_plan_station_text.py
- Test: A5 positive: synchronized-release; negative: stale-pin. Reuse test_current_release_metadata_is_synchronized.
- Risk: agent-decided — Minor bump for station guidance. Preserve test_write_plan_station_text.py release coverage.

## Simplicity check
- none found

## Questions asked
① — what — 確認依照以上範圍執行嗎？

## Risks
1. agent-decided — Preserve public handoff semantics and executable checker interfaces. Distinguish missing evidence from failed execution to avoid bypassing review.
2. agent-decided — Local guide copies add maintenance cost. Compare required copies and preserve common executable tools. Keep comparison at 767da12e3 since the subsequent coding-style change leaves both entries intact.
