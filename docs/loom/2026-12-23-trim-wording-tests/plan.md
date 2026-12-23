# Trim tests that only compare guidance wording — plan
intent: 2026-12-23-trim-wording-tests@b0a4bdf70
charter: 1.1

## Current State Evidence
- Forward: `docs/loom/2026-12-23-trim-wording-tests/evidence/recheck.md` "In scope" lists each test, its verdict and what its deletion loses.
- Reverse: `loom-code/tests/test_module_criteria_text.py` "ENFORCED_BY" names tests in `test_adversary_layout.py`, `test_adversary_recipe_shape.py` and `test_adversary_routing.py` that stay.
- Error: `test_probe_spec_exists_product_gate.py` alone catches the spec pointer reversed to "do not read".
- Data: 1,455 lines were rechecked; 36 of 42 tests failed on a rewording that kept the meaning.
- Boundary: `docs/loom/intent/2026-09-23-adversarial-probes-earn-their-place.md` "Acceptance" 8 and 9 require the case-count checks, which stay.

## Task DAG

### Wave 1 — trimming

**W1-01 Trim the adversary guidance tests**  acceptance: 1, 2, 3, 4, 5
- Files: loom-code/tests/test_adversary_protocol.py, loom-code/tests/test_adversary_recipe_{code,spec,skill_gate}.py, loom-code/tests/test_adversary_routing.py, loom-code/tests/test_build_mechanical_checks.py
- Test: A1 positive: only_listed; negative: kept_groups_unchanged. A2 positive: survivor_fails; negative: no_survivor_keeps. A3 positive: loss_recorded; boundary: serious_loss_keeps. A4 positive: removal_fails; negative: reversal_fails. A5 positive: only_tests; boundary: release_metadata.
- Risk: agent-decided — helpers of the kept count checks stay whole. Coverage of these test files narrows as the user accepted.

**W1-02 Trim the other guidance tests**  acceptance: 1, 2, 3, 4
- Files: loom-code/tests/test_adversarial_*.py, loom-code/tests/test_probe_spec_exists_product_gate.py, loom-code/tests/test_probes_language_policy.py, loom-code/tests/test_write_plan_shape_text.py
- Test: A1 positive: only_listed; negative: kept_groups_unchanged. A2 positive: survivor_fails; negative: no_survivor_keeps. A3 positive: loss_recorded; boundary: serious_loss_keeps. A4 positive: removal_fails; negative: reversal_fails.
- Risk: agent-decided — the consent-related spec pointer moves to its sibling test before its own file goes. Coverage narrows as the user accepted.

### Wave 2 — release

**W2-01 Release loom-code**  after: W1-01, W1-02  acceptance: 6, 7
- Files: README.md, loom-code/**/plugin.json, loom-code/package.json, loom-code/README*.md, loom-code/CHANGELOG.md, loom-code/tests/test_write_plan_station_text.py
- Test: A6 positive: lines_down; boundary: counted_against_trunk. A7 positive: complete_suite; boundary: live_agy.
- Risk: agent-decided — patch version, because only tests change.

## Simplicity check
- Trim `test_adversary_protocol.py` by whole blocks and keep the number scanner the kept count checks use — adopted: the 37-line form in the recheck does not apply.
- Move the recipe-store and guide-path checks into `test_protocol_plus_the_matching_recipe_is_the_whole_procedure` — adopted: no separate test is needed.
- Strengthen the existing spec-pointer loop in `test_write_plan_shape_text.py` — adopted: no added block.
- Keep the code-recipe row count in its own file — adopted: another module may not name the recipe.

## Questions asked
① — what — 要照這個範圍刪除 B 批嗎？

## Risks
1. user-decided — delete or shrink the listed tests; keep the module-criteria checks, the case-count checks and the coldread tests (2026-12-23).
2. user-decided — merge without asking again when acceptance, reviews and CI all pass; stop and report when any Acceptance line fails; no outside review (2026-12-23).
3. "Small harm" is a judgement, not a measurement; a lost rule in a low-value row is then found only by reviewers.
4. Deleted tests can be restored from git history.
