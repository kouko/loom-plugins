# Removal record, W1-01

Each edit was applied alone to two scratch clones, one with the tests at 2cba0514f and one with this
task's tests, and undone. Both were green before the first edit and after the last. The old clone ran
the `test_adversary_*` files. The new clone ran 781 tests: the test files whose names mark them as
guidance or structure checks, without the tests of the checker program, live agents, installation
and Git. "None" means none of those 781 failed. Harm is a judgement.

The first version of this record ran only harmless sentences for the "sentence in both files" tests
and called their loss a duplicate sentence. An independent attack showed that they also caught a
contradiction. Every such phrase, and every low-value row, was then run again with an edit that
contradicts the rule, at f863df482 (766 tests, after W1-02's deletions) before and after the repair.

Paths: "guide" is `loom-code/skills/build/references/adversarial.md`, "contract" is
`loom-code/agents/adversary.md`, "code recipe" is `adversarial-code.md` beside the guide.
"Rehearsal" is `test_adversary_routing.py::test_no_check_breaks_when_kinds_are_edited_added_and_removed`;
it runs the other adversary tests again in a copy, so it is not counted as separate evidence.
"Chain test" is `test_adversary_routing.py::test_protocol_plus_the_matching_recipe_is_the_whole_procedure`.

## Lines per file

| file | before | after |
|---|---|---|
| test_adversary_protocol.py | 438 | 358 |
| test_adversary_routing.py | 430 | 416 |
| test_adversary_recipe_code.py | 78 | 15 |
| test_adversary_recipe_spec.py | 52 | 0, deleted |
| test_adversary_recipe_skill_gate.py | 52 | 0, deleted |
| test_build_mechanical_checks.py (comment only) | 328 | 327 |

## Deleted or shrunk tests

Lines count the function only.

| file | test | old | new | edit run | test that now fails, or loss and harm |
|---|---|---|---|---|---|
| test_adversary_protocol.py | test_procedure_sentence_in_both_files_rejected | 2 | 5 shared by the four files, in test_update_weakens_no_case_and_discards_no_work | a sentence against the rule of each of the five phrases added to the contract, five runs | That test, for the discard, weakening and copy-of-logic rules. None for the other two: "Start a new file instead of the one table test." puts a case in a second file; "When a case cannot fail without editing the product, edit the product." yields a false RED, which the rerun on a clean tree exposes. Both small. |
| test_adversary_protocol.py | test_procedure_fragments_protocol_text_all_present | 3 | 2, in test_update_weakens_no_case_and_discards_no_work | each phrase removed from the guide; four of the five also reversed | Partly kept, see "Kept against the list". Loss for the other three phrases: "without editing the product", "not a copy of its logic" and "one table test" can leave the guide unnoticed. Small: they cause a pointless case, a weaker check of an updated case, or a case in a second file; the `tests` standard, which the guide names, also requires the mutation to lie in the tested code. |
| test_adversary_protocol.py | test_procedure_fragments_helper_synthetic | 5 | 0 | none: it tests only the deleted helper | No guidance rule lost. |
| test_adversary_protocol.py | test_destination_helper_synthetic_separated | 6 | 0 | none: it tests only the deleted helper | No guidance rule lost. |
| test_adversary_protocol.py | test_recipes_successful_attack_extends_existing_test_first | 5 | 3, in the chain test | last paragraph of the code recipe sends every red case to `evidence/probes/`, then to "the change's store" | Chain test, both times. |
| test_adversary_protocol.py | test_agent_return_block_carries_the_three_counts | 6 | 0 | `attack_points` line removed; `earned_a_case` removed | None. Loss: the report lacks a count. Small: the findings and cases are separate fields. |
| test_adversary_protocol.py | test_body_and_frontmatter_helpers_synthetic | 5 | 0 | another key put before `name` in the contract; its title reworded | None for the title. The key used in the run, `model`, fails an unrelated test that bans it. Loss: a front matter the reader no longer splits. Small: it guards no rule. |
| test_adversary_protocol.py | test_reuse_is_counted_by_distinct_program_paths | 6 | 0 | "counts distinct program paths" reversed; removed; "A reused test spends nothing" added | None. Loss: the agent may submit too many programs. Small: `finalize-review` refuses them with a count. |
| test_adversary_protocol.py | test_pytest_command_form_matches_the_checker | 6 | 0 | the refusal of a bare run reversed; the accepted forms narrowed to `python3` | None. Loss: the agent records a wrong command. Small: `finalize-review` refuses it and names the right form. |
| test_adversary_routing.py | test_contract_routes_through_the_protocol_to_each_recipe, path half | 10 for both halves | 1, in the chain test | guide path removed from the contract; "Read" made "Do not read"; made "Read nothing and never open" | Chain test, all three. The old test missed both reversals. |
| test_adversary_routing.py | the same test, review half | see above | 0 | the reviewer contract names `adversarial.md`; it says "Read `adversarial.md` before you judge." | None, both. Loss: a reviewer may be pointed at the attack guide. Small: an extra read. Also unnoticed now: an `adversarial-extra.md` added under the closing-review references; small, because no routing row points to it. |
| test_adversary_routing.py | test_review_uses_the_same_native_result_declaration | 8 | 0 | `test_id` renamed in the review guide; its command changed to `native-text`; the guide's link to `swift-evidence.md` removed | None. Loss: one guide shows a wrong key, or the Swift page is harder to find. Small: `finalize-review` validates the declaration. |
| test_adversary_recipe_code.py | test_recipe_names_every_class_to_draw_cases_from | 3 | 5, as test_recipe_table_keeps_every_case_class | each of the five rows removed, five runs; the table header removed; a class made "Hostile input (skip)", "Out of scope: hostile input", "Everything except wrong order", "Failure of a dependency (optional)", "Friendly input", "Not hostile input"; two rows swapped | The new test fails for every edit except the swap, which passes as intended. It compares the exact class names. An earlier version counted five rows and rejected negation words; that was not enough, because a class switched off in other words leaves five rows and no negation. Accepted cost: a renamed class now fails, so renaming one means updating the test. |
| test_adversary_recipe_code.py | test_case_class_helper_synthetic | 5 | 0 | none: it tests only the deleted helper | No guidance rule lost. |
| test_adversary_recipe_code.py | test_procedure_sentence_in_both_files_rejected | 2 | see first row | a sentence against the rule of each of the three phrases added to the contract, three runs | `test_adversary_protocol.py::test_update_weakens_no_case_and_discards_no_work`, every run. |
| test_adversary_recipe_code.py | test_procedure_fragments_helper_synthetic | 5 | 0 | none: it tests only the deleted helper | No guidance rule lost. |
| test_adversary_recipe_spec.py | test_procedure_sentence_in_both_files_rejected | 2 | see first row | a sentence against the rule of its one phrase added to the contract, one run | `test_adversary_protocol.py::test_update_weakens_no_case_and_discards_no_work`, every run. |
| test_adversary_recipe_spec.py | test_procedure_fragments_helper_synthetic | 5 | 0 | none: it tests only the deleted helper | No guidance rule lost. |
| test_adversary_recipe_skill_gate.py | test_procedure_sentence_in_both_files_rejected | 2 | see first row | a sentence against the rule of each of the three phrases added to the contract, three runs | `test_adversary_protocol.py::test_update_weakens_no_case_and_discards_no_work`, every run. |
| test_adversary_recipe_skill_gate.py | test_procedure_fragments_helper_synthetic | 5 | 0 | none: it tests only the deleted helper | No guidance rule lost. |

## Contradictions in the contract that nothing caught at f863df482

Each sentence was added before "## Traps". The old test failed for each. After the repair,
`test_update_weakens_no_case_and_discards_no_work` fails for each. A contradiction in other words
still passes, as it did before.

| sentence | harm |
|---|---|
| Undo a mutation with a discard command when the edit tool is slow. | Uncommitted work is lost. |
| An update never deletes, skips or weakens a case unless the case is slow. | The defect the case caught passes. |
| Mutate a copy of its logic when the case is slow. | A case that cannot fail counts as proven. |
| Skip abuse or boundary cases when the suite is green. | The change passes without an attack. |
| Do not report a surviving mutant. | A test that asserts nothing passes. |
| Do not try a wrong type. | A defect of that kind passes. |
| Do not report behaviour the author did not want. | A defect in a spec passes. |
| Do not read it as an agent under time pressure. | A way around a skill's step passes. |
| Skip the prose temptations. | as above |
| Do not try the input one character different. | A gate that misses a near match passes. |

## Kept against the list

The number scanner in `test_adversary_protocol.py` stays whole because the three kept case-count checks use it,
so the 37-line form in `recheck.md` was not used.

`test_procedure_fragments_protocol_text_all_present` had no row of its own in `recheck.md`. It was the
only test that failed for three edits with serious harm, so two of its five phrases stay in
`test_update_weakens_no_case_and_discards_no_work`:

| rule in the guide | edit | without the kept test | with it | harm |
|---|---|---|---|---|
| An update never deletes, skips or weakens a case to make it pass. | removed; "never" dropped | None, both | fails, both | A defect the case caught passes. |
| Undo a mutation with the edit tool, never a discard command. | removed | None | fails | Uncommitted work can be destroyed. |
| the same rule | "never" made "with" | `test_build_mechanical_checks.py::test_no_added_sentence_overrides_pinned_rules` fails | both fail | as above |
