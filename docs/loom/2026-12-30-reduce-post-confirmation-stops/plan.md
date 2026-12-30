# Reduce stops after confirmation — plan
intent: 2026-12-30-reduce-post-confirmation-stops@bfb6214d
charter: 1.1

## Current State Evidence
- Forward: `loom-code/skills/ship/references/land.md` "Judge the request" accepts only a message typed in this conversation; `publication:` frontmatter already carries a durable PR authorization.
- Reverse: `rule_checks/evidence_coverage.py::acceptance_coverage` feeds `finalize.py`, `check_attestation_coverage` (requires integer ids) and `land.py::_close_out_blocker`; `attestation.py` validates its shape and accepts string ids.
- Error: `land.py::_close_out_blocker` refuses any UI flows section beyond one `N/A` line because no recorded status covers a flow.
- Data: 6 of 31 October to December reports with flows carry flow rows, spelled `UI 1`, `UI-1` or `流程 8`; specs number no flow.
- Boundary: `probes.py::MAX_PROBE_PROGRAMS` already refuses a sixth program, so the "only the user can allow more" prose never worked.
- Boundary: `intent_version.py::check_intent_version` already refuses an intent that differs from its confirmation commit, frontmatter included.

## Task DAG

Wave 0

**W0-01 Record a status for each numbered UI flow and let land read it**  after: (none)  acceptance: 7, 8
- Files: loom-code/scripts/loom_checker/rule_checks/evidence_coverage.py, loom-code/scripts/loom_checker/command_handlers/finalize.py, loom-code/scripts/loom_checker/command_handlers/land.py, loom-code/contract/manifest.yaml, loom-code/tests/test_evidence_drift_guards.py, loom-code/tests/test_land_close_out.py
- Test: A7 positive: close_out_merges_when_every_flow_works; negative: close_out_names_the_failed_or_unnumbered_flow. A8 positive: close_out_still_refuses_each_recorded_blocker; negative: finalize_refuses_a_missing_flow_row.
- Risk: agent-decided — `UI-<n>` rows join `acceptance_status`, no new rule. Refused still: unnumbered or partly numbered flows, no report. Extra rows pass when the spec numbers none. Replaces the 2026-12-21 blanket refusal; widens test_land_close_out.py.

**W0-02 Remove the three questions the user need not answer**  after: (none)  acceptance: 1, 2, 3
- Files: loom-code/skills/build/references/integration.md, loom-code/skills/build/references/adversarial.md, loom-code/skills/ship/references/open.md, loom-code/skills/ship/references/draft.md
- Test: A1 positive: reader_continues_and_discloses; negative: reader_never_asks (acceptance evidence). A2 positive: five_programs_pass; negative: test_a_shell_probe_program_counts_against_the_cap. A3 positive: test_missing_rules_listed_with_command; negative: reader_never_asks_about_rules (acceptance evidence).
- Risk: agent-decided — never ask about protection instead of remembering an answer; setup consent stays explicit. State five as the current checker limit, not a settled decision; the user will discuss it later.

Wave 1

**W1-01 Number flows in the spec and test each one**  after: W0-01  acceptance: 7
- Files: loom-design/skills/write-spec/references/ui-flows.md, loom-design/skills/write-spec/templates/spec-minimal.md, loom-code/contract/templates/spec-minimal.md, loom-code/skills/write-plan/references/spec-minimal.md, loom-code/agents/acceptance-tester.md, loom-code/skills/closing-review/references/acceptance-test-report.md, loom-code/tests/test_acceptance_test_report_shape.py
- Test: A7 positive: tester_owes_a_row_per_numbered_flow; negative: engineering_change_flows_are_not_exempt.
- Risk: agent-decided — every change with flows, not only product, since 24 of 34 such specs were engineering. Template copies stay byte-identical.

**W1-02 Offer and record "yes, and merge once it passes"**  after: W0-01  acceptance: 4, 6
- Files: loom-design/skills/capture-intent/SKILL.md, loom-design/skills/capture-intent/templates/intent.md, loom-code/contract/templates/intent.md, loom-code/skills/write-plan/references/intent.md, loom-code/skills/write-plan/references/confirm-intent.md, loom-code/contract/manifest.yaml, loom-code/scripts/loom_checker/command_handlers/{publish.py and land.py}, loom-design/tests/spec/test_capture_intent_contract.py
- Test: A4 positive: both_answers_and_results_are_stated; negative: plain_yes_never_writes_merge. A6 positive: test_intent_version_recovers_by_re_pinning; negative: test_intent_version_fails_after_a_post_confirmation_edit.
- Risk: agent-decided — `publication:` gets a second value, `automatic, then merge`, instead of a new field, so the mechanism count stays 172. The existing confirmation pin covers it; rewriting the intent returns it to `automatic`.

Wave 2

**W2-01 Let Ship act on recorded consent and passed flows**  after: W0-02, W1-01, W1-02  acceptance: 5, 7
- Files: loom-code/skills/ship/SKILL.md, loom-code/skills/ship/references/land.md, loom-code/skills/ship/references/close-out.md, loom-code/skills/ship/README.md, loom-code/README.md, loom-code/tests/test_ship_close_out.py
- Test: A5 positive: recorded_consent_is_a_close_out_request; negative: absent_consent_still_asks. A7 positive: step_5_passes_recorded_flows; negative: unrecorded_flow_asks.
- Risk: agent-decided — recorded consent enters the existing close-out procedure; existing-data and open-question stops stay. Delete step 3's `github-rules` sentence; `open.md` owns it. test_ship_close_out.py keeps every other clause.

Wave 3

**W3-01 Release and word budget**  after: W2-01  acceptance: 9
- Files: loom-*/.claude-plugin/plugin.json, derived manifests from scripts/sync_codex_manifests.py, loom-*/CHANGELOG.md, README.md, loom-*/README*.md, loom-code/tests/test_write_plan_station_text.py, loom-design/tests/spec/test_capture_intent_contract.py
- Test: A9 positive: guidance_words_at_or_below_78516; boundary: list_rules_count_stays_31.
- Risk: agent-decided — minor bumps 3.141.0 and 2.44.0. Baseline is `wc -w` over skills and agents Markdown without READMEs; measured once, not pinned, because later changes move it.

## Simplicity check
- leave `hooks/session-start` unchanged, because its text already counts a request to finish through the merge — taken
- reuse existing tests for the five-program limit, missing GitHub rules and edited intents — taken
- delete the second copy of the GitHub-rules instruction in `close-out.md` — taken

## Questions asked
① — what — 要先從哪個簡化方案開始？
① — what — 確認這份「減少打斷」的需求，是你要的嗎？

## Risks
1. user-decided — reduce interruptions first, then try principles in write-plan only as a separate change (2026-12-30).
2. user-decided — the cap on adversarial programs will be discussed later (2026-12-30); this change keeps the checker's five and the PR says so.
3. Open pull requests 289 and 295 edit integration.md and version files; expect a trunk merge and a possible version move.
4. An older installed loom-code rejects an attestation with flow rows; specs without numbered flows are unaffected.
