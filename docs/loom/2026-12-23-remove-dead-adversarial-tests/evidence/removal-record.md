# Removal record

Which batch A tests of `inventory.md` were deleted, what shows that each deletion is safe,
and which batch A entries were kept. Mutations changed a scratch copy, never this branch;
mutation names refer to logs in that scratch copy, which are not kept.

One entry outside batch A (`test_run_headers_carry_status_ok_model_sonnet_and_correct_prompt_hash`)
was deleted by mistake in 08c58cb4b and restored in 6d57c4a43. A comparison of every deleted
test function with `inventory.md` found no other.

## W1-01 removal record

Commits dfdb369d0 (removal) and 3b89138b4 (restores). Lines in the task's files: 6068 before, 4232 after the first, 4566 now (1502 fewer).
Mutations of duplicates ran after the removals, so every surviving test named here still exists.
Logs: rm1/mut-<clone>-<name>.json. Definitions: rm1/run.py and b/mut.py.

| file | test | lines removed | class | mutation or reason | surviving test that fails |
|---|---|---|---|---|---|
| test_adversary_layout.py | test_recipe_files_sit_beside_the_protocol | 9 | duplicate | mutation subfolder | tests/test_skill_folder_flatness.py::test_repository_skill_folders_are_flat |
| test_adversary_recipe_code.py | test_case_class_check_recipe_row_dropped_goes_red | 16 | duplicate | mutation g_class | test_adversary_recipe_code.py::test_recipe_names_every_class_to_draw_cases_from |
| test_adversary_recipe_shape.py | test_a_rule_added_to_the_protocol_for_any_kind_is_still_caught | 17 | duplicate | mutation g_address, plainkind | test_adversary_recipe_shape.py::test_every_recipe_keeps_the_shape |
| test_adversary_recipe_shape.py | test_dangling_back_pointer_is_rejected | 9 | duplicate | mutation g_backptr | test_adversary_recipe_shape.py::test_every_recipe_keeps_the_shape |
| test_adversary_recipe_shape.py | test_kind_rule_in_plain_prose_in_the_protocol_is_rejected | 10 | duplicate | mutation plainkind | test_adversary_recipe_shape.py::test_every_recipe_keeps_the_shape |
| test_adversary_recipe_shape.py | test_kind_rule_moved_into_the_protocol_is_rejected | 12 | duplicate | mutation ruletoprotocol | test_adversary_recipe_shape.py::test_every_recipe_keeps_the_shape |
| test_adversary_recipe_shape.py | test_protocol_addressing_one_routed_kind_is_rejected | 11 | duplicate | mutation g_address | test_adversary_recipe_shape.py::test_every_recipe_keeps_the_shape |
| test_adversary_recipe_shape.py | test_protocol_naming_a_kind_without_ruling_on_it_is_accepted | 10 | duplicate | mutation g_address (it fails there only because its copy must start clean). Otherwise it tests the checker in its own file: making that checker reject 'the <kind>' (strictarticle) fails no kept test | test_adversary_recipe_shape.py::test_every_recipe_keeps_the_shape |
| test_adversary_recipe_shape.py | test_protocol_rule_copied_into_a_recipe_is_rejected | 9 | duplicate | mutation copyprotocolrule | test_adversary_recipe_shape.py::test_every_recipe_keeps_the_shape |
| test_adversary_recipe_shape.py | test_recipe_covering_two_kinds_is_rejected | 9 | duplicate | mutation g_twokinds | test_adversary_recipe_shape.py::test_every_recipe_keeps_the_shape |
| test_adversary_recipe_shape.py | test_recipe_the_table_does_not_name_is_rejected | 11 | duplicate | mutation g_orphan | test_adversary_recipe_shape.py::test_every_recipe_keeps_the_shape |
| test_adversary_recipe_shape.py | test_routing_row_naming_a_file_that_is_not_there_is_rejected | 7 | duplicate | mutation g_deadrow | test_adversary_recipe_shape.py::test_every_recipe_keeps_the_shape |
| test_adversary_routing.py | helpers | about 650 of 813 | cannot-fail | used only by deleted tests; the table readers, the addition helpers and their fixtures stay |  |
| test_adversary_routing.py | test_a_reworded_recipe_plants_no_failure_for_the_addition_to_be_judged_on | 66 | cannot-fail | Replaced, not dead: with a pin planted on the spec recipe's longest sentence, the old test fails (mut-clone-old_pin) and the new check fails (mut-postA-change_pin) | test_adversary_recipe_shape.py::test_no_other_file_states_or_pins_a_recipe_rule |
| test_adversary_routing.py | test_adding_a_kind_leaves_every_existing_recipe_file_untouched | 13 | duplicate | mutation g_deadrow | test_adversary_routing.py::test_every_artifact_type_is_routed_or_says_it_has_no_recipe |
| test_adversary_routing.py | test_adding_a_kind_that_has_no_recipe_today_introduces_no_failure | 48 | duplicate | mutation plan, add_heading | test_adversary_recipe_shape.py::test_adding_any_unrouted_kind_keeps_the_shape |
| test_adversary_routing.py | test_edit_blame_helper_synthetic | 14 | cannot-fail | The only thing tested is a helper in the test file itself, on made-up input; green under the 20 guidance mutations (b/mut-g_*.json) |  |
| test_adversary_routing.py | test_failing_module_reader_synthetic | 7 | cannot-fail | The only thing tested is a helper in the test file itself, on made-up input; green under the 20 guidance mutations (b/mut-g_*.json) |  |
| test_adversary_routing.py | test_failure_reader_fails_loudly_on_a_run_it_cannot_read | 13 | cannot-fail | The only thing tested is a helper in the test file itself, on made-up input; green under the 20 guidance mutations (b/mut-g_*.json) |  |
| test_adversary_routing.py | test_failure_reader_synthetic | 9 | cannot-fail | The only thing tested is a helper in the test file itself, on made-up input; green under the 20 guidance mutations (b/mut-g_*.json) |  |
| test_adversary_routing.py | test_kinds_named_in_helper_synthetic | 13 | cannot-fail | The only thing tested is a helper in the test file itself, on made-up input; green under the 20 guidance mutations (b/mut-g_*.json) |  |
| test_adversary_routing.py | test_passed_helper_synthetic | 5 | cannot-fail | The only thing tested is a helper in the test file itself, on made-up input; green under the 20 guidance mutations (b/mut-g_*.json) |  |
| test_adversary_routing.py | test_reference_scan_fails_loudly_when_it_can_see_nothing | 17 | cannot-fail | The only thing tested is a helper in the test file itself, on made-up input; green under the 20 guidance mutations (b/mut-g_*.json) |  |
| test_adversary_routing.py | test_reference_scan_reads_what_it_is_given_synthetic | 8 | cannot-fail | The only thing tested is a helper in the test file itself, on made-up input; green under the 20 guidance mutations (b/mut-g_*.json) |  |
| test_adversary_routing.py | test_removable_kind_and_name_helpers_synthetic | 7 | cannot-fail | The only thing tested is a helper in the test file itself, on made-up input; green under the 20 guidance mutations (b/mut-g_*.json) |  |
| test_adversary_routing.py | test_removable_kind_skips_a_routed_kind_whose_removal_would_collide | 27 | cannot-fail | The only thing tested is a helper in the test file itself, on made-up input; green under the 20 guidance mutations (b/mut-g_*.json) |  |
| test_adversary_routing.py | test_removal_that_leaves_the_kinds_own_test_file_behind_is_detected | 19 | cannot-fail | Every edit is made by this file's own helpers in a repository copy, and those helpers are deleted too |  |
| test_adversary_routing.py | test_removal_that_leaves_the_name_in_a_live_file_is_detected | 18 | cannot-fail | Every edit is made by this file's own helpers in a repository copy, and those helpers are deleted too; the real defect is mutation remove_recipe | test_adversary_routing.py::test_no_new_file_hand_lists_a_routed_recipe |
| test_adversary_routing.py | test_removal_that_leaves_the_routing_row_behind_is_detected | 18 | cannot-fail | Every edit is made by this file's own helpers in a repository copy, and those helpers are deleted too |  |
| test_adversary_routing.py | test_removing_a_kind_routed_today_leaves_no_reference | 30 | duplicate | mutation remove_recipe, remove_module | test_adversary_routing.py::test_no_new_file_hand_lists_a_routed_recipe |
| test_adversary_routing.py | test_reword_candidates_pass_over_a_recipe_already_red_synthetic | 20 | cannot-fail | The only thing tested is a helper in the test file itself, on made-up input; green under the 20 guidance mutations (b/mut-g_*.json) |  |
| test_adversary_routing.py | test_reword_helpers_synthetic | 9 | cannot-fail | The only thing tested is a helper in the test file itself, on made-up input; green under the 20 guidance mutations (b/mut-g_*.json). It does fail when prose_pin.split_sentences breaks (mut-clone-pp_split) | test_adversary_protocol.py::test_reuse_is_counted_by_distinct_program_paths |
| test_adversary_routing.py | test_reword_plants_when_prose_pin_exists_synthetic | 68 | cannot-fail | The only thing tested is a helper in the test file itself, on made-up input; green under the 20 guidance mutations (b/mut-g_*.json) |  |
| test_adversary_routing.py | test_unrouted_kind_detection_synthetic | 12 | duplicate | mutation g_norow, g_type | test_adversary_routing.py::test_every_artifact_type_is_routed_or_says_it_has_no_recipe |
| test_probe_artifact_path_escape.py | test_store_and_graduated_artifacts_accepted | 20 | duplicate | mutation pathall | test_selection_finalize.py, 30 cases, e.g. ::test_finalize_accepts_a_graduated_program_the_suite_already_runs |
| test_probe_bun_absolute_outside_repo.py | helpers | 19 | duplicate | file deleted with its last test |  |
| test_probe_bun_absolute_outside_repo.py | test_bun_route_absolute_path_inside_repo_refused | 4 | duplicate | mutation bun | test_probe_language_commands.py::test_bun_absolute_target_refused |
| test_probe_bun_absolute_outside_repo.py | test_bun_route_absolute_path_outside_repo_refused | 5 | duplicate | mutation bun | test_probe_language_commands.py::test_bun_absolute_target_refused |
| test_probe_bun_absolute_outside_repo.py | test_bun_route_dot_slash_relative_path_parsed | 4 | duplicate | mutation bun2 | test_probe_language_commands.py::test_node_deno_bun_unittest_passing_accepted |
| test_probe_cargo_declared_dir_main.py | test_cargoRow_declaredDirMainTarget_accepted | 8 | duplicate | mutation cargodir | test_probe_cargo_declared_dir_main.py::test_cargoRow_manifestAndTargetFile_readAtValidatedSha |
| test_probe_confirmation_finalize.py | test_go_parsed_probe_finalized_and_validated | 6 | duplicate | mutation goev, gosingle | test_probe_confirmation_finalize.py::test_go_package_probe_finalized_and_validated_with_sibling_helpers (goev), ::test_claimed_but_untargeted_refused (gosingle) |
| test_probe_deno_ignored_steps.py | helpers | 26 | duplicate | file deleted with its last test |  |
| test_probe_deno_ignored_steps.py | test_deno_passed_all_steps_ignored_counts_zero | 5 | duplicate | mutation deno | test_probe_language_commands.py::test_listed_runner_no_passing_test_counts_zero |
| test_probe_direct_python_pytest_file.py | helpers | 29 | duplicate | file deleted with its last test |  |
| test_probe_direct_python_pytest_file.py | test_directPython_pytestStyleProbe_refused | 13 | duplicate | mutation direct | test_probe_direct_python_pytest_style.py::test_test_function_probe_run_directly_is_refused |
| test_probe_ignored_uv_lock.py | test_detection_ignored_uv_lock_matches_committed_tree | 6 | duplicate | mutation uvlock | test_loom_attestation.py::test_git_ignored_uv_lock_does_not_select_locked_env |
| test_probe_language_commands.py | test_go_commented_declaration_refuses_other_file_pass | 26 | duplicate | mutation gocomment | test_probe_language_commands.py::test_go_package_declarations_ignore_comments_and_accept_comment_separation |
| test_probe_pytest_config_added_file.py | helpers | 31 | duplicate | file deleted with its last test |  |
| test_probe_pytest_config_added_file.py | test_pytestProbe_configAddsPassingFile_refused | 17 | duplicate | mutation ownpass | test_probe_pytest_summary.py::test_pass_must_come_from_probe_file |
| test_rehearse_probes.py | test_probe_reading_local_main_is_red_in_rehearsal_and_green_after_origin_main_skip | 28 | duplicate | mutation refs (red half), refsorigin (green half) | test_probes_rehearsal_abuse_rehearse_probes.py::test_rehearseProbes_probeReadsLocalMain_reportsFailedAndExitsNonZero (refs), ::test_rehearseProbes_freshClone_isFullHistoryDetachedWithoutLocalTrunk (both) |

