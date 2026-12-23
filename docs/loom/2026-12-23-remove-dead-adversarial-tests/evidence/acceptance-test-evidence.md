# Remove duplicate and dead adversarial tests — acceptance test evidence

Tried on 2026-12-23, in a clean copy of the project at d8ac5722a6dc74ce0b41ba5161ed5ae88acb3ec5.

Setup: fresh clones of the tested commit and of trunk c46a4847b (an ancestor of the tested commit, so the diff
between them is this change). Python packages came from `requirements-package-tests.lock`, installed offline with uv;
pytest 9.1.1. Each defect below was applied in its own scratch clone. No network, no agent CLI, each run limited to
200 seconds, at most four at once. The complete suite was not run by the tester.

Unmutated baseline at the tested commit, all green: 435 + 203 + 97 pytest tests (3 skipped) over 18 files, and 93
file-preview unit tests.

## 1. 被刪除的測試全部在盤點清單的 A 批（重複，或已不可能失敗）；其他批次的測試都保留。
- How I tried it: an own read-only script parsed every Python and shell test under the five test roots in both clones,
  listed functions present only in trunk, and looked each up in the inventory by file and name (`*` rows match the
  whole file). A second script compared the pytest ids collected in both clones, to see lost table rows.
- What came back:
  - 203 test functions gone, all in Batch A. None from Batch B, Batch D or "Protects or unsure".
  - Every deleted file, the 4 file-preview `probe-*.unit.ts` files included, has only Batch A rows.
  - Ids: 4,684 at trunk, 4,447 at the tested commit; 283 gone, 46 added.
  - 12 gone ids belong to surviving functions. Most only changed name or number because rows were added. The
    `pycache` row of `test_flatness_committed_nested_path_fails`, outside Batch A, survives as the function's only case.
  - Some kept tests outside Batch A were edited. The edits read (probe cap, bare-script lint, blocked publish routes)
    add cases or widen them; the others were checked only through the collected ids and the runs below.
- Limit: collecting `loom-workflow/tests` as one folder gives 4 collection errors in both clones. The function
  comparison does not depend on collection and covers those files.

## 2. 每個因為重複而刪除的測試，都有紀錄證明：故意改壞它保護的行為時，至少一個保留下來的測試會失敗。
- How I tried it: matched all 283 gone ids to the removal record, then reran 19 recorded mutations. Each ran twice:
  the deleted test at trunk and the kept or restored test at the tested commit.
- What came back: every gone id is covered; 13 functions are described by file and case instead of by name. The record
  has 118 rows marked duplicate; every test row names a kept test. All 19 mutations failed on both sides:

| Section | Defect | Deleted test (trunk) | Kept test (tested commit) |
|---|---|---|---|
| W1-01 | spec recipe points back at a missing file | test_dangling_back_pointer_is_rejected | test_every_recipe_keeps_the_shape |
| W1-01 | Boundary row removed from the code recipe | test_case_class_check_recipe_row_dropped_goes_red | test_recipe_names_every_class_to_draw_cases_from |
| W1-01 (restored) | code recipe names the spec recipe | test_removing_a_kind_routed_today_leaves_no_reference | test_no_new_file_hand_lists_a_routed_recipe |
| W1-01 | deno step parents not recognised | test_deno_passed_all_steps_ignored_counts_zero | test_listed_runner_no_passing_test_counts_zero |
| W1-01 | Go block comments not blanked | test_go_commented_declaration_refuses_other_file_pass | test_go_package_declarations_ignore_comments_and_accept_comment_separation |
| W1-02 | consent file with bad encoding not caught | test_checkconsent_unusable_record_explained[not-utf8] | test_unusable_consent_file_is_refused_in_every_mode |
| W1-02 | push to `heads/main` not recognised | test_main_guard_push_dwim_heads_main_denied | test_main_spellings_from_feature_worktree_denied |
| W1-02 | subshell `(` not stripped | test_main_guard_subshell_cd_to_feature_allowed | test_feature_targets_from_main_allowed |
| W1-02 | only `.py` probes counted | test_cap_programs_that_are_not_dot_py_are_refused | test_a_shell_probe_program_counts_against_the_cap |
| W1-02 | `${VAR}/scripts/` flagged as bare | test_bare_script_rule_anchored_or_other_tool_not_flagged[env-var] | test_skill_dir_anchored_command_not_flagged |
| W1-02 | `tests/local/` not ignored | test_a_program_under_tests_local_is_not_graduated | test_code_group_discovers_tests_folders_and_skips_local |
| W1-02 | systematic floor off by one | test_score_three_runs_all_wrong_flagged_systematic_at_floor | test_score_counts_labels_per_item_and_flags_systematic |
| W1-02 | Claude model match not checked | test_sonnet_alias_receipt_cannot_claim_opus_observation | test_outside_receipt_rejects_impossible_field_combinations |
| W1-02 | another remote ignored in sync | test_sync_otherremote_keepscommits | test_branch_with_configured_upstream_merges |
| W1-02 (restored) | merge inside a subshell on main allowed | test_main_guard_subshell_cd_to_main_denied | test_main_spellings_from_feature_worktree_denied |
| W1-03 | a plain `.obsidian` file counts as a vault | test_detect_client_obsidian_plain_file_not_vault | test_obsidian_file_not_directory_is_not_vault |
| W1-03 | NUL searched in the first 8,000 characters only | binary with first NUL past byte 8000 | non-markdown with its first NUL past 8000 chars is binary |
| W1-03 | license added to the root manifest | test_syncagy_generated_root_manifest_carries_only_agy_fields | test_root_manifest_generated_and_validates |
| W1-03 | `--host=codex` dropped from the hook | test_visualization_card_codex_hooks_json_command_uses_plugin_root | test_codex_manifest_points_at_prompt_submit_card_hook |

