# Restructure closing-review checks and guidance — plan
intent: 2026-12-22-restructure-closing-review@728110f05
charter: 1.1

## Current State Evidence
- Forward: `loom-code/scripts/loom_checker/command_handlers/finalize.py` `_finalize` validates verdicts and commands only after reviewers finish, then executes and attests.
- Reverse: `loom-code/skills/closing-review/SKILL.md` §2-§5 plus 17 references; `loom-code/skills/build/references/integration.md` runs the suite before hand-off.
- Error: `loom_checker/reviewers.py` `outside_verdict_failure` refuses mixed lenses at finalization; `external_review.py` `_consent_valid` returns one undifferentiated reason.
- Data: `package_tests.py` keeps MAC-signed suite records per content digest under the Git common directory; no failed probe run is recorded.
- Boundary: adversarial tests read `graduation.md` and `convergence.md` by path, so both files keep their names; `package-tests` refuses when HEAD or the tree moves.

## Task DAG

### Wave 1 — checker

**W1-01 finalize-review: check mode and no program swap**  acceptance: 1, 3
- Files: loom-code/scripts/loom_checker/command_handlers/finalize.py, loom-code/scripts/loom_checker/probes.py, loom-code/scripts/loom_checker/reviewers.py, loom-code/scripts/loom_checker.py, loom-code/tests/test_finalize_check_mode.py, loom-code/tests/test_finalize_program_swap.py
- Test: A1 positive: check_mode_valid_input_passes; negative: check_mode_mixed_lens_refused. A3 positive: corrected_command_same_program_passes; negative: failed_program_replaced_refused.
- Risk: agent-decided — `finalize-review --check` shares the existing validation instead of a new command. Stored attestations are not re-judged. Existing finalize tests are preserved.

**W1-02 external_review: check the consent record without launching**  acceptance: 2
- Files: loom-code/scripts/external_review.py, loom-code/tests/test_external_review.py
- Test: A2 positive: check_only_valid_record_reports_ready; negative: check_only_wrong_source_names_field_and_launches_nothing.
- Risk: agent-decided — a flag on the existing runner names the failing field. Consent rules are unchanged; existing tests are preserved.

### Wave 2 — guidance

**W2-01 Reorder closing-review by step**  after: W1-01, W1-02  acceptance: 5, 6, 7, 8, 9
- Files: loom-code/skills/closing-review/**/*.md, loom-code/agents/acceptance-tester.md, loom-code/tests/*.py, tests/*.py, docs/loom/2026-12-22-restructure-closing-review/evidence/rule-map.md
- Test: A5 positive: affected_rows; boundary: doubt_retests. A6 positive: ordinary_path; negative: rare_unread. A7 positive: words; boundary: total. A8 positive: map; negative: uncarried. A9 positive: gates; negative: weakened_gate.
- Risk: agent-decided — write the clause map before editing. `graduation.md` and `convergence.md` keep their names. Text tests move with their rules; none loses coverage.

**W2-02 Reorder the end-of-Build checks and overlap acceptance**  after: W2-01  acceptance: 4, 6, 8
- Files: loom-code/skills/build/SKILL.md, loom-code/skills/build/references/*.md, loom-code/skills/closing-review/references/acceptance.md, loom-code/tests/*.py, docs/loom/2026-12-22-restructure-closing-review/evidence/rule-map.md
- Test: A4 positive: report_after_suite; negative: suite_failure. A6 positive: build_order; negative: recovery_unread. A8 positive: build_map; negative: uncarried.
- Risk: agent-decided — the tester writes outside the worktree while the suite runs, because a moved tree voids the run. No reviewer starts before the suite passes.

### Wave 3 — release

**W3-01 Release 3.112.0**  after: W2-02  acceptance: 10
- Files: loom-code/**/plugin.json, loom-code/package.json, loom-code/README*.md, loom-code/CHANGELOG.md, README.md, loom-code/tests/test_write_plan_station_text.py
- Test: A10 positive: version_sync; boundary: complete_suite.
- Risk: agent-decided — minor version, because station behaviour and a command option change.

**W3-02 Graduate the adversarial programs that caught defects**  after: W3-01  acceptance: 2, 3
- Files: loom-code/tests/test_abuse_failed_program_swap.py, loom-code/tests/test_abuse_probe_support_file.py, loom-code/tests/test_abuse_check_consent_record.py
- Test: A2 positive: existing check_only_valid_record_reports_ready; negative: abuse_check_consent_record. A3 positive: abuse_probe_support_file; negative: abuse_failed_program_swap.
- Risk: agent-decided — the adversary moves its own programs; each failed before its fix. Accepted limit: a check hidden in a support file's assignment is not demanded.

## Simplicity check
- Keep failed programs as one plain path list per content digest, without signature, state or clearing — taken
- Fold `refusal.md` into `fixes.md` and point to `convergence.md` for round rules — declined: a frozen capability test routes refusal.md by name

## Questions asked
① — what — 可以評估是否要同時重構 或是整理敘述結構嗎（使用者提出；回覆提案後確認）
① — consequence — 修正後的驗收範圍：只重驗受影響的條件，其餘沿用上次結果並標明，可以嗎？
① — consequence — 檢查、驗收、審查和 CI 都通過後，我直接合併嗎？

## Risks
1. user-decided — merge without asking again when every check, review, acceptance line and CI passes: 「照建議做，檢查沒問題就合併」 (2026-12-22).
2. user-decided — checker and guidance land as separate commits in one PR; only affected acceptance lines are re-tested after a fix.
3. Reordering can drop a condition silently; the clause map lists every sentence, heading and negative list before editing.
4. A swap rule that is too strict would refuse valid changes; existing finalize tests and past input shapes must still pass.
