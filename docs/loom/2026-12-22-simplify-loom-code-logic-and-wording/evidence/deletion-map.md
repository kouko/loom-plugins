# Deletion map

Every rule or passage deleted by this change, what still carries it, and how that was verified. Rows come from each task's implementer.

`ref/` = `loom-code/skills/write-plan/references/`; `A` = `loom-code/skills/build/references/adversarial.md`; `PE` = `loom-code/skills/closing-review/references/probe-evidence.md`.

## W1-01 plugin guides and station copies

Links from historical `docs/loom` records to the four deleted root guides are left as history and resolve only at earlier commits.

| What was deleted | Carrier | How it was verified |
|---|---|---|
| Root `dispatch-profile.md`, `opencode-tools.md` | Station copies in `loom-code/skills/{write-plan,build,closing-review}/references/` | `diff` before deletion: only the plugin-root location sentence differed; `test_station_copies_and_distinct_procedures`, `test_packaged_station_reference_resolves_after_isolated_install` |
| Root `antigravity-tools.md`, except the next two rows | Same station copies | `diff` before deletion; `test_each_station_points_to_the_reference_and_link_resolves` |
| Its "Second vendor" section | `write-plan/references/second-vendor.md` (Second vendor) and `closing-review/references/reviewer-dispatch.md` | `test_dispatch_preserves_antigravity_second_vendor_stop` now compares these two directly; flipping "never silently drops" made it fail, restoring made it pass |
| Its pointer saying the second-vendor reference owns question-tool use | `second-vendor.md`, `ask` section | Read |
| `cli-results.md`: JSON fields, exits, advice and authority rules | `contract --help`, `reviewer-count --help`, `checked_readonly.py` (`HELP`, `_validate`, `main`), `loom-code/README.md` "The checker" | Ran both helps and read the script; `test_checked_readonly.py` and `test_preparation_json.py` cover the branches; both ran and passed |
| `cli-results.md`: no default reviewer count, retry or text fallback | `reviewer-dispatch.md`, opening paragraphs | Read |
| `cli-results.md`: observe before repeating an ambiguous remote write | `open-pr --help`, `land --help` ("do not blindly repeat a write") | Ran both |
| `cli-results.md`: preserved hook, CI and cleanup protocols | `loom-code/README.md` "The checker" and the shared `--help` footer | Ran `test_hooks_json.py`, `test_pr_floor.py`, `test_land_cleanup.py` |
| `cli-results.md`: command-to-test map | None; it is a maintainer index, not a rule | n/a |
| "otherwise omit `task_evidence`" | Replaced in `dispatch-profile.md`, Task classification | Resolver run above |
| "a partial profile is never claimed"; "cannot be applied atomically" | "Never set `Model` alone" in both guides; `dispatch-profile.md`, Apply the result ("never reconstruct a partial pair") | Read |
| OpenCode: "An agent with no model set inherits the session model" | `loom-code/README.md`, OpenCode ("on the session's model") | Read |
| "Hooks" sections, both guides | `loom-code/README.md`, Antigravity and OpenCode install sections. "Stations do not invoke hooks" has no separate carrier; it describes behaviour | Read |

## W1-02 closing-review