- My first attempt at the sync defect applied only one of its two recorded edits, and the deleted test stayed green.
  With both edits, as recorded, both tests failed; that run is the one counted.
- Judged by reading the record only: every other duplicate row. Some long mutations are shortened with `...` in the
  record, and its logs were not kept, so those cannot be replayed word for word.

## 3. 每個因為不可能失敗而刪除的測試，都有紀錄說明產品的哪種改壞它也不會失敗，或它檢查的對象已不再改變。
- How I tried it: read all 64 rows marked cannot-fail; each states a reason. Then, in trunk clones where those tests
  still exist, overwrote product files with junk and ran the tests. One clone had 508 product files overwritten (all but
  one script two test files import); the other had 447 (all but `loom-code/scripts`, which some files need to load).
- Stayed green with the product broken, as the record says: both boundary-behaviour files (34 tests); the coldread
  baseline and fixture files and the classifier tests (9); the closed-record cases of the coldread branch-end file and
  the help-evidence test; the duplicate-YAML-key test; both returning-brief matcher tests; 7 of the 8 `run_ab` tests.
- Failed, against the record: `test_adversarial_description_ab_probes.py::test_report_errored_b_session_holds`.
  - The record says its "only target is run_ab.py in the closed change". That script's `report` also reads the live
    `loom-workflow/skills/loom-visualization/SKILL.md` through `_render_description`.
  - Narrow check: changing `description: |` to `description: >` in that file makes the deleted test fail at trunk.
  - Protection is not lost: at the tested commit the same defect fails
    `tests/test_loom_skill_description_catalog.py::test_candidate_rendered_description_total_counts_router_overhead`.
  - Verdict partly: the row should be a duplicate naming that kept test.
- Judged by reading only: the 6 W1-01 rows (helpers and self-tests in the adversary routing and shape files), and
  `test_probe_landed_fixture_builds_the_refs_a_real_clone_builds` and
  `test_probe_scoping_dash_hides_a_promise_placed_after_it`, whose file does not load with the guidance broken.

## 4. A 批中無法確認的測試都保留，並列出原因。
- How I tried it: listed every Batch A test name still defined at the tested commit and looked it up in the record.
- What came back: 53 names. 39 have a reason in "Batch A entries never deleted, or restored in the first pass"; the
  other 14 are explained in the recheck tables (restored, or only some rows deleted). None lacks a reason.
- Limit: the reasons were read, not rerun.

## 5. 產品的程式和給 agent 讀的說明，除了版本資料和更新紀錄外都沒有改變；AGENTS.md 的四條模組準則仍各有會執行的檢查。
- How I tried it: diffed everything outside the test roots, then broke each AGENTS.md "Module Criteria" criterion in its
  own clone and ran the check registered for it.
- What came back: outside tests, only version fields, version lines in READMEs, changelogs and this change's own
  records differ. Scripts, skills, agents, hooks, contract and AGENTS.md are identical to trunk.

| Criterion | Violation | Check that failed |
|---|---|---|
| change | another test pins "Write the ones the changed behaviour earns, and no others" from the code recipe | test_no_other_file_states_or_pins_a_recipe_rule |
| add | a test asserts there are exactly 3 recipes | test_no_check_breaks_when_kinds_are_edited_added_and_removed (all 3 cases) |
| remove | `fix.md` names the code recipe | test_no_new_file_hand_lists_a_routed_recipe |
| locate | the shared protocol states a code-only rule ("path traversal") | test_no_kind_rule_appears_outside_its_own_file |

