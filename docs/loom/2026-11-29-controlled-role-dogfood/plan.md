# Controlled role dogfood — plan
intent: 2026-11-29-controlled-role-dogfood@cd41c52c
charter: 1.1

## Current State Evidence
- Forward: Codex 0.172.0 generated `ThreadStartParams.dynamicTools`, `ServerRequest.item/tool/call` and `DynamicToolCallResponse` supported the successful local prototype.
- Reverse: `loom-code/agents/implementer.md` Output contract, `reviewer.md` Output, and `acceptance-tester.md` What you write define distinct role result boundaries.
- Error: the prototype recorded 23/24 first-round matches; omitted plan-lens context caused a conservative hold; refined reviewer retest matched 8/8.
- Data: `loom-code/skills/closing-review/references/lenses.md` Plan lens and the three role contracts supply source-pinned grading context; prior evidence is retained separately.
- Boundary: `scripts/run_package_tests.py` TEST_ROOTS and `tests/conftest.py` allow root offline tests; opt-in authenticated execution remains outside the package suite.

## Task DAG

**W1-01 Implement the controlled local runner** after: none acceptance: 1,2,3,4
- Files: `scripts/controlled_role_dogfood.py` (entry), `tests/fixtures/controlled_role_dogfood.json`, `tests/test_controlled_role_dogfood.py`
- Test: A1 positive: three-role-matrix; negative: incomplete-case. A2 positive: matching-observation; negative: early-stop/malformed. A3 positive: replay-metadata; negative: private-output. A4 positive: offline-grading; boundary: no-host-call.
- Risk: agent-decided — one standard-library runner, fixed cases, closed decisions, bounded app-server subprocess; distinguish fixture role results from native agents, do not persist raw startup or unrelated tool output, use local opt-in execution only.

**W2-01 Document usage and retain prior pilot evidence** after: W1-01 acceptance: 3,6
- Files: `README.md`, `docs/loom/2026-11-29-controlled-role-dogfood/evidence/prototype.md`, `docs/loom/2026-11-29-controlled-role-dogfood/evidence/prototype-results.json`
- Test: A3 positive: retained-original-and-rerun; negative: omitted-mismatch. A6 positive: documented-opt-in; negative: runtime-gate.
- Risk: agent-decided — root developer documentation and compact source-pinned pilot results; no plugin files or release metadata changed because this is repository-only tooling.

**W3-01 Execute the formal tool on clean committed content** after: W2-01 acceptance: 5,6
- Files: `docs/loom/2026-11-29-controlled-role-dogfood/evidence/live-run.md`, `docs/loom/2026-11-29-controlled-role-dogfood/evidence/live-results.json`
- Test: A5 positive: all-three-roles-live; negative: ungradeable-retained. A6 positive: complete-package-suite; boundary: no-runtime-change.
- Risk: agent-decided — actual pinned model and deterministic local fixtures; retain observations and failures without claiming native subagent or full workflow coverage; no real repo writes from model.

## Simplicity check
- Single runner with fixed data and pure observation grading, no generic framework or installed component — taken

## Questions asked
① — what — 確認以上範圍嗎？

## Risks
1. user-decided — repository-only developer test tool; opt-in existing Codex account, no automatic model calls in package suite or CI.
2. agent-decided — app-server experimental protocol may change; explicit unavailable or ungradeable outcome, never treat transport success as completion.
3. agent-decided — no runtime role, gate, plugin version or install changes; preserved prior evidence and actual new candidate execution are separate claims.
