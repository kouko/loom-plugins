# Close out a branch in one request — plan
intent: 2026-12-21-close-out-branch-in-one-request@14f13fc4
spec: docs/loom/2026-12-21-close-out-branch-in-one-request/spec.md@cda96f28
charter: 1.1

## Task DAG
One wave. W1-01 changes the rule that owns merge consent; W1-02 and W1-03
state the same rule's consequences elsewhere, so they follow it.

**W1-01 Close-out request counts as merge acceptance in the land procedure**  after: none  acceptance: 1, 5
- Files: loom-code/skills/ship/references/land.md, loom-code/skills/ship/SKILL.md, loom-code/tests/test_ship_close_out.py
- Test: A1 positive: land_treats_close_out_request_as_acceptance; negative: land_rejects_non_maintainer_text_as_request. A5 positive: land_asks_when_no_close_out_request; negative: pr_opening_alone_is_not_acceptance.
- Risk: agent-decided — rewrites the always-ask sentence per REQ-1 and REQ-5; existing `loom-code/tests/test_ship_station_text.py` cases stay untouched and must still pass; the entry's wait-for-acceptance line is amended to match, with no second copy of the rule.

**W1-02 Close-out procedure: verification first, repair obstacles, final report**  after: W1-01  acceptance: 2, 3, 4
- Files: loom-code/skills/ship/references/close-out.md, loom-code/skills/ship/SKILL.md, loom-code/tests/test_ship_close_out.py, docs/loom/evidence/mechanisms.yaml, loom-code/CHANGELOG.md
- Test: A2 positive: close_out_runs_missing_verification_first; negative: close_out_blocks_merge_on_unpassed_line. A3 positive: close_out_repairs_ci_conflict_version; boundary: close_out_names_remaining_stops. A4 positive: close_out_reports_each_step; negative: close_out_never_reports_unfinished_as_done.
- Risk: agent-decided — new procedure file, one routing row, a description trigger; the REQ-2 block is a marked gate registered in the mechanism inventory with its regression eval and a budget-exception line unless a retired mechanism offsets it.

**W1-03 Startup guidance names the close-out request at the final decision point**  after: W1-01  acceptance: 1
- Files: loom-code/hooks/session-start, loom-code/tests/test_session_start_words.py
- Test: A1 positive: startup_states_close_out_is_acceptance; boundary: existing word-count cap case.
- Risk: agent-decided — one clause on the final decision-point line, read through the hook's output; preserves existing `loom-code/tests/test_session_start_words.py` decision-point cases; the sentence exists only in this hook.

**W2-01 Delivery observation reports verification; the probe that caught its absence graduates**  after: W1-02  acceptance: 2
- Files: loom-code/scripts/loom_checker/command_handlers/publish.py, loom-code/tests/test_delivery.py, loom-code/tests/test_adversarial_close_out_gate_verification_input.py
- Test: A2 positive: matching_attestation_reads_valid; negative: delivery_unattested_published_reports_verification.
- Risk: agent-decided — the gate's input did not exist; the observation gains an evidence key only, and existing `loom-code/tests/test_delivery.py` state and completeness cases are preserved.

**W3-01 Land refuses a close-out merge that verification has not passed**  after: W2-01  acceptance: 2
- Files: loom-code/scripts/loom_checker/command_handlers/land.py, loom-code/tests/test_land_close_out.py, loom-code/skills/ship/references/close-out.md, loom-code/skills/ship/references/land.md
- Test: A2 positive: land_close_out_merges_when_verified_and_all_works; negative: land_close_out_refuses_unpassed_row_or_stale_attestation.
- Risk: user-decided — replaces the prose gate per the spec's REQ-2 enforcement line; land without the close-out mode keeps its existing `loom-code/tests/test_land*.py` behaviour unchanged.

**W4-01 Land's close-out mode reads recorded Acceptance statuses, not the report's Markdown**  after: W3-01  acceptance: 6
- Files: loom-code/scripts/loom_checker/command_handlers/land.py, loom-code/scripts/loom_checker/rule_checks/evidence_coverage.py, loom-code/tests/test_land_close_out.py, loom-code/tests/test_adversarial_close_out_verdict_table_shapes.py
- Test: A6 positive: land_close_out_merges_when_recorded_statuses_all_work; negative: land_close_out_refuses_recorded_non_works_status; boundary: land_close_out_refuses_spec_with_ui_flow.
- Risk: user-decided — REQ-6 after the second reconfirmation; removes the report reader and its adversarial program (its findings no longer apply); `_report_rows` and `acceptance_coverage` keep `loom-code/tests/test_evidence_drift_guards.py` and `test_selection_finalize.py` cases.

