# Acceptance testing with an agreed scope — plan
intent: 2026-12-30-bounded-acceptance-testing@01a2123cd
charter: 1.1

## Current State Evidence
- Forward: `loom-code/agents/acceptance-tester.md` step 4 makes a row `not verified` when any part was neither tested nor tried, with no agreed limit for many like items.
- Reverse: `capture-intent/SKILL.md` Step 2 and `confirm-intent.md` define an Acceptance line without mentioning its test scope or cost.
- Error: `closing-review/references/fixes.md` collects acceptance findings only after the reviewers return; `acceptance.md` never says what a failed row does before dispatch.
- Data: the report template keeps its columns, sections and verdict words; `evidence_coverage.py` parses only the sha line and the Verdict cell.
- Boundary: decisions kept: rule order (#277), covering tests and shared operations (#280), split default (#276). Replaced: #293's single collection, for acceptance findings before Round 1 only.

## Task DAG

### Wave 0
**W0-01 Acceptance lines state what is checked in full and what is sampled**  acceptance: 1, 3
- Files: loom-design/skills/capture-intent/SKILL.md, loom-code/skills/write-plan/references/confirm-intent.md
- Test: A1 positive: agent trial; negative: agent trial. A3 positive: agent trial; boundary: agent trial.
- Risk: Agent-decided: same rule in both files, since each works without the other plugin. Money, deleting or rewriting data, and permissions never get a sample. Add only the scope rule; the six-file reduction comes from W0-02 and W0-03.

**W0-02 Tester follows the agreed scope and may rely on a checked measurement record**  after: W0-01  acceptance: 2, 4, 5, 7
- Files: loom-code/agents/acceptance-tester.md, loom-code/agents/implementer.md, loom-code/skills/closing-review/references/acceptance-test-report.md, docs/loom/2026-12-30-bounded-acceptance-testing/evidence/rule-map.md
- Test: A2 positive: agent trial; negative: agent trial. A4 positive: agent trial; boundary: agent trial. A5 positive: agent trial; negative: agent trial. A7 positive: agent trial; boundary: agent trial.
- Risk: Agent-decided: sample counts go in the "What happened" cell, so no format changes. Without a stated sample, everything is still checked. `test_acceptance_test_report_shape.py` coverage is preserved.

**W0-03 Acceptance problems are fixed and re-tested before review**  after: W0-02  acceptance: 6, 8, 9
- Files: loom-code/skills/closing-review/references/acceptance.md, loom-code/skills/closing-review/references/fixes.md, docs/loom/2026-12-30-bounded-acceptance-testing/evidence/rule-map.md
- Test: A6 positive: agent trial; boundary: agent trial. A8 positive: rule-map cross-check; negative: rule-map cross-check. A9 positive: word count; boundary: word count.
- Risk: Agent-decided: `acceptance.md` holds everything up to the first reviewer dispatch, fixes included; `fixes.md` keeps only reviewer findings. A pre-review fix uses no review round. Every clause gets a rule-map row. Tests in `test_reviewer_mechanical_evidence.py` are preserved.

### Wave 1
**W1-01 Release loom-code 3.140.0 and loom-design 2.43.0**  after: W0-03  acceptance: 1
- Files: loom-code release metadata, loom-design release metadata, loom-code/CHANGELOG.md, loom-design/CHANGELOG.md, README.md, loom-code/tests/test_write_plan_station_text.py, loom-design/tests/spec/test_capture_intent_contract.py
- Test: A1 positive: test_current_release_metadata_is_synchronized; boundary: test_all_eligible_codex_manifests_in_sync.
- Risk: Agent-decided: minor bumps for station guidance. Open PR #295 also needs a version above 3.139.0 and must take the next one. Run `scripts/sync_codex_manifests.py --all`.

### Wave 2
**W2-01 Rewrite the tester and station rules around their decisions**  after: W1-01  acceptance: 2, 4, 5, 6, 8, 9
- Files: loom-code/agents/acceptance-tester.md, loom-code/skills/closing-review/references/acceptance.md, loom-code/skills/closing-review/references/acceptance-test-report.md, loom-code/skills/closing-review/references/fixes.md, loom-code/tests/test_engineering_quality_contract.py, loom-code/CHANGELOG.md, docs/loom/2026-12-30-bounded-acceptance-testing/evidence/rule-map.md
- Test: A2 positive: agent trial; negative: agent trial. A4 positive: agent trial; boundary: agent trial. A5 positive: agent trial; negative: agent trial. A6 positive: agent trial; boundary: agent trial. A8 positive: rule-map; negative: rule-map. A9 positive: word count; boundary: word count.
- Risk: Agent-decided: rows sharing an operation go to one tester, replacing #280's split of one row across testers. `test_engineering_quality_contract.py` narrows with the removed split rules; safeguard checks stay.

## Simplicity check
- W0-01 only adds the scope rule instead of also trimming two intake files — taken
- State fix-before-review once and leave `closing-review/SKILL.md` unedited — taken
- One file for every acceptance rule — declined: each reader would load rules it never uses, and loom-design and loom-code install separately; one home per reader instead

## Questions asked
- ① — what — 你要 A、B 還是 C？
- ① — what — 這是你要的嗎？

## Risks
1. user-decided — reorganise every acceptance rule (choice A), not all of loom and not only the three new rules.
2. user-decided — 「對，做到合併」 covers building, publishing and merging once checks pass; stop if an Acceptance line fails.
3. agent-decided — no test pins the new sentences. Trials give fresh agents the same cases under the old and new text; prompts and answers go in the evidence folder.
4. user-decided — related acceptance rules are brought together in this change (asked for during Build).
5. user-decided — rewrite the rules and their logic from the start to simplify them (asked for during Build); no safeguard is loosened.
6. Open PR #289 also edits `acceptance-tester.md` and PR #295 edits Build rules; whichever merges later resolves the conflict.
