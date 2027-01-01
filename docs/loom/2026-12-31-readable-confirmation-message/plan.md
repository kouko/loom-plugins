# Confirmation message: five-item summary first — plan
intent: 2026-12-31-readable-confirmation-message@02383b71
charter: 1.1

## Current State Evidence
- Forward: `loom-design/skills/capture-intent/references/confirmation-ready-template.md` orders purpose, before/after, flow, files, done-when, then doors; it asks for no cause, assumption or rejected solution.
- Reverse: `loom-code/skills/write-plan/references/confirm-intent.md` item 1 repeats that order for code-only installs; `test_capture_intent_contract.py` and `test_simplified_station_text.py` pin it.
- Error: three trial messages of 2026-12-31 ran 420 to 580 English words, some placing consequences after the file list.
- Data: `claude plugin eval` costs about 0.15 USD per `sonnet` run; five existing cases have `loom-design/tests/evals/*/case.yaml`.
- Boundary: ship's `result-message.md` was aligned with this format earlier; the intent leaves it out of scope. Decision #282 (full flow, file list) is kept; #278's section order is replaced.

## Task DAG

Wave 0

**W0-01 Prepare three comparison requests and record the current format's results**  after: (none)  acceptance: 8, 9
- Files: loom-design/tests/evals/clear-request/fixture.sh, loom-design/tests/evals/rewrite-existing-notes/fixture.sh, docs/loom/2026-12-31-readable-confirmation-message/evidence/
- Test: A8 positive: planted_consequences_counted_per_run; negative: missing_consequence_not_counted. A9 positive: blind_reader_answers_scored; negative: wrong_answer_not_scored.
- Risk: agent-decided — requests, planted facts and answer keys are committed before the new text exists, so the key cannot be fitted to it. No transcripts are committed.

Wave 1

**W1-01 Rewrite the message format in both plugins**  after: W0-01  acceptance: 1, 2, 3, 4, 5, 6, 7, 11
- Files: loom-design/skills/capture-intent/references/confirmation-ready-template.md, loom-design/skills/capture-intent/SKILL.md, loom-code/skills/write-plan/SKILL.md, loom-code/skills/write-plan/references/confirm-intent.md, loom-code/skills/write-plan/references/confirmation-message.md, loom-design/tests/spec/test_capture_intent_contract.py, loom-code/tests/test_simplified_station_text.py
- Test: A1 positive: new_order; negative: old_order. A2 positive: run_example; negative: none. A3 positive: run_alternative; negative: none. A4 positive: doors_before_files; negative: after. A5 positive: flow_kept; negative: removed. A6 positive: details_once; negative: repeated. A7 positive: both_plugins; negative: one. A11 positive: words_2339; negative: more.
- Risk: agent-decided — rewrites the two order tests, preserving their flow, file and marker checks. Each plugin keeps its own copy because they install separately. Text is cut elsewhere in the two references to pay for new rules.

Wave 2

**W2-01 Compare old and new, and check the format in two existing cases**  after: W1-01  acceptance: 8, 9, 10
- Files: loom-design/tests/evals/clear-request/case.yaml, loom-design/tests/evals/rewrite-existing-notes/case.yaml, docs/loom/2026-12-31-readable-confirmation-message/evidence/
- Test: A8 positive: new_total_at_least_old; negative: longer_average_rejected. A9 positive: new_reader_score_at_least_old; negative: lower_score_rejected. A10 positive: fifteen_runs_pass; negative: old_format_fails_new_grader.
- Risk: agent-decided — not reaching the target allows one revision and one more comparison; after that the text is not adopted and only the record ships.

Wave 3

**W3-01 Release loom-design 2.49.0 and loom-code 3.152.0**  after: W2-01  acceptance: 7
- Files: loom-design/.claude-plugin/plugin.json, loom-design/CHANGELOG.md, loom-code/.claude-plugin/plugin.json, loom-code/CHANGELOG.md, README.md, loom-design/tests/spec/test_capture_intent_contract.py, loom-code/tests/test_write_plan_station_text.py
- Test: A7 positive: release_metadata_synchronized; negative: stale_version_fails.
- Risk: agent-decided — minor bumps for changed station guidance; other manifests come from `scripts/sync_codex_manifests.py --all`, and the plugin READMEs change in the same commit.

## Simplicity check
- Reuse two existing cases as comparison requests and write one new one — taken
- Pin only the new order, not each new rule's wording — taken
- State loom-design's order only in the template and point to it from SKILL.md — taken

## Questions asked
① — what — 照上一版需求，加入這四種寫法後開始改嗎？包含接受三項影響，測試費用上限 10 美元。
① — what — 確認訊息裡什麼時候要列出未採用的解決方案和原因？
During Build — what — raise the paid test cap from 10 to 15 USD?
During Build — what — after the second comparison missed a requirement: correct and compare once more, or not adopt?
During Build — what — 最後一次比較有一項沒達標，要照原訂不採用新格式，還是仍然採用？

## Risks
1. user-decided — add the four writing techniques, open the PR when review passes, ask again before merging; paid runs capped at 10 USD in total.
2. user-decided — rejected solutions appear only when choosing one would change what the user gets, because always listing them invites padding.
3. user-decided — the message for accepting finished work keeps its current format for now.
4. Two rounds of three runs per request are a small sample; the evidence reports totals per request and does not claim statistical significance.
5. user-decided — the test cap in the intent's Constraints no longer applies: raised to 15 USD, then removed the same day (「不用在乎費用」).
6. More content and no more words pull against each other; when over the limit, keep assumptions and drop examples and exclusions first, as told to the user.
7. user-decided — one more correction and comparison after the second one missed; adopt only if every requirement was met.
8. user-decided — adopt although the last comparison passed 12 of 15 behaviour runs (Acceptance 10 not met); the PR says so.
9. Acceptance testing found missing parts after that choice; two fix rounds followed, and the user decides at merge on every row still failing.
