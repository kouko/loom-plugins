# Close out by intent, without setup — plan
intent: 2026-12-22-close-out-by-intent-without-setup@8f032892
spec: docs/loom/2026-12-22-close-out-by-intent-without-setup/spec.md@df4e0a41
charter: 1.1

## Task DAG

**W1-01 Land's refusal text states what it checked**  after: none  acceptance: 6
- Files: loom-code/scripts/loom_checker/command_handlers/land.py, loom-code/scripts/loom_checker.py, loom-code/tests/test_land_close_out.py
- Test: A6 positive: wrapped_na_reason_is_not_called_a_flow; negative: existing test_land_close_out_refuses_each_recorded_blocker flow cases still refuse.
- Risk: REQ-6 — text only, no decision changes; the message keeps the prefix `the spec defines a UI flow`, which the committed adversarial program pins and nobody may edit.

**W1-02 Ship judges intent**  after: W1-01  acceptance: 1, 2, 3, 4, 5, 6
- Files: loom-code/skills/ship/references/land.md, loom-code/skills/ship/references/close-out.md, loom-code/skills/ship/SKILL.md, loom-code/skills/ship/README.md, loom-code/tests/test_ship_close_out.py
- Test: A1 positive: request_is_judged_by_intent; negative: no_registration_wording_remains. A2 positive: uncheckable_condition_does_not_merge; boundary: two_readings_ask_once. A3 positive: only_the_users_own_words; negative: relayed_text_is_not_intent. A4 positive: question_names_everything_open; boundary: clarifying_yes_keeps_the_gate. A5 positive: kept_worktree_reports_observed_remote; negative: unconfirmed_remote_is_said. A6 positive: conflict_goes_to_build; negative: sync_trunk_is_not_a_conflict_repair.
- Risk: REQ-1 to REQ-6 — narrows and widens `loom-code/tests/test_ship_close_out.py`: registered-phrase pins are replaced, chain order, refusal classes and completion pins stay.

**W1-03 Startup and release text say the same**  after: W1-02  acceptance: 1
- Files: loom-code/hooks/session-start, loom-code/tests/test_session_start_words.py, AGENTS.md, README.md, loom-code/README.md, loom-code/CHANGELOG.md, loom-code/tests/test_write_plan_station_text.py
- Test: A1 positive: startup_names_the_merge_request; boundary: existing word-count cap case.
- Risk: REQ-1 — release 3.109.0 follows the version rule; ja and zh-TW READMEs and the derived manifests move with it.

## Simplicity check
- list trigger phrases in the skill — declined: the maintainer chose intent over keywords
- drop the startup clause — declined: the always-loaded text would otherwise say acceptance must always be asked for
- change land's decisions — declined: the maintainer fixed them; only its text is inaccurate

## Questions asked
① — what — 不用改任何設定，把收尾寫進 loom skill，這樣改對嗎？（使用者答：對，但是希望不是用關鍵字，而是讓 agent 判斷意圖）
① — consequence — 「合併吧」，但還沒看過結果，要不要算收尾？（使用者答：對，算）
① — what — 收尾本來就會檢查的條件（例如「檢查沒問題就合併」），要直接收尾嗎？（使用者答：改吧；合併就是依照 loom 原本的標準跟流程，沒有要跳過既定步驟的意思）

## Risks
1. Acceptance 1 to 5 are behavioural: text pins prove wording only; acceptance testing proves that a fresh agent follows it.
2. user-decided — this change's own merge: 「如果檢查沒問題就合併吧」 (2026-12-22). Stop and ask when any check, review or Acceptance line does not pass.
3. agent-decided — no outside reviewer: the notice was given and the maintainer has not opted in.
4. The complete chain has not run against GitHub; this change's own close-out is its first real run.
