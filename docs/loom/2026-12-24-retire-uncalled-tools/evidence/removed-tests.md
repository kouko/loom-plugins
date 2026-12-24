# Removed tests of the two retired tools

Ten test files with 84 test functions were deleted together with
`loom-code/scripts/coldread_role_split.py` (571 lines) and
`loom-code/scripts/rehearse_probes.py` (410 lines). The test files had 2,974
lines, so 3,955 lines went in total.

- 79 functions test only the tool itself.
- 5 functions test something else, wholly or in part. They are listed first.

## Tests about something else

| Test | Subject | Kept coverage | Decision and reason |
|---|---|---|---|
| `test_arm_b_taken_adversary_positioning_paragraph_unchanged_since_measurement` | The "You own" paragraph of `loom-code/agents/adversary.md`, still in use | None before this change | Deleted after `test_adversary_leaves_other_roles_findings_to_their_owner` was added to `loom-code/tests/test_adversary_protocol.py`. The rule that matters is kept: without it a finding can be missing where its owner's work is judged. The word-for-word comparison with the 2026-09 text is gone, so other sentences of the paragraph may be reworded freely. Reversing or removing them is no longer noticed either, for example the rules against judging design, against describing a probe without running it, and on who probes boundaries. Accepted: the old test failed on any change of the text, reworded or reversed, and reviewers read contract changes. |
| `test_readme_paragraph_numbers_agree_with_current_adversary_summary` | Two measured fractions quoted in `docs/loom/README.md`, and the empty `systematic` lists of two committed summaries | None | Deleted. It guards explanation and history; a wrong figure there changes no result, data, consent or gate. |
| `test_readme_role_section_has_three_way_paragraph` | A paragraph of `docs/loom/README.md` and the measurement record in the 2026-09-04 intent | None | Deleted for the same reason: explanation and history only. |
| `test_run_headers_carry_status_ok_model_sonnet_and_correct_prompt_hash` | The committed headers and prompt hash of the 2026-09 baseline runs (four cases) | None | Deleted. Recomputing the hash needs `build_prompt` of the retired tool. The committed evidence stays unchanged. |
| `test_defaultPaths_ownProbeOnly_excludesAnIgnoredCopyAndAWorktreesFiles` | The tool's default file list, and through it `repository_files` in `loom-code/scripts/repo_files.py`, still in use | `test_gitignored_file_is_absent` and `test_nested_linked_worktree_contributes_nothing` in `loom-code/tests/test_repo_files.py` | Deleted. Both kept tests were shown to fail on the matching defect; see the mutation results. |

## Tests of `coldread_role_split.py`

All of these test the tool itself.

### `test_coldread_role_split.py`

| Tool function | Tests | What they checked |
|---|---|---|
| `score`, `parse_response` | `test_score_counts_labels_per_item_and_flags_systematic`, `test_parse_response_unparsed_line_never_scored_correct`, `test_role_reviewer_maps_expected_owners_to_labels`, `test_role_adversary_maps_expected_owners_to_labels_symmetric`, `test_score_rejects_noncontiguous_fixture_item_numbers`, `test_score_empty_responses_list_does_not_crash`, `test_systematic_never_fires_below_floor_of_three` | Label counts, the owner mapping per role, invalid fixtures, empty input and the three-run floor |
| `main`, run files and summary | `test_main_writes_run_files_with_command_line_and_summary`, `test_main_cli_timeout_expired_continues_loop`, `test_main_records_nonzero_returncode_as_error_and_counts_failed_runs`, `test_all_runs_failing_scores_n_zero_without_crashing`, `test_main_all_runs_ok_is_complete_and_exits_zero` | Written files, failed and timed-out runs, exit codes |
| `main`, bad input | `test_main_cli_runs_zero_exits_2`, `test_main_cli_missing_claude_binary_exits_2`, `test_main_out_existing_file_and_missing_contract_exit_two`, `test_main_noncontiguous_fixture_exits_two_at_load` | Exit code 2 before any run |
| `main --resume` | `test_main_cli_resume_skips_existing_run_files`, `test_main_resume_rejects_mismatched_header_field`, `test_main_resume_error_status_header_reruns_not_scored_as_resumed`, `test_main_resume_empty_body_no_status_line_reruns` | Which earlier run files are reused |
| `run_once` | `test_run_once_sends_prompt_on_stdin_not_argv`, `test_run_once_docstring_cites_captured_help_evidence` | The tool's own prompt delivery and docstring. The reviewer adapter, still in use, has its own check of the arguments and stdin: `test_run_attempt_valid_output_passes_through_once` in `loom-code/tests/test_claude_reviewer.py` |

