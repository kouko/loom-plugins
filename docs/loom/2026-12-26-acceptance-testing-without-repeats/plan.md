# Acceptance testing without repeated work — plan
intent: 2026-12-26-acceptance-testing-without-repeats@456bec2af
charter: 1.1

## Current State Evidence
- Forward: `loom-code/agents/acceptance-tester.md` step 7 says to run only covering tests, but never asks whether they cover the whole line; step 4 walks every line before that rule appears.
- Reverse: `loom-code/skills/closing-review/references/acceptance.md` cites the tester's "steps 3 and 7" and splits independent lines without assigning shared operations.
- Error: ekotoba, 2026-12-26: six testers; line 5 re-compared ids by script beside covering tests; damaged-file cases were tried by two testers.
- Data: the report keeps one row per line and UI flow, the evidence file one section per row (`acceptance-test-report.md`); neither format changes.
- Boundary: PR #276's split default and assembler rule stay, pinned in `test_engineering_quality_contract.py`; PR #277's order rule is applied to step 7. PR #279 holds version 3.129.0.

## Task DAG

### Wave 0
**W0-01 State coverage and shared-operation rules before the steps that need them**  acceptance: 1, 2, 3, 4, 5
- Files: loom-code/agents/acceptance-tester.md, loom-code/skills/closing-review/references/acceptance.md, loom-code/tests/test_engineering_quality_contract.py
- Test: A1 positive: test_acceptance_rows_reuse_covering_tests_and_shared_operations; negative: test_acceptance_rows_reuse_covering_tests_and_shared_operations. A2 positive: test_acceptance_rows_reuse_covering_tests_and_shared_operations; boundary: test_acceptance_rows_reuse_covering_tests_and_shared_operations. A3 positive: test_template_has_one_row_per_criterion_and_evidence_file_path; boundary: test_acceptance_rows_reuse_covering_tests_and_shared_operations. A4 positive: agent trial; boundary: agent trial. A5 positive: test_acceptance_rows_reuse_covering_tests_and_shared_operations; negative: test_acceptance_rows_reuse_covering_tests_and_shared_operations.
- Risk: Agent-decided: move the suite, evidence and no-repair steps before the walk; preserve `test_parallel_dispatch_defaults_and_boundaries`. Weakening evidence is the danger: uncovered parts stay tried by hand, and fresh-context and no-full-suite rules stay.

### Wave 1
**W1-01 Release loom-code 3.130.0**  after: W0-01  acceptance: 1
- Files: loom-code/.claude-plugin/plugin.json, loom-code/.codex-plugin/plugin.json, loom-code/plugin.json, loom-code/package.json, loom-code/CHANGELOG.md, loom-code/README*.md, README.md, loom-code/tests/test_write_plan_station_text.py
- Test: A1 positive: test_current_release_metadata_is_synchronized; boundary: test_all_eligible_codex_manifests_in_sync.
- Risk: Agent-decided: minor bump for station guidance, 3.130.0 because open PR #279 takes 3.129.0. Run `scripts/sync_codex_manifests.py --all` for the derived manifests.

## Simplicity check
- One new test function instead of ten cases; reuse the template row test; A4 is one agent trial — taken
- State the general shared-operation rule only in the tester; `acceptance.md` adds only the owner assignment and lower-verdict rule — taken

## Questions asked
- ① — what — 這是你要的嗎？

## Risks
1. user-decided — tester count and the parallel split default stay unchanged.
2. user-decided — one yes covers building, publishing and merging once checks pass; stop if an Acceptance line fails.
3. When different testers share an operation, the assembler combines verdicts by taking the lower one.
