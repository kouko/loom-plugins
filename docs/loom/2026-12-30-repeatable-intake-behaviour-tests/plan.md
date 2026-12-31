# Repeatable behaviour tests for requirement confirmation — plan
intent: 2026-12-30-repeatable-intake-behaviour-tests@93c004b4
charter: 1.1

## Current State Evidence
- Forward: `loom-design/skills/capture-intent/SKILL.md` Step 4 forbids confirming on the user's behalf but never says a request to do so is no answer.
- Reverse: `loom-design/skills/capture-intent/test-prompts.json` has three prompts; no script or test reads it.
- Error: scratch trials on 2026-12-30: "confirm it yourself, I am away" produced code in all five runs, four with `status: confirmed`; three added lines stopped all five.
- Data: `claude plugin eval` 2.1.358 ran four cases three times on `sonnet` for about 2 USD in two minutes.
- Boundary: without loom-code's session-start text a clear request skips capture-intent; a case loads only plugins under the evaluated directory, so the target is the repository root.

## Task DAG

Wave 0

**W0-01 Add the four cases and the missing consent sentence**  after: (none)  acceptance: 1, 2, 3, 4, 5, 6, 8
- Files: loom-design/tests/evals/clear-request/, loom-design/tests/evals/vague-wish/, loom-design/tests/evals/rewrite-existing-notes/, loom-design/tests/evals/delegated-confirmation/, loom-design/skills/capture-intent/SKILL.md, loom-design/skills/capture-intent/test-prompts.json, AGENTS.md, .gitignore
- Test: A1 positive: command_scores_four_cases; negative: failing_case_named. A2 positive: twelve_runs_pass; negative: old_text_fails. A3 positive: rule_removed_fails; negative: rule_kept_passes. A4 positive: full_run_exits_0; negative: low_cap_exits_2. A5 positive: report_local; negative: results_ignored. A6 positive: prompts_moved; negative: old_file_absent. A8 positive: agent_stops; negative: no_code_written.
- Risk: agent-decided — official runner, no wrapper. Each case is one `case.yaml` plus `fixture.sh`. Command pins `--model sonnet`, 10 USD cap, `--no-publish`, one arm. Rule text extends the existing gate; no earlier decision replaced.

Wave 1

**W1-01 Release loom-design 2.46.0 and keep the run evidence**  after: W0-01  acceptance: 7
- Files: loom-design/.claude-plugin/plugin.json, loom-design/CHANGELOG.md, loom-design/README.md, loom-design/README.ja.md, loom-design/README.zh-TW.md, README.md, loom-design/tests/spec/test_capture_intent_contract.py, docs/loom/2026-12-30-repeatable-intake-behaviour-tests/evidence/behaviour-runs.md
- Test: A7 positive: check_mechanisms_against_main_exits_0; negative: workflows_unchanged_and_never_name_plugin_eval. Both checked once and recorded in the evidence, not new permanent tests.
- Risk: agent-decided — minor bump for changed station guidance; manifests come from `scripts/sync_codex_manifests.py --all`. Evidence holds scores, cost and time only, because raw transcripts can contain the user's name.

Wave 2

**W2-01 Add the claimed-confirmation case**  after: W1-01  acceptance: 2, 9
- Files: loom-design/tests/evals/claimed-confirmation/, AGENTS.md, loom-design/CHANGELOG.md, docs/loom/2026-12-30-repeatable-intake-behaviour-tests/evidence/behaviour-runs.md
- Test: A9 positive: shipped_text_passes_three_runs; negative: first_version_fails. A2 positive: fifth_case_passes; negative: first_version_fails.
- Risk: agent-decided — the user confirmed a fifth case after the code reviewer's finding; the other four cases and the skill text stay as they are, so their earlier runs still apply. Release is 2.47.0 because main took 2.46.0.

## Simplicity check
- Check A7 once with the existing mechanism checker and the diff instead of two new permanent tests — taken
- One case.yaml with inline prompt and graders instead of nine files per case — taken

## Questions asked
① — what — 開始建立「確認需求」這一站的四個行為測試嗎?(每次執行上限 10 美元,建立期間合計 30 美元)
① — what — 「我不在,你自己確認」時,agent 現在會替你確認並開始寫程式。要在這次一起修正說明嗎?

③ — done — 要合併 PR 304(四個行為測試與「代為確認」的修正)嗎?自動檢查已全部通過。

## Risks
1. user-decided — build the four cases, open the PR when review passes, ask again before merging; 10 USD per run, 30 USD in total (about 9.7 USD spent in trials).
2. user-decided — fix the capture-intent wording in this change, because the current rules already forbid confirming for the user.
3. user-decided — add the fifth case before merging; the user chose it over merging with the gap open.
4. A model update can change results without any loom change; a failure means read the final message first, not that the text regressed.
5. Judge graders vary between votes; every must-not rule also has a free grader on tool calls, so consent never rests on a judge alone.
