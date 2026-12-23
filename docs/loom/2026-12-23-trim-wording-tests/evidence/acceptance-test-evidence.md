# Trim tests that only compare guidance wording — acceptance test evidence

Tried on 2026-12-23, in a clean copy of the project at 8cfaceb08.

Base for every "before" is 5fda80173. Setup: `git clone --shared`, then the README's test environment,
`uv run --isolated --with-requirements requirements-package-tests.lock python -m pytest <files> -q -p no:cacheprovider`.
It worked as documented. The complete suite was not started by the acceptance tester.

Method for lines 2-4: each edit was applied alone to one clone at the base and one at 8cfaceb08, the
tests ran in both, and the edit was undone. "Before" ran the 16 changed or related test files (141 tests);
"after" ran those that remain plus 34 more guidance and structure files (481 tests). Both were green
unedited, at the start and at the end. "Unnoticed" means none of those 481 failed.
`test_no_check_breaks_when_kinds_are_edited_added_and_removed` reruns other tests in a copy, so it is not listed.

## 1. 只刪除或縮小重查紀錄中建議刪除或縮小的測試，以及只為它們存在的自我檢查和輔助程式；三類保留項目都沒有改變：模組準則的檢查、案例數量的檢查、`coldread_role_split.py` 的測試。
- How I tried it: compared every function in `loom-code/tests` between base and HEAD, and matched each deleted test to `recheck.md` and the two removal records.
- What came back: 37 distinct deleted test names, all in the removal records. 27 are named in `recheck.md`. The other 10 are helper self-checks, the tests of `test_probe_spec_exists_product_gate.py` (listed there as "helpers", shrink), and `test_procedure_fragments_protocol_text_all_present`, which checked the phrase list of a deleted test.
- Kept groups: no function of the case-count checks, `test_adversary_layout.py`, `test_adversary_recipe_shape.py`, `test_no_new_file_hand_lists_a_routed_recipe`, `test_module_criteria_text.py` or the coldread tests differs. The changed test files plus these kept files: 197 passed.
- Additions, not on the list: `test_update_weakens_no_case_and_discards_no_work`; 5 lines in `test_restate_action_routes_only_ask_at_decision_point_one`; a stricter assertion in `test_specPointer_onNoAndAbsentBranches_notInstalledYes`. The removal records give the reason for each. Comments and the version constant changed in two more files.

## 2. 每個因為重複而刪除的測試，都有紀錄證明：用最小改動改壞它保護的規則時，至少一個保留的測試會失敗。
- What came back, all 12 edits caught after the change:

| edit | kept test that fails |
|---|---|
| backfill rule: "after changing it"; "eventually"; "the PR body records"; "which counts as RED evidence"; "once the backfill ends" (five runs) | `test_engineeringbaselinemd_codefirstbackfill_present` |
| doors "are asked again at ②"; "asks the same question again at ②" (two runs) | `test_product_gate_and_merge_gate_skip_doors_asked_at_one` |
| "spec already exists" pointer removed; made "do not read" (two runs) | `test_specPointer_onNoAndAbsentBranches_notInstalledYes` |
| AGENTS.md consent clause removed; manifest consent clause reversed (two runs) | `test_restate_action_routes_only_ask_at_decision_point_one` |
| Build's "written in English" made "the user's language" | `test_english_artifact_sentences_unchanged` |

## 3. 每個因為價值低而刪除的測試，都有紀錄寫明刪除後哪種改壞不會被發現，以及後果為什麼小。
- How I tried it: read every low-value row for an edit, a loss and a reason, then ran 14 edits.
- What came back: all 14 unnoticed after the change, as recorded: a sentence that starts a second test file; counts line removed; ceiling reversed; bare run accepted; reviewer sent to the attack guide; native command renamed; Ship writes memory; late lesson joins the branch; Ship names a route; refused command handed over; plan language; `nit` made `important`; probe name negated; Acceptance arrow dropped from the three spec templates. The deleted test failed for all 14 before the change.
- Reasons checked in code: the intake check requires the arrow (`ACCEPTANCE_POINTER` in `loom_checker/rule_checks/intake.py`); `test_adversarial_probe_cap_coverage.py` and `test_probe_direct_python_pytest_style.py`, which test the refusals of `finalize-review`: 11 passed.

## 4. 每個縮小後的測試，在它保護的規則被刪除或改成相反意思時仍會失敗。
- What came back:

| test | edits, each run alone | result |
|---|---|---|
| `test_specPointer_onNoAndAbsentBranches_notInstalledYes` | pointer removed and "do not read", in each of three branches | fails, 6 of 6 |
| `test_restate_action_routes_only_ask_at_decision_point_one` | consent clause removed and negated, in the manifest and in AGENTS.md | fails, 4 of 4 |
| `test_update_weakens_no_case_and_discards_no_work` | each of the two guide rules removed and reversed; the 10 contradicting sentences of `removed-w1-01.md` added to the contract | fails, 14 of 14 |
| `test_protocol_plus_the_matching_recipe_is_the_whole_procedure` | guide path removed; "Do not read"; the code recipe sends every case to the store, by path and by name | fails, 4 of 4 |
| `test_recipe_table_keeps_every_case_class` | each of five rows removed; "Not hostile input"; "Boundary (skip)" | fails, 7 of 7 |
| `test_templates_cjk_absent[spec-minimal.md]` | Chinese text added to the template | fails |

- Limit: 8 more edits kept the pinned words and undid the rule in other words, for example "unless it is slow" after the weakening rule, "without asking the user" beside the manifest clause, "但不必問使用者" in AGENTS.md. After: 7 of 8 unnoticed. Before: 8 of 8 unnoticed by the 141 tests run there. No regression was seen.

## 5. 產品的程式和給 agent 讀的說明，除了版本資料和更新紀錄外都沒有改變。
- How I tried it: `git diff --name-only 5fda80173 HEAD` without tests and `docs/`, and read that diff.
- What came back: 9 files: the root README, three plugin READMEs, three `plugin.json`, `package.json`, and `CHANGELOG.md`. Only 3.122.0 to 3.122.1 and one changelog entry. Nothing under `loom-code/scripts`, `skills`, `agents`, `contract`, nor `AGENTS.md`.
- The docstring of `loom-code/scripts/prose_pin.py` still says `test_probes_language_policy.py` keeps its own regex. That is stale; correcting it would break this line.

## 6. 測試總行數減少，並寫明實際行數。
- How I tried it: counted lines of all committed Python files under a `tests` folder at both commits, and `git diff --shortstat` on `loom-code/tests`.
- What came back: 71,943 to 71,072, the root `tests` folder included (the first count, 65,773 to 64,902, left out its 6,170 lines and was corrected after review); 17 files, 55 insertions, 926 deletions, net -871. The per-file tables in the removal records add up to the same: -262, -614 and +5.

## 7. 完整測試通過，包含實際呼叫 agy 的測試。
- Complete suite: run by the coordinator with `LOOM_AGY_LIVE=1`, not by the tester. I read its raw log ("package-tests: passed", exit code 0) and its run record: result `pass`, `head_sha` 8cfaceb08932d1e5d0f17bf5fae556afec9b40d5, command `scripts/run_package_tests.py --loom-family -q`.
- Live agy: that log shows no single tests, so I ran `LOOM_AGY_LIVE=1 ... pytest tests/test_sync_codex_manifests.py -v -rs` in my copy. `test_agy_plugin_validate_accepts_committed_plugin` PASSED for loom-code, loom-design and loom-workflow; 37 passed, none skipped. `live-agy-tests.md` records the same result.