- `test_module_criteria_text.py` passes in the baseline.
- Gap seen: pinning "Prefer cases that live as real tests afterwards." is not seen by the check registered for change.
  The rehearsal test catches it (3 of 3 cases failed). The old change check at trunk also missed it, so this is not a
  regression.

## 6. 測試的總行數減少，並寫明實際減少的行數和完整測試前後的時間。
- How I tried it: counted newlines in every file under the five test roots in both clones, and compared with
  `git diff --shortstat c46a4847b d8ac5722a` over the same folders.
- What came back: 85,748 lines in 447 files at trunk; 80,198 lines in 415 files at the tested commit; net -5,550. Git
  agrees: 430 insertions, 5,980 deletions, 94 files.
- Times, measured by the main agent and not by the tester:
  - Complete suite: 2 min 50 s at 3ccfaa907 (direct command); 3 min 35 s at d8ac5722a (through package-tests, with
    LOOM_AGY_LIVE=1). Different wrappers and live agy calls, so not a fair comparison.
  - pytest over `loom-code/tests`, same command, one after the other on an otherwise idle machine: 2 min 31 s at
    c46a4847b (2,999 passed); 1 min 52 s at d8ac5722a (2,797 passed). The tester's collected counts match both.

## 7. 完整測試通過，包含實際呼叫 agy 的測試。
- How I tried it: ran only the baseline and mutation tests above, and read the recorded suite result.
- What came back: the baseline tests passed. The suite record for this change has `result: pass`, `head_sha` equal to the
  tested commit, and command `scripts/run_package_tests.py --loom-family -q`. Its log says only "package-tests: passed".
- Not verified: the live agy tests in `tests/test_sync_codex_manifests.py` run only with LOOM_AGY_LIVE=1. They were
  skipped here because no agent CLI was allowed. Neither the log nor the record shows that variable or a live test
  result; that they ran and passed is the main agent's statement.
- The automated test suite, which runs before the change is accepted and blocks it on failure, covers the rest.

## Re-run on 2026-12-23, at d8ac5722a6dc74ce0b41ba5161ed5ae88acb3ec5
The sections above describe the first run; for lines 3 and 7 this section replaces their verdicts.
Git confirms HEAD is unchanged and only files in this change's folder differ: `removal-record.md` edited,
`live-agy-tests.md` and the two acceptance files new.

- 1: carried over — same commit, no test changed.
- 2: carried over — same commit; the record edits only write shortened mutations out in full and add one duplicate row,
  whose mutation is rerun under 3.
- 3: re-tested — works.
  - `test_report_errored_b_session_holds` is now recorded as a duplicate. Its mutation (`description: |` to
    `description: >`) fails that test at trunk and fails
    `test_candidate_rendered_description_total_counts_router_overhead` at the tested commit (1 failed, 8 passed;
    9 passed without the mutation).
  - All 64 cannot-fail rows were listed again and their tests rerun at trunk with 447 product files overwritten. All that
    could load stayed green, including the other 7 `run_ab` cases (7 passed) and the 3 census-gaming tests, which the
    first run had left out.
  - Five tests in the same files failed there, but none is recorded as cannot-fail: the change-criterion paragraph test, three
    renderer tests and the returning-brief test are kept, restored or covered elsewhere. A sixth, the corrected
    `test_report_errored_b_session_holds`, failed as its new row says.
  - Still judged by reading only: 8 rows, the 6 W1-01 rows and the 2 blocked-publish rows named in section 3.
- 4: carried over — same commit; the list of kept entries was not edited.
- 5: carried over — same commit, no product, guidance or test file changed.
- 6: carried over — same commit, same line counts and times.
- 7: re-tested — works.
  - Ran `LOOM_AGY_LIVE=1 python -m pytest tests/test_sync_codex_manifests.py -v -rs` in the clean clone. 37 passed, none
    skipped, including `test_agy_plugin_validate_accepts_committed_plugin` for loom-code, loom-design and loom-workflow.
  - These are the only tests behind LOOM_AGY_LIVE (`git grep` finds one skip marker). The CI workflow also sets it.
  - The complete suite's pass comes from the suite record at this commit, not from a run by the tester. The automated
    test suite runs before the change is accepted and blocks it on failure.

## Re-run on 2026-12-23, at 444ad2a48ee4c32421ecae094824a6fbe569a361
Reason: main merged #258 (independent-advisor renamed to second-opinion). Trunk is now 2fab64041, an ancestor of the
tested commit. Fresh clone; this section replaces earlier results where they differ.

