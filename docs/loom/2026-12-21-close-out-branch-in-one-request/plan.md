# Close out a branch in one request — plan
intent: 2026-12-21-close-out-branch-in-one-request@2b0d0b46
spec: docs/loom/2026-12-21-close-out-branch-in-one-request/spec.md@c492f2a0
charter: 1.1

## Task DAG
The reduced scope replaces waves 1 to 5. Their code, prose and tests are cut
back to what these tasks keep; every other file returns to `origin/main`.

**W6-01 Land gains an additive close-out check; everything else returns to main**  after: none  acceptance: 5, 6
- Files: loom-code/scripts/loom_checker/command_handlers/land.py, loom-code/scripts/loom_checker.py, loom-code/scripts/loom_checker/rules.py, loom-code/tests/test_land_close_out.py, loom-code/tests/test_loom_checker_cli.py
- Test: A5 positive: ordinary_land_ignores_unpassed_verification; negative: ordinary_land_keeps_its_call_sequence. A6 positive: land_close_out_merges_when_recorded_statuses_all_work; negative: land_close_out_refuses_each_recorded_blocker; boundary: land_close_out_refuses_report_without_recorded_status.
- Risk: user-decided — scope reduction; attestation, probes, probe_attribution, reviewers, verification, publish and evidence_coverage, with their tests, are restored from main, and `loom-code/tests/test_land_merge.py` passes unmodified.

**W6-02 Ship runs the chain only for a registered phrase**  after: W6-01  acceptance: 1, 2, 3, 4
- Files: loom-code/skills/ship/references/close-out.md, loom-code/skills/ship/references/land.md, loom-code/skills/ship/references/delivery.md, loom-code/skills/ship/SKILL.md, loom-code/skills/ship/README.md, loom-code/tests/test_ship_close_out.py
- Test: A1 positive: registered_phrase_is_acceptance; negative: unregistered_merge_request_still_asks. A2 positive: absent_or_stale_returns_to_closing_review; negative: no_merge_before_valid. A3 positive: obstacles_are_repaired; boundary: unrepairable_stop_names_step. A4 positive: final_report_lists_each_step; negative: unfinished_step_is_never_complete.
- Risk: agent-decided — rewritten shorter from main's text rather than edited down; existing `loom-code/tests/test_ship_station_text.py` cases stay untouched.

**W6-03 Startup clause and release text match the reduced scope**  after: W6-02  acceptance: 1
- Files: loom-code/hooks/session-start, loom-code/tests/test_session_start_words.py, AGENTS.md, README.md, loom-code/README.md, loom-code/CHANGELOG.md
- Test: A1 positive: startup_names_the_registered_phrase; boundary: existing word-count cap case.
- Risk: agent-decided — release 3.108.0 stays, its CHANGELOG entry is rewritten; the ja and zh-TW READMEs follow.

## Simplicity check
- drop the delivery verification line and read what `open-pr` prints — taken
- drop the startup clause — declined: the always-loaded text otherwise says acceptance must be asked for, which is the behaviour the maintainer reported
- fold the close-out procedure into land.md — declined: land.md is read after checks pass, too late to order verification first

## Questions asked
① — what — 現在 loom 在合併前一定會停一次，給你看驗收報告並等你說接受。你要這一步變成怎樣？
① — what — 你說「收掉這個 branch」時，如果這個變更的審查或驗收還沒跑、或結果已經對不上目前的程式，你要怎麼處理？
① — what — 收尾途中遇到障礙（CI 失敗、和 main 衝突、版號被別的 PR 用掉）時，你要怎麼處理？
① — what — 「收掉這個 branch」要適用在哪些 branch？
① — consequence — 沒有需求文件的 branch 要一次做完、分兩個變更先做最小版、還是不做？
① — what — 重述後的需求與後果是否正確？
③ — consequence — Codex 第 3 輪判「需要修改」… 接下來怎麼走？（使用者選：A 開新一輪；確認改寫後的需求：對）
③ — consequence — 第三輪審查未收斂後，要出現在的版本還是縮小範圍？（使用者選：改縮小版）
① — what — 縮小後的 6 條驗收與限制這樣對嗎？（使用者答：對）

## Risks
1. Every Acceptance line is behavioural: text pins prove wording only; acceptance testing proves a fresh agent follows it.
2. user-decided — second-vendor selection-confirmed: codex
3. agent-decided — episode continuity: the changed obligations are the removed Acceptance 7, the registered-phrase rule and "ordinary land unchanged". Earlier evidence for the removed code is replaced; the startup and chain-order evidence is re-tested because its text is rewritten.
4. agent-decided — the adversarial program on the delivery input is removed with the behaviour it probed, and a new adversary run covers the reduced change; the earlier change's program that was edited returns to main.
5. Nothing has run end to end against GitHub; the PR and the report say so.