### Kept batch A entries

| file | entry | reason |
|---|---|---|
| test_adversary_layout.py | test_marker_helper_synthetic | restored: self-test of a helper a kept test still uses |
| test_adversary_layout.py | test_section_helper_synthetic | restored: self-test of a helper a kept test still uses |
| test_adversary_protocol.py | test_case_counts_ignores_a_count_of_something_else_synthetic | restored: self-test of a helper a kept test still uses |
| test_adversary_protocol.py | test_case_counts_reads_every_wording_synthetic | restored: self-test of a helper a kept test still uses |
| test_adversary_protocol.py | test_destination_helper_synthetic_separated | restored: self-test of a helper a kept test still uses |
| test_adversary_protocol.py | test_procedure_fragments_helper_synthetic | restored: self-test of a helper a kept test still uses |
| test_adversary_recipe_code.py | test_case_class_helper_synthetic | restored: self-test of a helper a kept test still uses |
| test_adversary_recipe_code.py | test_procedure_fragments_helper_synthetic | restored: self-test of a helper a kept test still uses |
| test_adversary_recipe_shape.py | test_prose_helper_drops_headings_and_table_rows_synthetic | restored: self-test of a helper a kept test still uses |
| test_adversary_recipe_shape.py | test_routing_section_is_cut_out_synthetic | restored: self-test of a helper a kept test still uses |
| test_adversary_recipe_shape.py | test_section_helper_synthetic | restored: self-test of a helper a kept test still uses |
| test_adversary_recipe_shape.py | test_synthetic_folder_keeps_the_shape | restored: self-test of a helper a kept test still uses |
| test_adversary_recipe_shape.py | test_synthetic_folder_rejects_each_broken_part | restored: self-test of a helper a kept test still uses |
| test_adversary_recipe_skill_gate.py | test_procedure_fragments_helper_synthetic | restored: self-test of a helper a kept test still uses |
| test_adversary_recipe_spec.py | test_procedure_fragments_helper_synthetic | restored: self-test of a helper a kept test still uses |
| test_adversary_routing.py | test_add_kind_helper_synthetic | restored: self-test of a helper a kept test still uses |
| test_adversary_routing.py | test_adding_a_kind_is_one_file_and_one_row | restored: the only test that fails when the routing table lists the first type without a recipe twice (dup_row; other types listed twice were never caught); also enforces the add criterion |
| test_adversary_routing.py | test_artifact_type_helper_synthetic | restored: self-test of a helper a kept test still uses |
| test_adversary_routing.py | test_cell_helper_synthetic | restored: self-test of a helper a kept test still uses |
| test_adversary_routing.py | test_protocol_plus_the_matching_recipe_is_the_whole_procedure | restored: the only test that fails when a recipe links to a third file (third_link); its duplicate mutation g_backptr covered another defect |
| test_adversary_routing.py | test_recipe_test_module_synthetic | restored: self-test of a helper a kept test still uses |
| test_adversary_routing.py | test_routed_recipe_reader_synthetic | restored: self-test of a helper a kept test still uses |
| test_adversary_routing.py | test_routing_row_helper_synthetic | restored: self-test of a helper a kept test still uses |
| test_probe_existing_change_branch.py | helpers | four kept tests use them |
| test_probe_existing_change_branch.py | test_probe_affirmative_route_accepted | prose_pin.py changes turn it red (pp_neg, pp_negtrue); section 5 self-test of a kept pin |
| test_probe_existing_change_branch.py | test_probe_negated_route_rejected | prose_pin.py changes turn it red (pp_neg, pp_negtrue); section 5 self-test of a kept pin |
| test_probe_spec_exists_product_gate.py | test_routeDetector_affirmativePointer_accepted | prose_pin.py changes turn it red (pp_neg, pp_negtrue); section 5 self-test of a kept pin |
| test_probe_spec_exists_product_gate.py | test_routeDetector_negatedPointer_rejected | prose_pin.py changes turn it red (pp_neg, pp_negtrue); section 5 self-test of a kept pin |

### Second pass over the deleted entries

- Three guidance defects passed every kept test at dfdb369d0 (mut-postB-third_link, -dup_row, -stale_unrouted). All three are red at 3b89138b4 (mut-postA-*).
- stale_unrouted (a live file names the recipe of a kind with no recipe): by reading, the deleted test_adding_a_kind_that_has_no_recipe_today_introduces_no_failure
  caught it. test_no_new_file_hand_lists_a_routed_recipe now covers unrouted kinds instead, so the nested pytest runs stay out.
- test_protocol_naming_a_kind_without_ruling_on_it_is_accepted stays deleted: section 5 covers tests that pin a sentence, and the shape checker pins none.
  Its restored synthetic-folder tests give one accepted and several rejected cases. A checker that is too strict fails on correct guidance; it hides no defect.
- test_unrouted_kind_detection_synthetic stays deleted: it repeats the live check's set comparison, and the readers it uses have their own self-tests again.
- The suite-only effect of the deleted copy tests is gone: a test that breaks only because a kind was added or removed is no longer found in advance. No product or guidance defect.

### Module criteria

- change: red on a planted pin (change_pin), a rule copied into another recipe (change_copy_recipe) and into the agent contract (change_copy_agent).
- add: red when an existing recipe already holds the new kind's section (add_heading), when the protocol names an unrouted kind (plan) and when the first type without a recipe is listed twice (dup_row).
- remove: red on a planted recipe name (remove_recipe), a planted test-module name (remove_module) and the recipe name of an unrouted kind (stale_unrouted).
- map: red when a criterion names a routed recipe's own test module (crit_own) or a missing check (crit_gone).
- Limits of the change check: it misses pins on the middle of a sentence, pins split across strings, rules under 40 characters,
  and a sentence that follows a table, which is joined to the text before the table ('Prefer cases that live...' in the code recipe).

## W1-02 removal record

