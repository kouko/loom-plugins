# Remove duplicate and dead adversarial tests — plan
intent: 2026-12-23-remove-dead-adversarial-tests@b57bd6edd
charter: 1.1

## Current State Evidence
- Forward: `docs/loom/2026-12-23-remove-dead-adversarial-tests/evidence/inventory.md` "Batch A" lists the 6,135 lines judged duplicate or unable to fail.
- Reverse: `loom-code/tests/test_module_criteria_text.py` "ENFORCED_BY" names batch A tests; `test_build_mechanical_checks.py`, `test_adversary_layout.py` and `test_adversary_recipe_shape.py` import helpers from `test_adversary_routing.py`.
- Error: `loom-code/tests/test_probes_coldread_abuse_coldread_branch_end.py` compares live copies with docs copies byte for byte.
- Data: 3,621 of the batch A lines were confirmed by a run mutation; the others were judged by reading.
- Boundary: `AGENTS.md` "Module Criteria" requires an executable check for each criterion.

## Task DAG

### Wave 1 — removals

**W1-01 Remove batch A from adversary and probe tests**  acceptance: 1, 2, 3, 4, 5
- Files: loom-code/tests/test_adversary_*.py, loom-code/tests/test_probe_*.py, loom-code/tests/test_rehearse_probes.py, loom-code/tests/test_module_criteria_text.py
- Test: A1 positive: only_batch_a; negative: other_batch_kept. A2 positive: survivor_fails; negative: no_survivor_keeps. A3 positive: mutation_missed; boundary: frozen_target. A4 positive: unconfirmed_listed; boundary: shared_helper. A5 positive: criteria_checked; negative: product_untouched.
- Risk: agent-decided — a criterion moves to a kept check only when breaking it makes that check fail; otherwise its test stays. Coverage of the edited test files is preserved.

**W1-02 Remove batch A from the other loom-code tests**  acceptance: 1, 2, 3, 4
- Files: loom-code/tests/test_probes_*.py, loom-code/tests/test_adversarial_*.py, loom-code/tests/test_abuse_*.py, loom-code/tests/test_*_adversarial.py
- Test: A1 positive: only_batch_a; negative: other_batch_kept. A2 positive: survivor_fails; negative: no_survivor_keeps. A3 positive: mutation_missed; boundary: frozen_target. A4 positive: unconfirmed_listed; boundary: accidental_cover.
- Risk: agent-decided — the answer-format check moves into a direct assertion before its accidental cover goes. Coverage is preserved.

**W1-03 Remove batch A outside loom-code**  acceptance: 1, 2, 3, 4
- Files: loom-workflow/tests/**, loom-design/tests/**, tests/**, claude-only/file-preview/tests/**
- Test: A1 positive: only_batch_a; negative: other_batch_kept. A2 positive: survivor_fails; negative: no_survivor_keeps. A3 positive: mutation_missed; boundary: frozen_target. A4 positive: unconfirmed_listed; boundary: shared_helper.
- Risk: agent-decided — a test that only guards another test may go, since the product stays protected. Coverage is preserved.

### Wave 2 — release

**W2-01 Release the touched plugins**  after: W1-01, W1-02, W1-03  acceptance: 6, 7
- Files: README.md, loom-*/**/plugin.json, loom-*/package.json, loom-*/README*.md, loom-*/CHANGELOG.md, claude-only/file-preview/**, docs/loom/2026-12-23-remove-dead-adversarial-tests/evidence/removal-record.md
- Test: A6 positive: lines_down; boundary: suite_time. A7 positive: complete_suite; boundary: live_agy.
- Risk: agent-decided — patch versions, because only tests change. Version tests move with the release.

## Simplicity check
- One static scan plus one rehearsal copy per routed recipe instead of per-kind repository copies — taken
- The kept unrouted-kind shape test enforces `add` — taken
- The kept hand-list scan, widened to recipe test-module names, enforces `remove` — taken

## Questions asked
① — what — 要先刪 A 批嗎？

## Risks
1. user-decided — delete batch A only; discuss B and C one at a time afterwards (2026-12-23).
2. user-decided — merge without asking again when acceptance, reviews and CI all pass; stop and report when any Acceptance line fails; no outside review (2026-12-23).
3. A mutation shows one defect; another could still separate a duplicate pair. Entries without a clear result are kept.
4. Deleted tests can be restored from git history.
5. agent-decided — the static `change` scan covers more files and rules than the old test, but misses pins under four words, regex pins and split strings; the rehearsal catches these only in the test modules it runs.