- 1: re-tested — works. The comparison script against the new trunk gives the same 203 deleted functions, all in Batch A.
  No test function was added or lost between d8ac5722a and this commit.
- 2: carried over — #258 left every survivor in place. The record's kept and restored columns name 132 test functions;
  all exist in the same files. The 131 Python ones passed (80 + 71 + 107 + 46 collected cases); the shell one passed in its
  file (8 passed, 0 failed); the 93 file-preview tests passed. The 19 mutations were not repeated.
- 3: carried over — the record is the one checked in the previous re-run. #258 edited one survivor file,
  `tests/test_loom_skill_description_catalog.py`, so its mutation was repeated here: `description: >` still fails
  `test_candidate_rendered_description_total_counts_router_overhead` (1 failed, 8 passed).
- 4: carried over — neither the kept tests nor their reasons changed.
- 5: re-tested — works. Against 2fab64041, only version fields and version lines, four changelog entries and this change's
  records differ outside tests. AGENTS.md, scripts, skills, agents, hooks, contract and rules are identical. The four
  criterion violations from section 5 (for change, the long sentence) were repeated in clones of this commit; each failed
  its registered check, and those checks pass without the violation (34 passed).
- 6: re-tested — works. 85,754 lines at the new trunk, 80,204 at this commit, net -5,550; git: 430 insertions, 5,980
  deletions, 94 files. The times were not measured again; they belong to the commits named in section 6.
- 7: re-tested — works.
  - `LOOM_AGY_LIVE=1 python -m pytest tests/test_sync_codex_manifests.py -v -rs` in the clone: 37 passed, none skipped,
    including the three `test_agy_plugin_validate_accepts_committed_plugin` cases.
  - The complete suite was run by the main agent, not by the tester. Its record,
    `.git/loom/suite-runs/ee6aada21fb17e69bf3920f3b9cbfa1b0bd14dc9.json`, was read: `result: pass`, `head_sha` equal to
    this commit, command `scripts/run_package_tests.py --loom-family -q`. The record does not store LOOM_AGY_LIVE; that it
    was set is the main agent's statement, and the live tests are covered by the tester's own run above.
- Note: the shell test was first started by mistake in the change worktree instead of the clone. It writes only to its
  own temporary folder, and `git status` there was clean afterwards.

## Re-run on 2026-12-23, at 21aa12f9bc24e3ddea92fb321118e656806d07ac
Reason: main merged #259 (critique), de613beb7 edited three loom-code test files, and the plan and record wording changed.
Trunk is now f4c9ece8021fc92671336762d02a7aa1997d620d, an ancestor of the tested commit. Fresh clone.

- 1: re-tested — works. The script lists 204 names gone: the same 203 deletions, all in Batch A, plus
  `test_no_operative_file_still_carries_the_previous_version`, which is a rename to
  `test_no_operative_file_states_version_3_7_2` with the same search. All 203 are now named in the record. Three critique
  tests also disappeared since 444ad2a48; #259 removed them on main, not this change.
- 2: carried over — all 132 kept or restored functions the record names exist. Of the files defining them, only the three
  from de613beb7 changed; they pass (29 passed). Two recorded mutations there were repeated and are still caught: "Requires
  loom-code 3.7.2." added to a SKILL.md fails the renamed test, and a body sentence pinned in `test_prompts_parseable.py`
  fails `test_file_reading_prose_through_a_helper_asserts_no_body_sentence`.
- 3: carried over — the cannot-fail rows changed only by naming tests that were described before.
- 4: carried over — the list of kept entries is unchanged; the renamed test is the only kept Batch A test that changed.
- 5: re-tested — works. Against the new trunk, only version fields and version lines, four changelog entries and this
  change's records differ outside tests. The four criterion violations from section 5 (for change, the long sentence)
  each failed their registered check; without them the check files pass (51 passed).
- 6: re-tested — works. 85,768 lines at the new trunk, 80,216 at this commit, net -5,552; git: 441 insertions, 5,993
  deletions, 94 files. The times were not measured again.
- 7: re-tested — works.
  - `LOOM_AGY_LIVE=1 python -m pytest tests/test_sync_codex_manifests.py -v -rs` in the clone: 37 passed, none skipped,
    including the three `test_agy_plugin_validate_accepts_committed_plugin` cases.
  - The complete suite was run by the main agent, not by the tester. Its record,
    `.git/loom/suite-runs/22a5b75a3336d8eed821e5a77728a5efb1d439de.json`, was read: `result: pass`, `head_sha` equal to
    this commit, command `scripts/run_package_tests.py --loom-family -q`. It does not store LOOM_AGY_LIVE; that it was set
    is the main agent's statement, and the live tests are covered by the tester's own run above.