**W4-02 Remove the not-required attestation field; a report-less close-out asks once**  after: W4-01  acceptance: 6
- Files: loom-code/scripts/loom_checker/command_handlers/finalize.py, loom-code/scripts/loom_checker/attestation.py, loom-code/contract/manifest.yaml, loom-code/contract/templates/attestation.json, loom-code/tests/test_land_close_out.py, loom-code/skills/ship/references/close-out.md
- Test: A6 positive: land_close_out_merges_with_recorded_skip_and_no_report; negative: land_close_out_refuses_report_absent_without_skip; boundary: land_close_out_merges_narrow_change_auto_skip.
- Risk: user-decided — third reconfirmation drops the field; the contract, template, finalize and attestation return to their main state, the mechanism entry and budget exception go, and existing `loom-code/tests/test_attestation*.py` and `test_selection_finalize.py` cases are preserved.

**W5-01 Land identifies the change and who may accept from the candidate commit's committed delta**  after: W4-02  acceptance: 7
- Files: loom-code/scripts/loom_checker/command_handlers/land.py, loom-code/scripts/loom_checker/reviewers.py, loom-code/tests/test_land_merge.py, loom-code/tests/test_land_close_out.py, loom-code/CHANGELOG.md
- Test: A7 positive: head_moved_after_acceptance_read_is_refused; negative: checkout_switched_during_identification_cannot_authorize.
- Risk: agent-decided — REQ-7 after the fourth reconfirmation; land passes a committed trunk base and the candidate commit to `identify_change` and `verification_status`, keeping the no-trunk refusal and the movement guard; existing `loom-code/tests/test_land*.py` and `test_verification_status.py` cases are preserved.

**W5-03 Attestation validation and probe counting read only the candidate commit**  after: W5-01  acceptance: 7
- Files: loom-code/scripts/loom_checker/verification.py, loom-code/scripts/loom_checker/attestation.py, loom-code/scripts/loom_checker/reviewers.py, loom-code/scripts/loom_checker/probes.py, loom-code/scripts/loom_checker/probe_attribution.py, loom-code/tests/test_land_close_out.py, loom-code/tests/test_probe_attribution.py, loom-code/CHANGELOG.md
- Test: A7 positive: prerequisite_validation_reads_the_supplied_fork; negative: land_close_out_verification_ignores_checkout_on_unrelated_history.
- Risk: agent-decided — REQ-7's design line; with land's fork, validation never reads the checkout, and an unreadable delta or undecidable suite membership fails it; callers without a fork keep their behaviour and existing `loom-code/tests/test_probe*.py` and `test_selection_finalize.py` cases.

**W5-02 The return to the trunk is confirmed by the executor, never by land's output**  after: W5-01  acceptance: 4
- Files: loom-code/skills/ship/references/close-out.md, loom-code/skills/ship/references/delivery.md, loom-code/hooks/session-start, loom-code/tests/test_ship_close_out.py, loom-code/tests/test_session_start_words.py, loom-code/CHANGELOG.md
- Test: A4 positive: close_out_reports_each_step; negative: close_out_never_reports_unfinished_as_done.
- Risk: agent-decided — REQ-4 after the fourth reconfirmation; session-start is a pinned word-budget surface, so any clause it needs stays within the budget and its existing cases.

## Simplicity check
- fold W1-02 into the land, CI and delivery procedures, removing the new procedure file, its routing row and test module — declined: spreads one capability over three files that each carry a rule not their own, and the land procedure is read after checks pass, too late to order verification first
- put W1-01's cases in the close-out test module instead of the ship station text module — taken
- drop W1-03 or merge it into W1-01 — declined: the spec's design decision requires the startup clause, and merging makes one five-file task across two test modules

## Questions asked
① — what — 現在 loom 在合併前一定會停一次，給你看驗收報告並等你說接受。你要這一步變成怎樣？
① — what — 你說「收掉這個 branch」時，如果這個變更的審查或驗收還沒跑、或結果已經對不上目前的程式，你要怎麼處理？
① — what — 收尾途中遇到障礙（CI 失敗、和 main 衝突、版號被別的 PR 用掉）時，你要怎麼處理？
① — what — 「收掉這個 branch」要適用在哪些 branch？
① — consequence — 沒有需求文件的 branch 要一次做完、分兩個變更先做最小版、還是不做？
① — what — 重述後的需求與後果是否正確？
③ — consequence — Codex 第 3 輪判「需要修改」… 接下來怎麼走？（使用者選：A 開新一輪；確認改寫後的需求：對）

## Risks
1. Every Acceptance line is behavioural: text pins prove the wording, while acceptance testing and the adversary's temptation attempts prove a fresh agent follows it.
2. agent-decided — release loom-code 3.108.0 (minor: station guidance) at Build's last fix round, before finalize-review: plugin.json source of truth, manifest sync script, CHANGELOG entry, pin test rewrite.
3. agent-decided — the same release round updates version strings in the three plugin READMEs and the root README, and the decision-point line in `AGENTS.md`.
4. User-decided choices are recorded in the intent's Constraints and the spec's Design decision; the agent-decided stops before merge are the spec's Timing and Strictness decisions.
5. Other texts that state the final acceptance stop (ship README, the loom-code router, write-plan's confirm-intent reference, loom-design's intake and spec stations) are read in W1-01 and edited only where they contradict the close-out rule.
6. user-decided — second-vendor selection-confirmed: codex