### Other cold-read files

| File | Tool function | Tests | What they checked |
|---|---|---|---|
| `test_probes_coldread_abuse_coldread_run_status.py` | `main`, run status | `test_summary_extra_failing_run_changes_only_status_fields_and_exit_code`, `test_run_header_status_line_present_for_ok_and_error`, `test_systematic_floor_applies_to_scored_n_not_attempted` | Failed runs never enter the score |
| `test_probes_coldread_abuse_coldread_run_status.py` | `main --resume` | `test_resume_legacy_error_body_reruns_and_overwrites`, `test_resume_status_ok_header_skips_rerun` | Only a good run is reused |
| `test_probes_coldread_abuse_coldread_runner.py` | `main` | `test_main_runs_negative_exits_2_without_calling_subprocess`, `test_main_existing_run_dir_without_resume_exits_2_preserves_file`, `test_main_command_header_never_leaks_contract_text_but_hash_matches` | Bad run count, no overwriting of the tool's own output, header content |
| `test_probes_coldread_abuse_coldread_runner.py` | `build_prompt` | `test_build_prompt_includes_all_item_texts_verbatim_in_order`, `test_build_prompt_never_leaks_expected_owner_sentinel`, `test_build_prompt_hostile_format_chars_roundtrip_unchanged` | Prompt content |
| `test_probes_coldread_abuse_coldread_scoring.py` | `parse_response` | `test_parse_response_empty_string_all_unparsed`, `test_parse_response_item_number_past_n_items_ignored`, `test_parse_response_duplicate_item_number_keeps_first_occurrence`, `test_parse_response_markdown_bolded_label_strips_asterisks`, `test_parse_response_cjk_noise_around_label_token_still_parses`, `test_parse_response_colon_and_paren_separators_after_number`, `test_parse_response_zero_n_items_returns_empty_dict` | Answer-line parsing |
| `test_probes_coldread_abuse_coldread_scoring.py` | `score` | `test_score_systematic_exactly_5_of_10_same_wrong_label_included`, `test_score_systematic_5_of_10_wrong_split_evenly_excluded`, `test_score_systematic_4_of_10_wrong_excluded_below_wrong_threshold`, `test_score_invalid_role_raises_value_error`, `test_score_fixture_missing_items_key_raises_rather_than_silently_scoring` | Thresholds and invalid input |
| `test_probes_coldread_abuse_coldread_wave1.py` | `parse_response` | `test_parse_response_items_in_reverse_order_still_parse_correctly`, `test_parse_response_article_prefixed_label_is_unparsed_not_crash`, `test_parse_response_bare_possessive_label_without_article_parses` | Answer-line parsing |
| `test_probes_coldread_abuse_coldread_wave1.py` | `main --resume` | `test_main_resume_body_containing_header_sentinel_still_splits_correctly` | Splitting header and body |
| `test_probes_coldread_abuse_coldread_wave1_fix.py` | `run_once`, `main` | `test_run_once_frontmatter_prompt_delivered_on_stdin_not_argv`, `test_main_command_header_names_stdin_delivery_with_prompt_sha` | The tool's own prompt delivery and its record |