| What was deleted | Carrier | How it was verified |
|---|---|---|
| Runner table and command forms | `skills/build/references/adversarial.md` "Probe evidence"; `probe_results.py` `*_accepts`; `attestation.py:86` | `test_listed_runner_without_output_flag_or_extra_file_refused` covers all 13 runners, including the unittest, nextest and minitest refusals the survey had not run; `test_nextest_no_tests_not_fail_refused` |
| Pytest form, deselected and no-summary refusals | `finalize.py` `_pytest_summary_failure`; `probes.py` `direct_pytest_style_failure` | Survey executions; bare-python case in the demo above |
| Runner-variable and `env -i` details | `probe_results.py` `_env_split`, `_env_accepts`; the `env` cases stay in `probe-evidence.md` | Ran `adversarial_route`: `env -i` before a `.py` or `.sh` artifact is `not-executed`; before a runner or direct execution of another artifact it is `reviewer` |
| No reuse for other languages with an unknown collector | `finalize.py` `_finalize` (collection check) | Executed: a reused `.java` artifact was refused |
| Collection errors and non-membership refuse the artifact | Same | `test_native_result_bound_to_reviewer_run_and_retained_after_bundle_removal` |
| Skip rule: repeated default and narrow-change sentences | `skills/closing-review/SKILL.md` §1, remaining text | `test_simplified_station_text.py`, `test_adversary_protocol.py`, `test_legacy_contract_removed.py` |
| Research pointer: no artifact edits, adequate evidence needs no study | `skills/engineering-research/SKILL.md:43,58` and "Return to the owning task" | Read; **W2-02 must keep "edits no reviewed artifact"** |
| §5: Build commits programs | `skills/build/references/integration.md:15-17`, `adversarial.md:45-48` | Read |
| Reviewer-count field validation | `checked_readonly.py` `_validate` | Executed: zero, missing, blocked and other-id refused; `error` is accepted, so the exit-0 condition stays |
| Advice after an accepted count | `cli_advice.py` `suggested_next` | Executed: `None` on `passed` |
| Floor of two when the delta is unreadable | `reviewers.py:531` | `test_reviewer_floor_fails_closed_when_branch_base_is_unknown` |
| Mismatch reported as `stale` | `finalize-review` recomputes the floor; publication validation | `test_loom_attestation.py:294,301,463` refuse one verdict under a floor of two; `test_content_failure_is_stale_with_reason` shows a validation failure reported as `stale` |
| Acceptance: rechecks, metadata classes, where verdicts live | `attestation.py` `check_attestation_evidence`; `contract/manifest.yaml` | `test_loom_attestation.py` |
| Memory-lesson rationale | `convergence.md`, last paragraph | `test_adversarial_ship_memory_timing.py`, `test_review_convergence_contract.py` |
| Graduation: why the rule exists | Rationale only. The two closed cases and "read which is which from Build's hand-off" are kept; earlier cuts dropped both. The base's `build/SKILL.md` §4 asked only for path and command, so it now also names the observed result | `test_graduation_named_repository_test_is_spared`; `test_station_rule_in_its_owner[graduation]` pins the deletion order and both cases |
| No-program reason rules | `probes.py` `missing_adversarial_execution` | `test_a_no_program_outcome_needs_a_reason_and_no_program` |
| Unusable-report list: pasted evidence, re-run reasons, unlisted decisions | `acceptance-test-report.md` lines 10-60 | Read; `test_acceptance_test_report_shape.py` |
| `lenses.md` tests row: probe exclusion | "Severity and verdict" section, lines 35-42 | Read |
| Digest formula, schema version, `run_id` source | `xcresult.py:16-33` | `test_xcresult_evidence.py` |
| SHA form and content binding | `xcresult.py:91-108` | Same test: symbolic, wrong-build and wrong-run cases |
| Text confirmation: content and duration rules | `finalize.py` `_runner_evidence`, `_without_durations` | `test_other_content_or_partial_line_quote_refused`, `test_quote_ignores_durations_but_not_counts` |
| Native CLI-initiation notes | `native-confirmations.md:13-14` | Read |
| Tester: template recap and two traps | `acceptance-test-report.md:8-17`; tester steps 3 and 6 | Read; `test_acceptance_test_report_shape.py`, `test_probes_language_policy.py` |

## W1-03 write-plan