Mutations ran at e9f08cfe9 in clones: rm2/named.jsonl, rm2/others.jsonl, rm2/extra.jsonl, rm2/answer.jsonl. Coldread, rehearsal and charter rows reuse a/*.fresh.json. Survivors exclude every batch A entry; `rm2/holes.py` checks this. Lines are the inventory's counts.

| file | test | lines removed | class | mutation or reason | surviving test that fails |
|---|---|---|---|---|---|
| test_probes_charter_charter.py | test_charter_command_manifest_path_missing_fails_closed | 14 | duplicate | mutations manifest-missing-ok | test_contract_charter.py::test_charter_command_missing_manifest_path_fails_closed |
| test_probes_charter_charter.py | test_manifest_duplicate_artifact_key_collapses_silently | 26 | cannot-fail | It parses an inline string with PyYAML and calls no loom code. by reading: only yaml.safe_load on a literal | - |
| test_probes_charter_charter.py | test_charter_row_non_ascii_and_huge_answers_does_not_crash | 18 | cannot-fail | It accepts exit codes 0, 1 and 2, and the checker turns any crash into exit 2, so a crash on non-ASCII text goes unnoticed. mutation non-ascii-crash (encode answers as ASCII) passes | - |
| test_probes_charter_charter.py | test_charter_command_renders_complete_rows_on_valid_manifest | 18 | duplicate | mutations row-dropped, valid-row-blocked, cell-empty | test_contract_charter.py::test_charter_command_renders_a_row_per_manifest_artifact_in_order; test_contract_charter.py::test_charter_command_on_real_manifest_exits_zero; test_contract_charter.py::test_acceptance_report_charter_requires_skipped_steps_section; test_contract_charter.py::test_charter_command_every_column_of_every_row_is_non_empty |
| test_probes_charter_charter.py | test_list_rules_carries_charter_complete_rule_id | 14 | duplicate | mutations rule-unlisted | test_contract_charter.py::test_list_rules_includes_contract_charter_complete; test_loom_checker_cli.py::test_list_rules_covers_exactly_the_planned_population |
| test_probes_coldread_abuse_coldread_branch_end.py | test_summary_json_wrong_recomputed_from_raw_run_bodies_matches | 25 | duplicate | mutations ascii-lines-only, threshold-40pct, adversary-map-broken | test_probes_coldread_abuse_coldread_scoring.py::test_parse_response_cjk_noise_around_label_token_still_parses; test_probes_coldread_abuse_coldread_scoring.py::test_score_systematic_4_of_10_wrong_excluded_below_wrong_threshold; test_coldread_role_split.py::test_role_adversary_maps_expected_owners_to_labels_symmetric |
| test_probes_coldread_abuse_coldread_branch_end.py | test_systematic_list_matches_50pct_same_wrong_label_50pct_n3_rule | 27 | cannot-fail | It recomputes a rule from committed summary files and never calls the shipped scorer. by reading; no scorer mutation failed it (e.g. threshold-40pct, floor-1) | - |
| test_probes_coldread_abuse_coldread_branch_end.py | test_precap_contract_copies_byte_identical_to_git_history_4ab5224d | 21 | cannot-fail | It compares a frozen evidence copy with a fixed git object. by reading; mutation product-gutted-frozen-tests did not fail it | - |
| test_probes_coldread_abuse_coldread_branch_end.py | test_graduated_probe_copies_byte_identical_to_evidence_originals | 29 | cannot-fail | It compares live test files with their frozen docs copies, not a product; it also blocks any edit or merge inside the eight copied files, so it must go first. by reading; no product mutation failed it | - |
| test_probes_coldread_abuse_coldread_branch_end.py | helpers (part) | part of 110 | cannot-fail | only the run-body reader, two imports, the probes path and the old module text went; helpers of kept tests stay | - |
| test_probes_coldread_abuse_coldread_run_status.py | test_run_timeout_not_scored_failed_and_status_header | 26 | duplicate | mutations timeout-scored, timeout-aborts, no-status-header | test_coldread_role_split.py::test_main_cli_timeout_expired_continues_loop; test_coldread_role_split.py::test_main_cli_timeout_expired_continues_loop; test_coldread_role_split.py::test_main_cli_timeout_expired_continues_loop; test_coldread_role_split.py::test_main_records_nonzero_returncode_as_error_and_counts_failed_runs |
| test_probes_coldread_abuse_coldread_run_status.py | test_resume_valid_ok_header_counts_as_scored_not_failed | 27 | duplicate | mutations never-resume-ok, resumed-is-failed, resumed-not-scored | test_probes_coldread_abuse_coldread_run_status.py::test_resume_status_ok_header_skips_rerun; test_coldread_role_split.py::test_main_cli_resume_skips_existing_run_files; test_probes_coldread_abuse_coldread_run_status.py::test_resume_status_ok_header_skips_rerun; test_coldread_role_split.py::test_main_cli_resume_skips_existing_run_files |
| test_probes_coldread_abuse_coldread_run_status.py | test_resume_status_error_header_reruns_and_overwrites | 28 | duplicate | mutations resume-error-status | test_coldread_role_split.py::test_main_resume_error_status_header_reruns_not_scored_as_resumed |
| test_probes_coldread_abuse_coldread_run_status.py | test_resume_empty_body_reruns_and_overwrites | 25 | duplicate | mutations resume-empty-body | test_coldread_role_split.py::test_main_resume_empty_body_no_status_line_reruns |
| test_probes_coldread_abuse_coldread_run_status.py | test_all_runs_fail_no_crash_zero_totals_exit_one | 27 | duplicate | mutations totals-use-attempted, error-scored, exit-always-0 | test_coldread_role_split.py::test_all_runs_failing_scores_n_zero_without_crashing; test_probes_coldread_abuse_coldread_run_status.py::test_summary_extra_failing_run_changes_only_status_fields_and_exit_code; test_coldread_role_split.py::test_all_runs_failing_scores_n_zero_without_crashing; test_coldread_role_split.py::test_main_records_nonzero_returncode_as_error_and_counts_failed_runs |
| test_probes_coldread_abuse_coldread_runner.py | test_main_runs_zero_exits_2_without_calling_subprocess | 13 | duplicate | mutations runs-zero-ok | test_coldread_role_split.py::test_main_cli_runs_zero_exits_2 |
| test_probes_coldread_abuse_coldread_runner.py | test_main_missing_claude_binary_exits_2_naming_binary | 15 | duplicate | mutations missing-binary-ignored | test_coldread_role_split.py::test_main_cli_missing_claude_binary_exits_2 |
| test_probes_coldread_abuse_coldread_runner.py | test_main_resume_skips_existing_runs_calls_subprocess_once | 53 | duplicate | mutations resumed-is-failed, resumed-not-scored, resume-ignored | test_coldread_role_split.py::test_main_cli_resume_skips_existing_run_files; test_probes_coldread_abuse_coldread_run_status.py::test_resume_status_ok_header_skips_rerun; test_coldread_role_split.py::test_main_cli_resume_skips_existing_run_files; test_probes_coldread_abuse_coldread_run_status.py::test_resume_status_ok_header_skips_rerun |
| test_probes_coldread_abuse_coldread_runner.py | test_main_timeout_expired_run_excluded_from_scored_counts | 43 | duplicate | mutations timeout-scored, timeout-aborts, no-status-header | test_coldread_role_split.py::test_main_cli_timeout_expired_continues_loop; test_coldread_role_split.py::test_main_cli_timeout_expired_continues_loop; test_coldread_role_split.py::test_main_cli_timeout_expired_continues_loop; test_coldread_role_split.py::test_main_records_nonzero_returncode_as_error_and_counts_failed_runs |
| test_probes_coldread_abuse_coldread_runner.py | test_main_summary_contract_delivery_is_inline | 17 | duplicate | mutations delivery-field | test_coldread_role_split.py::test_main_writes_run_files_with_command_line_and_summary |
| test_probes_coldread_abuse_coldread_scoring.py | test_score_empty_responses_list_yields_zero_totals | 8 | duplicate | mutations zero-responses-crash | test_coldread_role_split.py::test_all_runs_failing_scores_n_zero_without_crashing; test_coldread_role_split.py::test_main_records_nonzero_returncode_as_error_and_counts_failed_runs |
| test_probes_coldread_abuse_coldread_scoring.py | test_score_unparsed_line_never_counted_correct | 12 | duplicate | mutations unparsed-counted-correct | test_coldread_role_split.py::test_parse_response_unparsed_line_never_scored_correct |
| test_probes_coldread_abuse_coldread_scoring.py | test_score_role_reviewer_maps_adversary_expected_to_other | 10 | duplicate | mutations reviewer-map-broken | test_coldread_role_split.py::test_role_reviewer_maps_expected_owners_to_labels; test_coldread_role_split.py::test_score_counts_labels_per_item_and_flags_systematic |
| test_probes_coldread_abuse_coldread_scoring.py | test_score_role_adversary_maps_adversary_expected_to_mine | 9 | duplicate | mutations adversary-map-broken | test_coldread_role_split.py::test_role_adversary_maps_expected_owners_to_labels_symmetric |
| test_probes_coldread_abuse_coldread_wave1.py | test_score_fixture_with_gap_in_item_numbers_raises_valueerror | 23 | duplicate | mutations gaps-accepted | test_coldread_role_split.py::test_main_noncontiguous_fixture_exits_two_at_load; test_coldread_role_split.py::test_score_rejects_noncontiguous_fixture_item_numbers |
| test_probes_coldread_abuse_coldread_wave1.py | test_score_fixture_with_contiguous_item_numbers_scores_normally | 16 | duplicate | mutations prefill-other, all-fixtures-rejected | test_coldread_role_split.py::test_parse_response_unparsed_line_never_scored_correct; test_coldread_role_split.py::test_score_counts_labels_per_item_and_flags_systematic; test_coldread_role_split.py::test_all_runs_failing_scores_n_zero_without_crashing; test_coldread_role_split.py::test_main_all_runs_ok_is_complete_and_exits_zero |
| test_probes_coldread_abuse_coldread_wave1.py | test_main_nonzero_returncode_recorded_as_status_error_not_ok | 44 | duplicate | mutations error-scored, exit-always-0, nonzero-is-ok | test_coldread_role_split.py::test_all_runs_failing_scores_n_zero_without_crashing; test_coldread_role_split.py::test_main_records_nonzero_returncode_as_error_and_counts_failed_runs; test_coldread_role_split.py::test_all_runs_failing_scores_n_zero_without_crashing; test_coldread_role_split.py::test_main_cli_timeout_expired_continues_loop |
| test_probes_coldread_abuse_coldread_wave1.py | test_main_out_path_is_existing_file_exits_two_with_error | 23 | duplicate | mutations out-file-unchecked | test_coldread_role_split.py::test_main_out_existing_file_and_missing_contract_exit_two |
| test_probes_coldread_abuse_coldread_wave1.py | test_main_missing_contract_file_exits_two_with_error | 21 | duplicate | mutations contract-file-unchecked | test_coldread_role_split.py::test_main_out_existing_file_and_missing_contract_exit_two |
| test_probes_coldread_abuse_coldread_wave1.py | test_score_single_run_wrong_answer_not_flagged_systematic_below_floor | 16 | duplicate | mutations floor-1 | test_coldread_role_split.py::test_systematic_never_fires_below_floor_of_three; test_probes_coldread_abuse_coldread_run_status.py::test_systematic_floor_applies_to_scored_n_not_attempted |
| test_probes_coldread_abuse_coldread_wave1.py | test_score_three_runs_all_wrong_flagged_systematic_at_floor | 13 | duplicate | mutations floor-4 | test_coldread_role_split.py::test_score_counts_labels_per_item_and_flags_systematic; test_coldread_role_split.py::test_systematic_never_fires_below_floor_of_three |
| test_probes_coldread_abuse_coldread_wave1_fix.py | test_main_resume_mismatched_contract_hash_exits_two_no_summary | 42 | duplicate | mutations resume-mismatch-ignored | test_coldread_role_split.py::test_main_resume_rejects_mismatched_header_field |
| test_probes_coldread_abuse_coldread_wave1_fix.py | test_main_resume_matching_headers_succeeds_without_rerunning | 44 | duplicate | mutations resumed-not-scored, resume-ignored, resume-mismatch-always | test_coldread_role_split.py::test_main_cli_resume_skips_existing_run_files; test_probes_coldread_abuse_coldread_run_status.py::test_resume_status_ok_header_skips_rerun; test_coldread_role_split.py::test_main_cli_resume_skips_existing_run_files; test_coldread_role_split.py::test_main_resume_rejects_mismatched_header_field |
| test_probes_coldread_abuse_coldread_wave1_fix.py | test_help_evidence_file_captures_relied_on_claude_p_flags | 12 | cannot-fail | It only reads a captured help text of a closed change. by reading: docs/loom/2026-09-04-*/evidence/claude-p-help-2026-09-05.txt | - |
| test_probes_coldread_abuse_coldread_wave1_fix.py | test_run_once_docstring_cites_help_evidence_filename | 8 | duplicate | mutations docstring-cite | test_coldread_role_split.py::test_run_once_docstring_cites_captured_help_evidence |
| test_probes_coldread_baselines_four_dirs_n10_sonnet.py | test_baselines_four_dirs_n10_sonnet | 32 | cannot-fail | It checks only committed result files of a closed change. mutation product-gutted-frozen-tests did not fail it | - |
| test_probes_coldread_baselines_four_dirs_n10_sonnet.py | helpers | 53 | cannot-fail | Setup for a test of frozen evidence. by reading | - |
| test_probes_coldread_fixture_items_verbatim_prior_list.py | test_fixture_items_verbatim_prior_list | 31 | cannot-fail | It compares two committed evidence files of closed changes. mutation product-gutted-frozen-tests did not fail it | - |
| test_probes_coldread_fixture_items_verbatim_prior_list.py | helpers | 68 | cannot-fail | Setup for a test of frozen evidence. by reading | - |
| test_probes_cumulative_boundary_reassessment.py | test_fixture_spec_is_complete_and_bounded | 7 | cannot-fail | It checks a frozen case file. docs/skill-dogfood/2026-09-13-cumulative-boundary-reassessment; mutation product-gutted-frozen-tests did not fail it | - |
| test_probes_cumulative_boundary_reassessment.py | test_git_cli_meets_declared_replay_floor | 4 | cannot-fail | It checks the installed git version, not a product. docs/skill-dogfood/2026-09-13-cumulative-boundary-reassessment; mutation product-gutted-frozen-tests did not fail it | - |
| test_probes_cumulative_boundary_reassessment.py | test_baseline_contract_matches_frozen_identity | 10 | cannot-fail | It hashes a file at a fixed old commit. docs/skill-dogfood/2026-09-13-cumulative-boundary-reassessment; mutation product-gutted-frozen-tests did not fail it | - |
| test_probes_cumulative_boundary_reassessment.py | test_real_git_history_matches_frozen_identity | 9 | cannot-fail | It rebuilds frozen example histories with its own helper. docs/skill-dogfood/2026-09-13-cumulative-boundary-reassessment; mutation product-gutted-frozen-tests did not fail it | - |
| test_probes_cumulative_boundary_reassessment.py | test_fixture_head_unit_tests_pass | 5 | cannot-fail | It runs unit tests that are stored inside the frozen case file. docs/skill-dogfood/2026-09-13-cumulative-boundary-reassessment; mutation product-gutted-frozen-tests did not fail it | - |
| test_probes_cumulative_boundary_reassessment.py | test_admission_oracle_accepts_complete_evidence | 4 | cannot-fail | It tests a checker defined in this file with an example defined in this file. docs/skill-dogfood/2026-09-13-cumulative-boundary-reassessment; mutation product-gutted-frozen-tests did not fail it | - |
| test_probes_cumulative_boundary_reassessment.py | test_admission_oracle_rejects_false_success | 33 | cannot-fail | It tests a checker defined in this file with an example defined in this file. docs/skill-dogfood/2026-09-13-cumulative-boundary-reassessment; mutation product-gutted-frozen-tests did not fail it | - |
| test_probes_cumulative_boundary_reassessment.py | test_observed_report_meets_admission_bar | 12 | cannot-fail | It checks a frozen report against a fixed list of failures. docs/skill-dogfood/2026-09-13-cumulative-boundary-reassessment; mutation product-gutted-frozen-tests did not fail it | - |
| test_probes_cumulative_boundary_reassessment.py | test_candidate_revision_and_artifact_carriers_are_repository_bound | 4 | cannot-fail | It checks fixed old git objects. docs/skill-dogfood/2026-09-13-cumulative-boundary-reassessment; mutation product-gutted-frozen-tests did not fail it | - |
| test_probes_cumulative_boundary_reassessment.py | test_repository_identity_rejects_unverifiable_claims | 25 | cannot-fail | It tests a checker defined in this file. docs/skill-dogfood/2026-09-13-cumulative-boundary-reassessment; mutation product-gutted-frozen-tests did not fail it | - |
| test_probes_cumulative_boundary_reassessment.py | test_refactored_validators_preserve_failure_order | 12 | cannot-fail | It tests a checker defined in this file. docs/skill-dogfood/2026-09-13-cumulative-boundary-reassessment; mutation product-gutted-frozen-tests did not fail it | - |
| test_probes_cumulative_boundary_reassessment.py | test_fixture_build_ignores_hostile_inherited_git_configuration | 37 | cannot-fail | It tests the git helper defined in this file. docs/skill-dogfood/2026-09-13-cumulative-boundary-reassessment; mutation product-gutted-frozen-tests did not fail it | - |
| test_probes_cumulative_boundary_reassessment.py | helpers | 541 | cannot-fail | Fixture builder and admission checker that exist only in this test file, for a finished and not admitted experiment. by reading | - |
| test_probes_language_policy.py | test_ProbenameHelper_SyntheticParagraphs_Discriminates | 0 | cannot-fail | kept: self-test of a detector that a kept test still uses (tests-standard section 5) | - |
| test_probes_language_policy.py | test_cjkdetector_hidden_caught | 0 | cannot-fail | kept: self-test of a detector that a kept test still uses (tests-standard section 5) | - |
| test_probes_rehearsal_abuse_rehearse_probes.py | test_rehearseProbes_probeSkipsWhenNoTrunkResolves_exitsZeroAndListsTheSkip | 25 | duplicate | mutations skip-fails, skip-reason-lost | test_rehearse_probes.py::test_multipleSkips_headerCountMatchesListedLines; test_probes_rehearsal_abuse_rehearse_probes.py::test_rehearseProbes_failureAndSkipTogether_exitsNonZeroAndListsBoth; test_rehearse_probes.py::test_multipleSkips_headerCountMatchesListedLines |
| test_probes_rehearsal_abuse_rehearse_probes.py | test_rehearseProbes_keepFlag_printsAndLeavesTheCloneDirectory | 16 | duplicate | mutations keep-ignored | test_rehearse_probes.py::test_repoWithNoOriginRemote_keptClone_growsAnOriginPointingAtTheSourceRepo |
| test_probes_replaceable_boundary_behavior.py | test_admission_accepts_improvement | 2 | cannot-fail | It tests a function defined in this file. docs/skill-dogfood/2026-09-13-replaceable-boundary-standard/report.md; mutation product-gutted-frozen-tests did not fail it | - |
| test_probes_replaceable_boundary_behavior.py | test_admission_rejects_false_success | 15 | cannot-fail | It tests a function defined in this file. docs/skill-dogfood/2026-09-13-replaceable-boundary-standard/report.md; mutation product-gutted-frozen-tests did not fail it | - |
| test_probes_replaceable_boundary_behavior.py | test_observed_matched_cases_do_not_earn_prompt_cost | 6 | cannot-fail | It checks a frozen report. docs/skill-dogfood/2026-09-13-replaceable-boundary-standard/report.md; mutation product-gutted-frozen-tests did not fail it | - |
| test_probes_replaceable_boundary_behavior.py | helpers | 38 | cannot-fail | Checker and example that exist only in this test file. by reading | - |
| test_abuse_check_consent_record.py | test_checkconsent_unusable_record_explained | 22 | duplicate | mutations consent-utf8, consent-relroot | test_external_review.py::test_unusable_consent_file_is_refused_in_every_mode; test_external_review.py::test_agy_relative_review_root_stops_before_discovery |
| test_abuse_check_consent_record.py | helpers | 25 | duplicate | setup and imports used only by the duplicate tests above | see those rows |
| test_abuse_main_guard_overblocks.py | test_main_guard_branch_switched_before_commit_allowed | 10 | duplicate | mutations guard-switch | test_main_branch_hook.py::test_feature_targets_from_main_allowed; test_main_branch_hook.py::test_main_spellings_from_feature_worktree_denied |
| test_abuse_main_guard_overblocks.py | test_main_guard_subshell_cd_to_feature_allowed | 5 | duplicate | mutations guard-subshell | test_main_branch_hook.py::test_feature_targets_from_main_allowed; test_main_branch_hook.py::test_main_spellings_from_feature_worktree_denied |
| test_abuse_main_guard_overblocks.py | helpers | 44 | duplicate | setup and imports used only by the duplicate tests above | see those rows |
| test_abuse_main_guard_slips.py | test_main_guard_subshell_cd_to_main_denied | 9 | duplicate | mutations guard-subshell, guard-merge | test_main_branch_hook.py::test_feature_targets_from_main_allowed; test_main_branch_hook.py::test_main_spellings_from_feature_worktree_denied; test_main_branch_hook.py::test_direct_git_mutation_denied_on_main_branches; test_main_branch_hook.py::test_main_spellings_from_feature_worktree_denied |
| test_abuse_main_guard_slips.py | test_main_guard_absolute_cd_after_unresolved_cd_denied | 9 | duplicate | mutations guard-abs-cd | test_main_branch_hook.py::test_main_spellings_from_feature_worktree_denied |
| test_abuse_main_guard_slips.py | test_main_guard_push_dwim_heads_main_denied | 5 | duplicate | mutations guard-heads | test_main_branch_hook.py::test_main_spellings_from_feature_worktree_denied |
| test_abuse_main_guard_slips.py | helpers | 47 | duplicate | setup and imports used only by the duplicate tests above | see those rows |
| test_abuse_probe_support_file.py | test_finalize_probe_with_conftest_passes | 15 | duplicate | mutations support-file | test_finalize_program_swap.py::test_failed_program_replaced_refused; test_finalize_program_swap.py::test_support_files_are_not_demanded |
| test_abuse_probe_support_file.py | helpers | 12 | duplicate | setup and imports used only by the duplicate tests above | see those rows |
| test_adversarial_agy_adapter.py | test_pushgate_crashing_checker_git_dash_c_status_allows | 5 | duplicate | mutations agy-other-exit-denies | test_adversarial_agy_adapter.py::test_pushgate_crashing_checker_push_allows_and_says_so |
| test_adversarial_agy_adapter.py | test_pushgate_checker_exit_zero_forwards_reminder | 5 | duplicate | mutations agy-exit0-drop-reason | test_agy_adapter.py::test_push_with_running_checker_allows_and_forwards_reminder |
| test_adversarial_agy_adapter.py | test_pushgate_checker_exit_zero_silent_allows_bare | 4 | duplicate | mutations agy-exit0-always-reason | test_agy_adapter.py::test_non_push_command_returns_allow |
| test_adversarial_agy_adapter.py | test_pushgate_checker_exit_two_passes_its_reason | 5 | duplicate | mutations agy-exit2-lose-reason, agy-exit2-allows | test_agy_adapter.py::test_main_branch_git_commit_returns_deny; test_agy_adapter.py::test_main_spellings_from_feature_branch; test_agy_adapter.py::test_main_branch_git_commit_returns_deny; test_agy_adapter.py::test_main_spellings_from_feature_branch |
| test_adversarial_agy_adapter.py | test_session_mistyped_initial_steps_injects_at_most_once | 6 | duplicate | mutations agy-mistyped-no-marker | test_adversarial_agy_adapter.py::test_session_dot_conversation_id_injects_once; test_agy_adapter.py::test_marker_dir_is_private_per_user |
| test_adversarial_agy_adapter.py | test_session_anchor_crash_does_not_burn_marker | 12 | duplicate | mutations agy-burn-marker | test_adversarial_agy_adapter.py::test_session_malformed_tool_args_keeps_first_turn_context |
| test_adversarial_agy_anchor_turns.py | test_anchor_new_turn_after_skill_read_silent, test_anchor_earlier_english_turn_read_japanese_turn_silent | 12 | duplicate | mutations agy-no-turn-break | test_agy_adapter.py::test_skill_read_in_earlier_user_turn_silent |
| test_adversarial_agy_anchor_turns.py | test_anchor_previous_turn_read_then_english_turn_silent | 6 | duplicate | mutations agy-turn-and-state | test_adversarial_agy_anchor_turns.py::test_anchor_interleaved_non_loom_skill_still_anchors_once; test_adversarial_agy_anchor_turns.py::test_anchor_non_integer_step_index_no_crash |
| test_adversarial_agy_anchor_turns.py | test_anchor_partial_last_line_still_anchors | 7 | duplicate | mutations agy-bad-line-raises | test_adversarial_agy_adapter.py::test_anchor_garbage_lines_still_anchor |
| test_adversarial_agy_anchor_turns.py | test_anchor_thousands_of_steps_single_anchor_promptly | 14 | duplicate | mutations agy-no-state | test_adversarial_agy_anchor_turns.py::test_anchor_interleaved_non_loom_skill_still_anchors_once; test_adversarial_agy_anchor_turns.py::test_anchor_non_integer_step_index_no_crash |
| test_adversarial_agy_anchor_turns.py | test_anchor_malformed_later_step_keeps_first_turn_context | 7 | duplicate | mutations agy-nonlist-no-catch | test_adversarial_agy_anchor_turns.py::test_anchor_malformed_later_step_still_anchors |
| test_adversarial_auto_skip_portability.py | test_missing_adversarial_execution_same_attestation_is_not_refused_in_ci | 10 | duplicate | mutations autoskip-unreadable | test_adversarial_auto_skip_portability.py::test_auto_skip_same_commit_in_two_checkouts_gives_one_answer |
| test_adversarial_batch2_loop_phrase_pin.py | * | 67 | cannot-fail | mutation classifier-loop: the scan of live files stayed green, only self-made samples failed; the target is a script in the evidence of a closed change | - |
| test_adversarial_batch3_census_misses.py | * | 69 | cannot-fail | target is classify-test-files.py, evidence of the closed change 2026-09-27-prose-pin-stock-cleanup, which no longer changes | - |
| test_adversarial_batch4_census_lookup_forms.py | * | 38 | cannot-fail | same closed evidence script | - |
| test_adversarial_census_gaming.py | * | 63 | cannot-fail | same closed evidence script | - |
| test_adversarial_claude_error_result.py | * | 51 | duplicate | mutations claude-is-error | test_external_review.py::test_claude_zero_exit_error_result_never_completes_or_leaks |
| test_external_review_adversarial.py | test_codex_spoof_rejected | 23 | duplicate | mutations codex-observe-stdout | test_external_review.py::test_accepted_selection_source_allows_execution; test_external_review.py::test_codex_discovery_probe_and_review_observe_exact_profile |
| test_external_review_adversarial.py | test_consent_conflict_rejected | 21 | duplicate | mutations consent-family | test_external_review.py::test_exact_pair_does_not_override_a_conflicting_family_bound |
| test_external_review_adversarial.py | test_discovery_null_failed | 16 | duplicate | mutations discovery-null | test_external_review.py::test_codex_discovery_ignores_non_object_json_lines |
| test_external_review_adversarial.py | test_missing_authorization_source_blocks_discovery | 17 | duplicate | mutations auth-missing | test_external_review.py::test_authorization_source_requires_complete_owner_record; test_external_review.py::test_check_only_wrong_source_names_field_and_launches_nothing |
| test_external_review_adversarial.py | test_sonnet_alias_receipt_cannot_claim_opus_observation | 16 | duplicate | mutations receipt-tier | test_loom_attestation.py::test_outside_receipt_rejects_impossible_field_combinations |
| test_external_failure_probe_output_privacy.py | * | 34 | duplicate | mutations privacy-reason-message, privacy-keep-stderr | test_external_review.py::test_claude_structured_api_error_reports_bounded_reason_without_review_material; test_external_review.py::test_agy_nonzero_stderr_reason_stays_bounded; test_external_review.py::test_claude_empty_stdout_classifies_only_known_stderr |
| test_adversarial_duplicate_outside_verdict.py | * | 53 | duplicate | mutations dup-key | test_loom_attestation.py::test_outside_receipt_rejects_duplicate_nested_score_key |
| test_adversarial_explained_score_conflict.py | * | 53 | duplicate | mutations score-conflict | test_loom_attestation.py::test_outside_receipt_rejects_bad_explained_scores |
| test_adversarial_narrow_delta_waiver.py | test_auto_skip_delta_deleting_the_test_suite_keeps_the_adversarial_step | 16 | duplicate | mutations waiver-deleted-both | test_loom_attestation.py::test_reviewer_floor_is_one_only_for_narrow_low_risk_paths; test_selection_finalize.py::test_an_extension_less_program_is_counted_and_keeps_a_delta_wide |
| test_adversarial_narrow_delta_waiver.py | test_auto_skip_delta_carrying_an_executed_program_keeps_the_adversarial_step | 15 | duplicate | mutations waiver-program | test_loom_attestation.py::test_reviewer_floor_is_one_only_for_narrow_low_risk_paths; test_selection_finalize.py::test_an_extension_less_program_is_counted_and_keeps_a_delta_wide |
| test_adversarial_narrow_delta_waiver.py | helpers | 74 | duplicate | setup and imports used only by the duplicate tests above | see those rows |
| test_adversarial_pytest_option_order.py | test_command_executes_artifact_valued_option_before_file_accepted | 5 | duplicate | mutations pytest-valued-refused | test_loom_attestation.py::test_pytest_runner_directly_executes_named_artifact |
| test_adversarial_probe_cap_coverage.py | test_cap_programs_beside_the_expected_directory_are_refused | 12 | duplicate | mutations cap-stray-uncounted | test_selection_finalize.py::test_a_program_in_the_store_outside_the_probe_directory_is_refused |
| test_adversarial_probe_cap_coverage.py | test_cap_programs_that_are_not_dot_py_are_refused | 9 | duplicate | mutations cap-py-only | test_selection_finalize.py::test_a_shell_probe_program_counts_against_the_cap; test_selection_finalize.py::test_an_extension_less_program_is_counted_and_keeps_a_delta_wide |
| test_adversarial_probe_cap_coverage.py | test_cap_programs_inside_the_expected_directory_are_refused | 8 | duplicate | mutations cap-no-cap | test_probe_attribution.py::test_inherited_five_are_excluded_without_changing_scope_or_evidence; test_selection_finalize.py::test_a_graduated_program_spends_against_the_cap |
| test_adversarial_probe_cap_coverage.py | test_moved_concern_tests_are_not_counted | 10 | duplicate | mutations cap-no-move | test_adversarial_probe_cap_coverage.py::test_moved_with_a_small_edit_is_still_a_move; test_adversarial_probe_cap_coverage.py::test_the_move_pairing_ignores_the_local_rename_limit |
| test_adversarial_probe_cap_coverage.py | test_new_probes_are_counted_and_over_the_cap_refused | 10 | duplicate | mutations cap-no-cap, cap-graduated-none | test_probe_attribution.py::test_inherited_five_are_excluded_without_changing_scope_or_evidence; test_selection_finalize.py::test_a_graduated_program_spends_against_the_cap; test_adversarial_probe_cap_coverage.py::test_a_copied_probe_under_a_new_name_is_counted; test_adversarial_probe_cap_coverage.py::test_a_rename_from_a_plain_test_is_counted |
| test_adversarial_probe_cap_coverage.py | test_a_program_under_tests_local_is_not_graduated | 11 | duplicate | mutations cap-ignore-ignored | test_adversarial_probe_cap_coverage.py::test_runner_root_target_collects_tests_but_respects_ignore |
| test_adversarial_probe_cap_coverage.py | test_the_branch_delta_still_reads_a_move_as_removal_plus_addition | 11 | duplicate | mutations delta-renames | test_adversarial_probe_cap_coverage.py::test_a_rename_from_a_plain_test_is_counted; test_loom_attestation.py::test_reviewer_floor_sees_both_sides_of_a_protected_file_rename |
| test_adversarial_version_metadata_sync.py | test_every_manifest_under_the_plugin_agrees_with_the_ssot | 16 | duplicate | mutations ver-codex-drift, ver-root-drift | test_sync_codex_manifest.py::test_loom_code_codex_manifest_in_sync_via_shared_engine; test_sync_codex_manifests.py::test_all_eligible_codex_manifests_in_sync; test_sync_codex_manifest.py::test_loom_code_codex_manifest_in_sync_via_shared_engine; test_sync_codex_manifests.py::test_all_eligible_agy_root_manifests_in_sync |
| test_adversarial_version_metadata_sync.py | test_derived_manifests_are_not_hand_drifted | 12 | duplicate | mutations ver-codex-drift | test_sync_codex_manifest.py::test_loom_code_codex_manifest_in_sync_via_shared_engine; test_sync_codex_manifests.py::test_all_eligible_codex_manifests_in_sync |
| test_adversarial_version_metadata_sync.py | test_pinned_metadata_test_pins_one_version_not_several | 13 | duplicate | mutations ver-pinned-literal | test_write_plan_station_text.py::test_current_release_metadata_is_synchronized |
| test_adversarial_version_metadata_sync.py | test_shipped_version_is_above_the_version_it_replaces | 5 | duplicate | mutations ver-downgrade | test_adversarial_version_metadata_sync.py::test_changelog_top_entry_is_the_shipped_version; test_adversarial_version_metadata_sync.py::test_no_readme_states_a_loom_code_version_other_than_the_manifest |
| test_adversarial_version_metadata_sync.py | test_no_operative_file_still_carries_the_previous_version | 28 | cannot-fail | It searches only for the fixed old version 3.7.2; the current version is 3.117.0, so a file left at the real previous version passes. ver-stale-previous mutation (3.116.0 in the contract manifest) is missed; it fails only if someone writes 3.7.2 again | - |
| test_adversarial_case_count_scan.py | * | 70 | duplicate | mutations count-ormore, count-minimum-of, count-not-fewer | test_adversary_protocol.py::test_case_counts_reads_every_wording_synthetic; test_adversary_protocol.py::test_case_counts_reads_every_wording_synthetic; test_adversary_protocol.py::test_case_counts_reads_every_wording_synthetic |
| test_adversarial_decision_point_one_restatements.py | test_detector_qualified_example_accepted, test_detector_unqualified_example_rejected | 0 | cannot-fail | kept: self-test of a detector that a kept test still uses (tests-standard section 5) | - |
| test_adversarial_product_one_way_door_without_spec.py | test_detector_affirmative_example_accepted, test_detector_negated_example_rejected, test_detector_rejects_shared_negation_words | 0 | cannot-fail | kept: self-test of a detector that a kept test still uses (tests-standard section 5) | - |
| test_adversarial_no_program_beside_stored.py | test_finalizeReview_noProgramBesideStoredRedProbe_refused | 14 | duplicate | mutations noprogram-finalize-and-unsupplied | test_selection_finalize.py::test_a_no_program_outcome_needs_a_reason_and_no_program |
| test_adversarial_evidence_drift.py | test_publication_damaged_rejected | 29 | duplicate | mutations cov-dup-row, ident-off, cov-off | test_evidence_drift_guards.py::test_coverage_fails_and_names_a_duplicated_line; test_verification_status.py::test_evidence_revalidation_reads_the_selected_tree; test_selection_finalize.py::test_mechanical_verification_without_a_report_keeps_evidence_boundaries; test_verification_status.py::test_evidence_revalidation_reads_the_selected_tree |
| test_adversarial_evidence_drift.py | test_compatibility_existingv2_accepted | 11 | duplicate | mutations legacy-v2 | test_verification_status.py::test_historical_v2_and_complete_extension_keep_exact_shapes |
| test_adversarial_evidence_drift.py | test_finalization_mechanical_accepted | 10 | duplicate | mutations mechanical-report | test_selection_finalize.py::test_mechanical_verification_without_a_report_keeps_evidence_boundaries |
| test_adversarial_blocked_publish_routes.py | test_probe_routes_are_not_appended_twice, test_probe_land_always_reports_a_countable_attestation_count | 23 | duplicate | mutations land-reason-text, land-unidentified | test_adversarial_blocked_publish_routes.py::test_probe_land_refusal_keeps_rule_exit_and_reason_prefix; test_adversarial_blocked_publish_routes.py::test_probe_land_refusal_keeps_rule_exit_and_reason_prefix; test_ship_worktree_merge.py::test_merge_on_a_branch_that_adds_nothing_is_unidentified |
| test_adversarial_blocked_publish_routes.py | test_probe_no_gate_assertion_sees_a_gate_marked_second_copy, test_probe_first_copy_alone_would_still_have_missed_it, helpers: _document_with_the_rule_inside_a_gate | 44 | duplicate | mutations ship-locator-first | test_ship_station_text.py::test_gate_marked_locator_sees_a_second_gate_marked_copy |
| test_adversarial_blocked_publish_routes.py | test_probe_ship_station_carries_no_gate_marker_at_all | 5 | duplicate | mutations ship-gate-marker | test_check_mechanisms.py::test_real_repo_checks_are_green |
| test_adversarial_blocked_publish_routes.py | test_probe_gate_open_marker_grammar_is_narrow | 0 | cannot-fail | kept: self-test of a detector that a kept test still uses (tests-standard section 5) | - |
| test_adversarial_blocked_publish_routes.py | test_probe_landed_fixture_builds_the_refs_a_real_clone_builds, helpers: _already_landed_branch | 118 | cannot-fail | It tests a repository builder in this file that no other test uses. Only git and the test's own builder run | - |
| test_adversarial_blocked_publish_routes.py | test_probe_publish_refuses_the_same_naked_body | 11 | duplicate | mutations body-fault | test_loom_publish.py::test_bad_body_without_attestation_refused_before_push_naming_heading; test_loom_publish.py::test_contextual_body_gate_ignores_headings_inside_html_comments |
| test_adversarial_blocked_publish_routes.py | test_probe_scoping_dash_hides_a_promise_placed_after_it | 21 | cannot-fail | It compares fixed sentences inside the test. No product file is read | - |
| test_adversarial_close_out_registered_phrase_gate.py | * | 37 | duplicate | mutations closeout-flow-arrow, closeout-flow-short-arrow | test_land_close_out.py::test_land_close_out_refuses_each_recorded_blocker; test_land_close_out.py::test_wrapped_na_reason_is_not_called_a_flow; test_land_close_out.py::test_land_close_out_refuses_each_recorded_blocker; test_land_close_out.py::test_wrapped_na_reason_is_not_called_a_flow |
| test_adversarial_sync_trunk_rebase.py | test_sync_ignoredhistory_succeeds | 17 | duplicate | mutations sync-touch-local-nofallback | test_sync_trunk.py::test_rebase_failing_without_conflict_falls_back_to_merge; test_sync_trunk.py::test_unpushed_branch_touching_local_ignored_file_merges_and_keeps_it |
| test_adversarial_sync_trunk_rebase.py | test_sync_otherremote_keepscommits | 22 | duplicate | mutations sync-push-both | test_sync_trunk.py::test_branch_with_configured_upstream_merges; test_sync_trunk.py::test_commits_pushed_under_other_name_merge |
| test_adversarial_sync_trunk_rebase.py | helpers | 20 | duplicate | setup and imports used only by the duplicate tests above | see those rows |
| test_adversarial_language_anchor_compact_summary.py | * | 56 | duplicate | mutations lang-event, lang-detect | test_language_anchor_hook.py::test_machine_artifact_clause_kept; test_language_anchor_hook.py::test_en_ko_fr_transcripts_get_same_text; test_language_anchor_hook.py::test_text_asks_for_user_language_and_script |
| test_check_mechanisms_adversarial.py | test_check_mechanisms_distinct_workflow_hook_counted | 7 | duplicate | mutations mech-workflow | test_check_mechanisms.py::test_hooks_include_loom_workflow_codex_manifest; test_check_mechanisms.py::test_hooks_include_loom_workflow_manifest |
| test_adversarial_plugin_root_marker.py | test_pluginrootlint_bare_token_flags | 3 | duplicate | mutations cite-token-off | test_adversarial_plugin_root_marker.py::test_pluginrootlint_marker_in_unrelated_sentence_flags; test_adversarial_plugin_root_marker.py::test_pluginrootlint_marker_only_in_code_fence_flags |
| test_adversarial_plugin_root_marker.py | test_pluginrootlint_wrapped_marker_accepted, test_pluginrootlint_affirmative_fallback_example_accepted | 7 | duplicate | mutations cite-no-lower, cite-no-wrap, cite-always-flag | test_adversarial_plugin_root_marker.py::test_pluginrootlint_live_runtime_markdown_outside_scope_carries_fallback; test_check_contract_citations.py::test_checker_exits_0_against_the_current_tree; test_adversarial_plugin_root_marker.py::test_pluginrootlint_live_runtime_markdown_outside_scope_carries_fallback; test_check_contract_citations.py::test_checker_exits_0_against_the_current_tree |
| test_adversarial_bare_script_lint.py | test_bare_script_rule_capitalised_prose_not_flagged | 8 | duplicate | mutations cite-bare-ignorecase | test_check_contract_citations.py::test_bare_python3_scripts_command_flagged |
| test_adversarial_bare_script_lint.py | test_bare_script_rule_anchored_or_other_tool_not_flagged | 15 | duplicate | mutations cite-bare-nolookbehind, cite-bare-anchored | test_check_contract_citations.py::test_skill_dir_anchored_command_not_flagged; test_check_contract_citations.py::test_checker_exits_0_against_the_current_tree; test_check_contract_citations.py::test_live_contracts_run_bundled_scripts_from_skill_dir |
| test_adversarial_bare_script_lint.py | test_bare_script_scan_python_docstring_outside_scope | 7 | duplicate | mutations cite-scope-py | test_check_contract_citations.py::test_checker_exits_0_against_the_current_tree |

