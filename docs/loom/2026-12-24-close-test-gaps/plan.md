# Close the recorded test gaps — plan
intent: 2026-12-24-close-test-gaps@68f4dcdb3
charter: 1.1

## Current State Evidence
- Forward: `loom-code/tests/test_adversarial_plugin_root_marker.py` "There is no supported path on any other host" names no location, so the location rule rejects it before the negation rule is reached; the fenced case has the same fault.
- Reverse: `loom-code/tests/test_adversarial_version_metadata_sync.py` "3.7.2" searches for one old version only.
- Error: `loom-code/tests/test_adversarial_blocked_publish_routes.py` "input=stdin)" sets no limit, so a named-pipe defect hangs the run.
- Data: `loom-workflow/tests/scripts/test_adversarial_visualization_card_hosts.py` "80dbc465" compares output bytes with an old commit and skips when it is absent.
- Boundary: `loom-workflow/tests/loom-visualization/test_adversarial_probes.py` "An indented fence around a broken diagram" also passes when no block is found.

## Task DAG

### Wave 1 — tests and release

**W1-01 Repair the loom-code tests**  acceptance: 2, 3, 5
- Files: loom-code/tests/test_adversarial_plugin_root_marker.py, loom-code/tests/test_adversarial_blocked_publish_routes.py, loom-code/tests/test_adversarial_version_metadata_sync.py
- Test: A2 positive: serious_gaps_none; negative: no_new_test_file. A3 positive: broken_rule_fails; negative: unbroken_rule_passes. A5 positive: only_tests_changed; negative: release_data_excepted.
- Risk: agent-decided — repaired inputs narrow nothing; the removed version search is covered for manifests and READMEs by other tests, but not for a stale number in a skill's prose.

**W1-02 Repair the loom-workflow tests, record the gaps and release**  after: W1-01  acceptance: 1, 4, 6
- Files: loom-workflow/tests/scripts/test_adversarial_visualization_card_hosts.py, loom-workflow/tests/loom-visualization/test_adversarial_probes.py, docs/loom/2026-12-24-close-test-gaps/evidence/gap-record.md, README.md, loom-*/**/*.json, loom-*/README*.md, loom-*/CHANGELOG.md, loom-*/tests/**/*.py
- Test: A1 positive: nine_gaps_recorded; negative: unclear_gap_disclosed. A4 positive: test_lines_fall; negative: line_count_stated. A6 positive: complete_suite; boundary: live_agy.
- Risk: The deleted byte comparison alone noticed a changed order of JSON keys, which no reader depends on. Patch versions, because only tests change.

## Simplicity check
- Repair test inputs in place instead of adding cases — taken
- Leave small gaps recorded and uncovered — taken

## Questions asked
① — what — 要處理測試沒有保護到的地方嗎？
① — what — 6 和 7 要不要一起處理？

## Risks
1. user-decided — the two loom-workflow tests are included, although this round of simplification otherwise leaves loom-workflow alone (2026-12-24).
2. user-decided — merge without asking again when acceptance, reviews and CI all pass; stop and report when any Acceptance line fails; no outside review (2026-12-24).
3. agent-decided — no gap was serious, so no protection is added; gaps 1, 2 and 9 stay open and are recorded.
4. Gap 1 was noted under a name found nowhere in the repository; the measured check is the best match, not a certainty.