`test_probes_coldread_abuse_coldread_branch_end.py` (three tests) and
`test_probes_coldread_readme_role_section_has_three_way_paragraph.py` (one
test) are covered completely by the first table.

## Tests of `rehearse_probes.py`

All of these test the tool itself.

| File | Tool function | Tests | What they checked |
|---|---|---|---|
| `test_probes_rehearsal_abuse_rehearse_probes.py` | Clone shape | `test_rehearseProbes_probeReadsLocalMain_reportsFailedAndExitsNonZero`, `test_rehearseProbes_dirtyWorkingTree_cloneCarriesOnlyTheHeadCommit`, `test_rehearseProbes_freshClone_isFullHistoryDetachedWithoutLocalTrunk`, `test_rehearseProbes_trunkNamedMaster_dropsTheLocalMasterRef`, `test_rehearseProbes_defaultRun_leavesNoCloneBehind`, `test_rehearseProbes_repoPathHasSpacesAndNonAscii_rehearsesCleanly` | The clone matches a CI checkout and is removed afterwards |
| `test_probes_rehearsal_abuse_rehearse_probes.py` | Bad input | `test_rehearseProbes_missingTestPath_failsLoudlyNamingThePath`, `test_rehearseProbes_repoIsNotAGitRepository_failsLoudlyNamingThePath`, `test_rehearseProbes_repoIsBare_failsLoudlyNamingThePath`, `test_rehearseProbes_testPathEscapesTheRepo_failsLoudlyNamingThePath` | The tool fails and names the path. These read git directly in the tool, not through `repo_files.py` |
| `test_probes_rehearsal_abuse_rehearse_probes.py` | Command line and report | `test_rehearseProbes_helpFlag_exitsZeroNamingEveryArgument`, `test_rehearseProbes_noPositionalPaths_expandsOnlyTheProbeGlob`, `test_rehearseProbes_failureAndSkipTogether_exitsNonZeroAndListsBoth`, `test_rehearseProbes_onlySkips_exitsZeroAndListsTheSkip`, `test_rehearseProbes_pytestMissingFromInterpreter_reportsInsteadOfSwallowing` | Help, default files, exit code and listing |
| `test_rehearse_probes.py` | Clone and report | `test_repoWithNoOriginRemote_keptClone_growsAnOriginPointingAtTheSourceRepo`, `test_multipleSkips_headerCountMatchesListedLines`, `test_oneFailureNoSkip_headersCountBoth`, `test_rehearseProbes_underPython311_doesNotRaiseTypeErrorOnTheTempfileDeleteKeyword`, `test_cloneRun_carriesTheNestedMarker_soCloneAndRunProbesCanSkip` | Clone origin, counts, Python 3.11, the nesting marker |
| `test_rehearse_probes.py` | `_parse_junit` | `test_parseJunit_missingFile_returnsEmptyLists`, `test_parseJunit_malformedXml_returnsEmptyListsInsteadOfRaising`, `test_parseJunit_realReport_reconstructsNodeidsFromClassnameWhenFileAttrAbsent` | Reading the pytest report |
| `test_rehearse_probes.py` | Run without git | `test_archiveExtractWithoutGit_skipsExplicitlyNamingTheReason_andExitsZero`, `test_genuineRepositoryWithNoRepoFlag_stillRehearses_andNeverSkips`, `test_genuineRepositoryGitRefusesForDubiousOwnership_failsInsteadOfSkipping`, `test_genuineRepositoryGitNotOnPath_failsInsteadOfSkipping`, `test_linkedWorktreeSubdirectoryGitRefuses_failsInsteadOfSkipping` | The tool's own `.git` marker check: skip without a repository, fail when git fails. `repo_files.py` never made this distinction and says so |