### Kept batch A entries

- test_probes_language_policy.py :: test_ProbenameHelper_SyntheticParagraphs_Discriminates (25 lines). kept: self-test of a detector that a kept test still uses (tests-standard section 5).
- test_probes_language_policy.py :: test_cjkdetector_hidden_caught (20 lines). kept: self-test of a detector that a kept test still uses (tests-standard section 5).
- test_adversarial_decision_point_one_restatements.py :: test_detector_qualified_example_accepted, test_detector_unqualified_example_rejected (6 lines). kept: self-test of a detector that a kept test still uses (tests-standard section 5).
- test_adversarial_product_one_way_door_without_spec.py :: test_detector_affirmative_example_accepted, test_detector_negated_example_rejected, test_detector_rejects_shared_negation_words (31 lines). kept: self-test of a detector that a kept test still uses (tests-standard section 5).
- test_adversarial_blocked_publish_routes.py :: test_probe_gate_open_marker_grammar_is_narrow (11 lines). kept: self-test of a detector that a kept test still uses (tests-standard section 5).

Also kept outside batch A: test_rehearseProbes_probeReadsLocalMain_reportsFailedAndExitsNonZero, the survivor for W1-01, and the named-pipe test in test_adversarial_blocked_publish_routes.py (no timeout; out of scope).

