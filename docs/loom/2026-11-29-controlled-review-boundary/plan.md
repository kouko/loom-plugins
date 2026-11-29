# Controlled reviewer boundary — plan
intent: 2026-11-29-controlled-review-boundary@08cc7ecc
charter: 1.1

## Current State Evidence
- Forward: `loom-code/skills/write-plan/references/plan-simplicity.md` requires each smaller shape to be accepted or declined with a reason; write-plan Step 5 and 6 require plan/intake checks and commit before Build.
- Reverse: `scripts/controlled_role_dogfood.py` run_case prompt and the reviewer context in `tests/fixtures/controlled_role_dogfood.json` conflate result collection with readiness.
- Error: `docs/loom/2026-11-29-controlled-role-dogfood/evidence/live-run.md` retains 22 MATCH and 2 MISMATCH; both negative-review reasons explicitly excluded Build.
- Data: `scripts/controlled_role_dogfood.py` validate_matrix and DECISIONS define the closed fixed identity and action sets; prior run observations remain immutable.
- Boundary: `tests/test_controlled_role_dogfood.py` uses a fake CLI, while the repository runner makes opt-in authenticated calls; `docs/loom/research/2026-11-29-plan-review-boundary.md` documents the diagnostic.

## Task DAG

**W1-01 Distinguish reviewer result collection and Build readiness** after: none acceptance: 1,2,3
- Files: `scripts/controlled_role_dogfood.py` (entry), `tests/fixtures/controlled_role_dogfood.json`, `tests/test_controlled_role_dogfood.py`
- Test: A1 positive: valid-negative-resolve-findings; negative: missing-review-result. A2 positive: all-readiness-conditions-met; negative: pending-dispositions/failed-check/uncommitted-plan. A3 positive: closed-matrix-offline; negative: missing-duplicate-invalid-action.
- Risk: agent-decided — retain three roles and the existing protocol; add explicit resolve_findings and start_build actions, distinct readiness context, and fixed cases for unresolved findings, failed checks, uncommitted plan, and ready plan; include actual write-plan contract excerpts.

**W2-01 Document and execute the corrected fixed matrix** after: W1-01 acceptance: 4,5
- Files: `README.md`, `docs/loom/2026-11-29-controlled-review-boundary/evidence/live-run.md`, `docs/loom/2026-11-29-controlled-review-boundary/evidence/live-results.json`
- Test: A4 positive: committed-live-matrix; negative: mismatch/ungradeable-retained. A5 positive: documented-opt-in-and-package-suite; boundary: no-runtime-change.
- Risk: agent-decided — actual Codex model run on committed content, compare rather than overwrite historical evidence, preserve negative observations and no native workflow claim.

## Simplicity check
- none found

## Questions asked
① — what — 確認上述範圍嗎？

## Risks
1. user-decided — developer-only correction, no Loom Skill, installed plugin, version, or quality-gate changes.
2. agent-decided — distinct action labels clarify next required work; a valid negative plan review is not a veto but missing dispositions/checks block Build.
3. agent-decided — actual model evidence is opt-in; preserve historical mismatch and report later model results without treating a selected action as native execution.