| what was deleted | carrier | how it was verified |
|---|---|---|
| Host prefix table and repeated root explanations | `SKILL.md:29-31` | `test_loom_runtime_skill_commands.py` |
| Repeated skip rules, "narrow-change simplification belongs to finalization" | `SKILL.md:55-62` | `test_legacy_contract_removed.py`, `test_write_plan_station_text.py` |
| "Step 0b" number | `SKILL.md`, "Codex only: installed hook check" | grep: no "0b" left in the skill |
| Confirm the checker lists `push.contextual-body` | `ref/codex-first-contact.md`, trust gate step 1 | read; gate has no diff |
| No scaffold, copied checker, probe remote or ledger (previously stated in write-plan/SKILL.md:122-123) | `ref/codex-first-contact.md:3-5`, all four items; an earlier cut kept only scaffold and copy | read against the base |
| Two-hook list, manifest selection, variable name | `hooks/hooks-codex.json` | read; it defines three hooks, so "two" was wrong |
| Push hook activation and validation description | none needed: descriptive, no agent instruction | read |
| "Every other command is blocked" | false; replaced by the last paragraph of `ref/codex-first-contact.md` | hook run, three commands |
| Intake exit detail, list of rules checked, `needs-design: no` note | `SKILL.md:214-218`; `intake --help`; `cmd_intake` | ran no plan (0), bad station (2), open intent (1, stops early), missing spec (1), unconfirmed product spec (1) |
| The earlier `plan` run in the task-field bullet | `SKILL.md`, "Then run both commands before committing the plan": the final `plan` and `intake` pair is kept, because intake skips the field caps while a dated plan skip remains and exits 0 without a plan | Ran both on a plan with an empty Simplicity check: `plan` 1 and intake 1; with a dated plan skip, `plan` 1 and intake 0; with no plan, `plan` 2 and intake 0 |
| What the second run inspects | `intake.test-case-pair` in `cmd_intake`; `SKILL.md` keeps "the earlier intake pass cannot substitute" | ran intake with no plan (0) and with a broken plan (1) |
| Research is optional, small version checks, routine lookups | "consider" in `SKILL.md`, "Forks you decided yourself"; `engineering-research/SKILL.md` description and step 3 | read |
| Research: reference the retained record | `loom-code:engineering-research`, "Return to the owning task" | read in the `apply.py` draft; W2-02 must keep "actual saved record path" |
| Check decisions first; ask only on a material difference; disclose agent-decided consequences | `ref/one-way-door.md:4-11, 58-59`; the material-difference condition also stays in `ref/confirm-intent.md` item 2 | read; `test_one_way_door_question_rule.py` |
| Rationale for the question list | none needed: rationale only | read |
| Carried-details repetitions | `ref/confirm-intent.md`, "Keep a carried-details list" | read against the old text, clause by clause |
| Evidence format, UI-flow formats, one line per decision | `ref/spec-minimal.md`, matching sections | read |
| Do not show internal spec sections | `ref/self-written-spec.md` product gate ("nothing from `## Design decision` down, ever"); for every kind, the "not shown" marks in `ref/spec-minimal.md` | Read; `test_probe_spec_exists_product_gate.py` |
| Only a required spec gets a pre-build review | `ref/self-written-spec.md`, paragraph after the bullets | read |
| Do not record a proposal the user did not agree to | `ref/confirm-intent.md` list rule; `loom-design` `capture-intent/SKILL.md:277-282` | read both |
| Second statement of "do not reclassify risk"; policy ownership notes | `ref/second-vendor.md:71-73` | `test_write_plan_second_vendor.py` |
| Notice sample block, "no second column" | `ref/second-vendor.md`, "Render each initial suggest notice" ("exactly one", "exactly two" kept) | read; `test_write_plan_second_vendor.py` |

## W2-01 build

| What was deleted | Carrier | How it was verified |
|---|---|---|
| How to add or remove a recipe | `AGENTS.md:49-50`. "Row back to `none`" is carried by the check that every artifact type has a row. | Read; `test_adversary_routing.py` performs both the add and the remove, passes |
| Repeats of "first part commits no new program", "a survived attack is still reported" and "earns no new program" | `A`, "Two parts" and "How many cases" | Compared with the base text |
| Repeat of red-only commits | `A`, "Two parts", 2nd paragraph | Compared with the base text |
| "Nothing here asks for a number of cases", "the count is a ceiling" | `A`, "there is no minimum", "at most five" | `test_protocol_states_the_ceiling_and_no_floor` |
| List of files that must not state a count | `A:56` | `test_no_second_statement_of_the_case_count_in_runtime_prose` |
| Prerequisite exclusion: valid attestation, committed before the intent, same path, blob and mode; copy, change, revert or bad evidence gives no exclusion | `probe_attribution.py::prerequisite_probe_programs`; one summary sentence at `A:74` | `test_unproven_or_changed_prerequisites_stay_counted` (8 cases) |
| Unchanged merge keeps identity; a supplied prerequisite counts; reviewers, skips and old evidence unchanged | Same function, plus `probes.py::check_adversarial_proportionate` | `test_inherited_five_are_excluded_without_changing_scope_or_evidence` |
| Exclusion needs a recorded passing execution | `prerequisite_probe_programs` (`result == "pass"`) | One-time probe: a failed or missing execution stays counted |
| Moves and renames unchanged | `probes.py::graduated_probe_programs` | One-time probe: a renamed prerequisite is counted |
| Full package testing keeps its scope under attribution | No code path: attribution is called only from `graduated_probe_programs` | `test_inherited_five_are_excluded_without_changing_scope_or_evidence` asserts that no step is auto-skipped |
| Repeated reason for running the unchanged probe in a copy | `A`, "a copy of its logic proves nothing about it" | Read |
| "The updated probe must turn RED" on the restore mutation | `A`, "Each mutation must turn the probe RED" | `test_moved_rules_stated_once_in_standard_only` (sentence pinned) |
| "An uncommitted update takes the edit-tool route" | `A`: edit tool in the working tree, or commit first and use a copy | Read |
| Swift: `source_to_test`, even when collection is known | `PE`, reused Swift paragraph, `loom-code/agents/reviewer.md` | Read; `test_reused_swift_requires_bound_suite_and_passing_test` |
| Swift: reviewer inspects source and build membership; the checker does not prove membership | `PE`, reused Swift paragraph | `test_reused_swift_requires_bound_suite_and_passing_test` |
| Swift: what the quote must show; a zero-test summary does not override it | `PE`, reused Swift paragraph | Read |
| `adversary.md`: attack report contents, naming an existing test, no-program outcome | `A`, "Two parts" and "How many cases", which the agent must read first | Read |
| `adversary.md`: report opens with three counts | Its return block, `attack_points` | `test_agent_return_block_carries_the_three_counts` |
| `adversary.md`: Build fixes the product afterwards | `build/SKILL.md` §3; `adversary.md` Role | Read |
| `build/SKILL.md`: second and third "full flow" statements, attestation wording | `build/SKILL.md:54-61`, "finalization decides that", same wording as write-plan | `test_each_station_keeps_the_plain_words_skip_rule` |