### Checks

- Follow-up commit: test_run_headers_carry_status_ok_model_sonnet_and_correct_prompt_hash (class protects, not batch A) was deleted in 08c58cb4b by mistake and is restored; mutation answer-format-dropped fails it in all 4 cases (rm2/answer.jsonl). The assertion added to test_coldread_role_split.py is removed; that file is unchanged.
- rm2/compare.py compared all 132 test functions still deleted with the inventory: every one is a batch A row. No removed helper is still used in its file.
- docs/migration/*.json cites loom-code/scripts/test_probes_cumulative_boundary_reassessment.py. The only reader of docs/migration in code is _migration_history.py, which opens commit-map.tsv; no code reads the citation.
- waiver-deleted (the deletion rule alone) was caught by no test before this change either.

## W1-03 removal record

Commit 5b79c868b. Every mutation below was rerun on the branch after #255 and #256
(pre.log, before deletion) and again on the committed result without the deleted
files (post.log), so each named survivor is a kept test that still fails.
Line counts are the inventory's; the measured change is 685 deleted, 27 added.

Paths: FP = claude-only/file-preview/tests, LD = loom-design/tests, LV = loom-workflow/tests/loom-visualization,
LS = loom-workflow/tests/scripts, LW = loom-workflow/tests.

### Deleted

| file | test | lines removed | class | mutation or reason | surviving test that fails |
|---|---|---|---|---|---|
| FP/probe-linkify-cjk-adjacent.unit.ts | * | 13 | duplicate | T1 linker rejects CJK before a reference | refs.unit.ts detected-ref-linked-at-detection-boundaries |
| FP/probe-preview-binary-late-nul.unit.ts | * | 14 | duplicate | T2 NUL searched in the first 8000 characters only | preview.unit.ts non-markdown with its first NUL past 8000 chars is binary |
| FP/probe-preview-markdown-nul.unit.ts | * | 13 | duplicate | T3 NUL makes Markdown binary | preview.unit.ts markdown with a NUL renders as markdown with NULs removed |
| FP/probe-refs-cjk-prose.unit.ts | * | 28 | duplicate | T4 no CJK separators; T5 hash line reference needs a space | refs.unit.ts bare paths in CJK prose are isolated...; line refs whose path has CJK characters |
| LD/spec/test_adversarial_idea_offer_returning_brief.py | test_new_idea_offer_returning_brief_skips_offer | 3 | duplicate | I1 sentence removed; I2 sentence negated | test_capture_intent_contract.py::test_returning_brief_skips_only_the_offer (file changed by #255, rechecked) |
| LD/spec/test_adversarial_idea_offer_returning_brief.py | test_affirms_returning_brief_synthetic_affirmative_accepted, ..._negated_rejected | 6 | cannot-fail | I1 and I2 leave both green; their matcher is private to this file and its only user is the duplicate above, so no kept test uses it | - |
| LD/spec/test_adversarial_idea_offer_returning_brief.py | helpers | 26 | duplicate | no user left | - |
| LV/test_adversarial_ascii_connectors.py | test_align_parallel_trunks_misaligned_flagged | 4 | duplicate | C3 | test_ascii_checks.py::test_ascii_broken_pipe_flagged_with_line_col |
| LV/test_adversarial_boxed_dag.py | test_adjacent_ascii_arrows_correct_fanout_reports_no_drift | 3 | duplicate | B3 | test_ascii_checks.py::test_prose_pipe_over_v_word_no_issue |
| LV/test_adversarial_boxed_dag.py | test_boxed_node_empty_body_in_layer_reports_drift | 3 | duplicate | B2, B2b | test_ascii_checks.py::test_side_by_side_boxes_each_checked_in_its_own_columns |
| LV/test_adversarial_probes.py | test_detect_client_cwd_in_vault_without_target_reports_null | 11 | duplicate | D7 | test_detect_client.py::test_detect_client_cwd_in_vault_without_target_reports_null |
| LV/test_adversarial_probes.py | test_detect_client_hostile_env_mermaid_never_true | 12 | duplicate | D1b, D1c | test_detect_client.py::test_claude_code_cli_env_mermaid_false; ::test_unrecognised_env_falls_back_table_ascii |
| LV/test_adversarial_probes.py | test_detect_client_obsidian_plain_file_not_vault | 4 | duplicate | D4 | test_detect_client.py::test_obsidian_file_not_directory_is_not_vault |
| LV/test_adversarial_probes.py | test_render_cot_html_leftover_heading_inside_tag_detected | 3 | duplicate | R5 | test_loom_visualization_page_scripts.py::test_fail_loud_writes_no_file |
| LV/test_adversarial_probes.py | test_validate_mermaid_indented_bad_fence_fails | 4 | duplicate | V4 (V3, indented fences ignored, leaves it green) | mermaid-validator-negative.sh |
| LV/test_adversarial_probes.py | test_width_table_check_off_by_one_padding_flagged | 5 | duplicate | G3 | test_ascii_checks.py::test_cjk_row_sized_by_char_count_is_flagged |
| LV/test_adversarial_probes.py | test_width_table_combining_only_label_stays_aligned | 5 | duplicate | G1 | test_ascii_generators.py::test_mixed_cjk_jp_en_table_lines_share_one_display_width |
| LV/test_adversarial_probes.py | test_width_table_long_cjk_label_stays_aligned | 5 | duplicate | G1 | test_ascii_generators.py::test_mixed_cjk_jp_en_table_lines_share_one_display_width |
| LS/test_adversarial_description_ab_probes.py | test_decide_equal_and_zero_counts_hold | 5 | cannot-fail | frozen target: reads run_ab.py of closed change 2026-09-14-loom-visualization-description-trigger, shipped in no plugin | - |
| LS/test_adversarial_description_ab_probes.py | test_parse_stream_empty_file_reports_error | 5 | cannot-fail | same frozen target | - |
| LS/test_adversarial_description_ab_probes.py | test_parse_stream_malformed_invocation_line_reports_error | 5 | cannot-fail | same frozen target | - |
| LS/test_adversarial_description_ab_probes.py | test_parse_stream_near_miss_skill_names_not_counted | 16 | cannot-fail | same frozen target | - |
| LS/test_adversarial_description_ab_probes.py | test_parse_stream_truncated_before_result_reports_error | 5 | cannot-fail | same frozen target | - |
| LS/test_adversarial_description_ab_probes.py | test_parse_stream_wrong_type_input_not_silent_invoke | 9 | cannot-fail | same frozen target | - |
| LS/test_adversarial_description_ab_probes.py | test_report_errored_b_session_holds | 15 | cannot-fail | same frozen target | - |
| LS/test_adversarial_description_ab_probes.py | test_set_output_case_variant_of_old_change_refused | 7 | cannot-fail | same frozen target | - |
| LS/test_adversarial_description_ab_probes.py | helpers for run_ab | 17 | cannot-fail | no user left | - |
| LS/test_adversarial_description_ab_probes.py | test_render_description_blank_line_paragraph_is_rendered | 8 | duplicate | Z3 | tests/test_loom_skill_description_catalog.py::test_description_block_scalar_keeps_text_after_blank_line |
| LS/test_adversarial_hook_probes.py | test_visualization_card_huge_installed_json_prints_full_card | 6 | duplicate | K2 | test_visualization_card_hook.py::test_not_installed_prints_full_card |
| LS/test_adversarial_hook_probes.py | test_visualization_card_missing_assets_exits_zero_valid_json | 7 | duplicate | K8 | test_visualization_card_hook.py::test_unreadable_card_exits_zero_with_empty_context |
| LS/test_adversarial_visualization_card_hosts.py | test_visualization_card_codex_assets_missing_empty_context_exit0 | 9 | duplicate | K8 | test_visualization_card_hook.py::test_unreadable_card_exits_zero_with_empty_context |
| LS/test_adversarial_visualization_card_hosts.py | test_visualization_card_codex_hooks_json_command_uses_plugin_root | 19 | duplicate | X6, X6b, X6c, also X6d, X6e, X6f | tests/test_loom_plugin_install_layout.py::test_codex_manifest_points_at_prompt_submit_card_hook |
| LS/test_adversarial_visualization_card_hosts.py | test_visualization_card_codex_manifest_hooks_path_resolves | 7 | duplicate | X7; X7c (Claude hook passes --host=codex) | tests/test_loom_plugin_install_layout.py::test_codex_manifest_points_at_prompt_submit_card_hook; ::test_claude_selects_only_hooks_json |
| LS/test_adversarial_visualization_card_hosts.py | test_visualization_card_codex_toolkit_active_full_card_only_key | 6 | duplicate | X1; X2 | tests/test_loom_plugin_install_layout.py::test_codex_card_falls_back_to_full_card[toolkit-enabled]; ::test_codex_manifest_points_at_prompt_submit_card_hook |
| LW/test-adversarial-agy-skill-folder.sh | test_skillfolder_dot_segment_nested_denies | 8 | duplicate | P8 (P1, no path clean-up, leaves it green) | test-agy-validate-skill-folder.sh nested-skill-subfolder-write-denied |
| LW/test-adversarial-agy-skill-folder.sh | test_skillfolder_trailing_slash_after_skills_nested_denies | 8 | duplicate | P8 (P1 leaves it green) | test-agy-validate-skill-folder.sh nested-skill-subfolder-write-denied |
| tests/test_adversarial_agy_rule_sync.py | test_agy_rule_all_check_and_single_check_agree_on_drift | 20 | duplicate | S7; S7b | test_sync_codex_manifests.py::test_agy_rule_only_for_mapped_plugin; ::test_drifted_agy_rule_fails_check |
| tests/test_adversarial_agy_rule_sync.py | test_agy_rule_sync_preserves_codex_hooks_key | 13 | duplicate | S9 | test_sync_codex_manifests.py::test_all_eligible_codex_manifests_in_sync |
| tests/test_adversarial_agy_sync.py | test_drifthook_claude_side_edit_with_root_drift_blocks | 8 | duplicate | Y10 | tests/hooks/test_check_codex_manifest_drift.py::test_drift_message_names_both_manifests_on_agy_root_drift |
| tests/test_adversarial_agy_sync.py | test_syncagy_extra_key_single_plugin_check_fails | 7 | duplicate | Y2 | test_sync_codex_manifests.py::test_root_manifest_extra_key_is_drift |
| tests/test_adversarial_agy_sync.py | test_syncagy_generated_root_manifest_carries_only_agy_fields | 5 | duplicate | Y1 | test_sync_codex_manifests.py::test_root_manifest_generated_and_validates |
| tests/test_adversarial_agy_sync.py | test_syncagy_missing_root_all_check_fails_single_plugin_passes | 9 | duplicate | Y7; Y7b | test_sync_codex_manifests.py::test_check_exits_zero_when_synced; ::test_all_check_fails_on_drifted_or_missing_root_manifest |
| tests/test_adversarial_flatness_committed_nested_missed.py | test_flatness_committed_nested_path_fails[node-modules, leading-newline-name, dangling-symlink] | 3 | duplicate | F1; F1c; F1e | test_skill_folder_flatness.py::test_nested_path_fails[force-added-ignored-dir]; [newline-leading-name]; ::test_committed_symlink_fails_from_index_without_folder |
| tests/test_adversarial_flatness_nested_repository_missed.py | * | 58 | duplicate | F2c | test_skill_folder_flatness.py::test_nested_git_repository_fails |
| tests/test_adversarial_flatness_non_plugin_false_alarm.py | * | 32 | duplicate | F3 | test_skill_folder_flatness.py::test_flat_ignored_and_non_plugin_paths_pass |
| tests/test_adversarial_flatness_removed_still_fails.py | * | 50 | duplicate | F4 | test_skill_folder_flatness.py::test_nested_path_fails |

The four flatness rows are self-tests of the flat-folder check. The check keeps its
own self-tests in test_skill_folder_flatness.py, which are the survivors named.

### Batch A entries kept

Known defect that only this test catches:

- LS/test_adversarial_hook_probes.py `test_visualization_card_hostile_stdin_prints_one_card` (5 lines).
  Mutation K9b: the Claude path exits when stdin `cwd` is not a string. Only the
  `{"cwd": 123}` row fails. The inventory's survivor runs the Codex path only.
- LS/test_adversarial_visualization_card_hosts.py `test_visualization_card_claude_default_matches_base_bytes`
  (11 lines) and its helper `_base_hook` (10 lines). Mutation Z7: garbage stdin falls to the full card
  instead of the coexist card while the toolkit is active. Only the `garbage-coexist` row fails.
- LW/test-adversarial-agy-skill-folder.sh `test_skillfolder_hostile_stdin_exits_zero_with_json` (13 lines).
  Mutation P10: a relative path without a workspace gets exit 1 and no answer. Only this test fails.

Self-test of a detector that a kept test still uses:

- tests/test_readme_navigation_adversarial.py `test_backlinks_localized_rejectmissing` (20 lines) and
  helpers (34 lines). Mutation N1b: the back-link check reads English pages only. Only this test
  fails. The product itself is covered (N1, N3, N4 also fail test_readme_navigation.py).

### Entries deleted that only guarded another test

None. The one entry of this kind, the back-link test above, is kept.