Both files also held small test functions inside strings, which the tool ran
in temporary repositories. They are input data, not tests of this project:
`test_localMainProbe_readsLocalMainRef_findsTheReadme`,
`test_cloneShape_freshRehearsalClone_matchesCiCheckout`,
`test_cloneShape_trunkNamedMaster_dropsTheLocalMasterRef`,
`test_cloneContent_dirtyWorkingTree_carriesOnlyCommittedState`,
`test_greenProbe_nothingHostile_passes`, `test_redProbe_nothingHostile_fails`,
`test_mixedFile_deliberateFailure_fails`,
`test_mixedFile_deliberateSkip_skips`, `test_twoSkips_first_skips`,
`test_twoSkips_second_skips`, `test_twoSkips_third_passes`,
`test_marker_is_set_inside_the_rehearsal_clone`, `test_onlySkip`, `test_ok`,
`test_red`, `test_own`, `test_ignored` and `test_stowaway`.

## Mutation results

Each mutation ran in a scratch clone. The text to replace matched exactly
once, the file changed, and the original was restored after each run.

### The adversary's scope rule

Test: `test_adversary_leaves_other_roles_findings_to_their_owner`.
"Reviewer rule" is the clause on omission, overclaim and contradiction;
"implementer rule" is the clause on a positive, executable RED.

| Change to `loom-code/agents/adversary.md` | Result |
|---|---|
| None | green |
| Reviewer rule removed; implementer rule removed | red, red |
| "belongs to you", in each rule | red, red |
| "is yours", in each rule | red, red |
| "never to the reviewer"; "never to the implementer" | red, red |
| "never go to the reviewer" | red |
| Reviewer rule given to the implementer; implementer rule given to the reviewer | red, red |
| Omission, overclaim or contradiction dropped, one at a time | red, red, red |
| "An omission is yours." added after the correct rule | red |
| Harmless: "belong to the reviewer"; "goes to the implementer"; two sentences instead of a semicolon; other order of the three findings | green, green, green, green |
| Only the lead-in changed, "Not yours either:" to "Yours too:" | green |

The last row is a known limit. The clauses after the lead-in still name the
right owner, so the text contradicts itself, and the test does not notice.

The attack after the removal found the limit to be wider. Also green: a
qualifier after the right owner ("except in a small change", "only after the
adversary attacks them") and an added contradiction that does not repeat the
finding's name ("Attack all of these yourself as well."). Also red, although
harmless: "go to the reviewer, not to you", "are the reviewer's to
reconcile", "Leave omission ... to the reviewer" and RED in backticks. A
longer word list would not close this, so reviewers have to notice it.

### The file listing in `repo_files.py`

Tests: the 19 tests of `loom-code/tests/test_repo_files.py`.

| Change | Result |
|---|---|
| None | 19 passed |
| `--exclude-standard` removed, so ignored files are listed | `test_gitignored_file_is_absent` fails |
| The regular-file filter removed, so a nested worktree entry is listed | `test_nested_linked_worktree_contributes_nothing` and `test_staged_but_deleted_path_is_not_returned` fail |

## Reference search

Searched in all tracked files after the removal: `coldread_role_split`,
`rehearse_probes`, `REHEARSE_PROBES_NESTED`, `COLDREAD_CLAUDE_BIN` and the
names of the deleted test files.

| Place | Matches |
|---|---|
| Programs, tests, CI files, skills and agent contracts | None, imports included |
| `loom-code/CHANGELOG.md` | Four lines of release history |
| Dated change folders and intents under `docs/loom/` | History, and this change's own files. The frozen programs in `docs/loom/2026-09-04-adversary-three-way-attribution-measured/evidence/probes/` import the retired tool, so running them again needs it restored from git history; nothing runs them today |
| `docs/skill-dogfood/` | Copies of `repo_files.py` and logs in recorded runs |
| `docs/loom/memory/` | None in the working tree at the time of the search; task W1-02 edits these lessons |

`loom-code/scripts/claude_reviewer.py` and `loom-code/scripts/repo_files.py`
named the tools only in docstrings. Both now state the fact itself; no code
changed.