## W2-02 ship and support skills

| What was deleted | Carrier | How it was verified |
|---|---|---|
| ship one-way-door: when to ask, the four gates, consequence form, after-decision rules | `write-plan/references/one-way-door.md:3-11, 39-87` | No diff since the intent commit (`git diff --stat 564196e6a HEAD`) |
| open.md: malformed body refused, heading named | `rule_checks/publish.py` `validate_contextual_pr_body` | `test_bad_body_without_attestation_refused_before_push_naming_heading`; `test_contextual_body_gate_names_the_missing_heading`; `..._names_duplicated_out_of_order_and_empty_headings`; `test_probe_publish_refuses_the_same_naked_body` |
| open.md: wrong `Verification status:` line refused, line to carry named | `validate_stated_status`; `draft.md:46-49` | `test_misstated_status_refused_before_network`; `test_stated_status_must_equal_the_computed_status` |
| open.md: missing no-program line refused, line named | `validate_disclosed_outcome`; `draft.md:50-52` | `test_undisclosed_no_program_outcome_refused_naming_the_line`; `test_no_program_outcome_disclosed_whatever_the_status` (both cases); `..._outside_verification_refused` |
| open.md: uncommitted attestation refused | `command_handlers/publish.py` `_cmd_publish_trusted` ("commit it, then run open-pr again") | `test_uncommitted_attestation_refused_before_network` |
| open.md: how the change is identified, and refusal when it is not | Same function ("name the branch `<type>/<change-id>` or commit its intent") | `test_unidentified_change_refused_before_network` |
| open.md: status computed locally and printed | `draft.md:46`; `_cmd_publish_trusted` | `test_good_body_without_attestation_publishes_with_reminder`; `test_misstated_status_refused_before_network` |
| open.md: origin, base, branch and refspec derivation | `_cmd_publish_trusted`, `_publish_origin_state` | `test_publish_pushes_exact_head_and_creates_one_pr`; `..._rejects_diverged_remote_before_push`; `..._revalidates_origin_and_branch_before_push`; `..._rejects_cross_repository_pr_match` |
| open.md: authorization is checked before pushing | open.md's two command forms; `_cmd_publish_trusted` | `test_publish_requires_authorization_and_absolute_body`; `test_legacy_intent_requires_one_publication_decision`; `test_untracked_or_mutated_intent_cannot_authorize` |
| ship skip rule: "keep the full flow" said twice, separate old-name mapping | `ship/SKILL.md:40-47` | `test_each_station_keeps_the_plain_words_skip_rule`; `test_every_station_honouring_plain_words_skips_maps_the_old_name` |
| draft.md: git-memory's "before, never after" sentence, review-round cost, stale-PR consequence | `draft.md:93-97` | `test_adversarial_ship_memory_timing.py` |
| ship and maintain: "reuse adequate evidence directly" | `engineering-research/SKILL.md:21, 119` | Read; `test_code_stations_delegate_research_to_their_bundled_skill` covers the pointer only |
| engineering-research: identify the gap, reuse evidence, smallest measurement, existing tool | Same file `:21, 32, 35, 119, 139` | Read |
| engineering-research: verify the record before calling it saved | Same file, step 5, from `:49` | Read |
| engineering-research: "not another station", preserve the active station | Same section: "resume the owning task within its authorization" | Read |
| engineering-research: during Ship, unknown status stays unknown | `ship/SKILL.md:22-25` | Read |
