# Removal record, W1-01

Each edit was applied alone to two scratch clones, one with the tests at 2cba0514f and one with this
task's tests, and undone. Both were green before the first edit and after the last. The old clone ran
the `test_adversary_*` files. The new clone ran 781 tests: the test files whose names mark them as
guidance or structure checks, without the tests of the checker program, live agents, installation
and Git. "None" means none of those 781 failed. Harm is a judgement.

Paths: "guide" is `loom-code/skills/build/references/adversarial.md`, "contract" is
`loom-code/agents/adversary.md`, "code recipe" is `adversarial-code.md` beside the guide.
"Rehearsal" is `test_adversary_routing.py::test_no_check_breaks_when_kinds_are_edited_added_and_removed`;
it runs the other adversary tests again in a copy, so it is not counted as separate evidence.
"Chain test" is `test_adversary_routing.py::test_protocol_plus_the_matching_recipe_is_the_whole_procedure`.

## Lines per file

| file | before | after |
|---|---|---|
| test_adversary_protocol.py | 438 | 352 |
| test_adversary_routing.py | 430 | 416 |
| test_adversary_recipe_code.py | 78 | 13 |
| test_adversary_recipe_spec.py | 52 | 0, deleted |
| test_adversary_recipe_skill_gate.py | 52 | 0, deleted |
| test_build_mechanical_checks.py (comment only) | 328 | 327 |

## Deleted or shrunk tests

Lines count the function only.

| file | test | old | new | edit run | test that now fails, or loss and harm |
|---|---|---|---|---|---|
| test_adversary_protocol.py | test_procedure_sentence_in_both_files_rejected | 2 | 0 | a sentence with each of the five phrases added to the contract, five runs | None. Loss: a duplicate sentence that may go stale. Small: the guide still states the rule. |
| test_adversary_protocol.py | test_procedure_fragments_protocol_text_all_present | 3 | 5, as test_update_weakens_no_case_and_discards_no_work | each phrase removed from the guide; four of the five also reversed | Partly kept, see "Kept against the list". Loss for the other three phrases: "without editing the product", "not a copy of its logic" and "one table test" can leave the guide unnoticed. Small: they cause a pointless case, a weaker check of an updated case, or a case in a second file; the `tests` standard, which the guide names, also requires the mutation to lie in the tested code. |
| test_adversary_protocol.py | test_procedure_fragments_helper_synthetic | 5 | 0 | none: it tests only the deleted helper | No guidance rule lost. |
| test_adversary_protocol.py | test_destination_helper_synthetic_separated | 6 | 0 | none: it tests only the deleted helper | No guidance rule lost. |
| test_adversary_protocol.py | test_recipes_successful_attack_extends_existing_test_first | 5 | 3, in the chain test | last paragraph of the code recipe sends every red case to `evidence/probes/`, then to "the change's store" | Chain test, both times. |
| test_adversary_protocol.py | test_agent_return_block_carries_the_three_counts | 6 | 0 | `attack_points` line removed; `earned_a_case` removed | None. Loss: the report lacks a count. Small: the findings and cases are separate fields. |
| test_adversary_protocol.py | test_body_and_frontmatter_helpers_synthetic | 5 | 0 | another key put before `name` in the contract; its title reworded | None for the title. The key used in the run, `model`, fails an unrelated test that bans it. Loss: a front matter the reader no longer splits. Small: it guards no rule. |
| test_adversary_protocol.py | test_reuse_is_counted_by_distinct_program_paths | 6 | 0 | "counts distinct program paths" reversed; removed; "A reused test spends nothing" added | None. Loss: the agent may submit too many programs. Small: `finalize-review` refuses them with a count. |
| test_adversary_protocol.py | test_pytest_command_form_matches_the_checker | 6 | 0 | the refusal of a bare run reversed; the accepted forms narrowed to `python3` | None. Loss: the agent records a wrong command. Small: `finalize-review` refuses it and names the right form. |
| test_adversary_routing.py | test_contract_routes_through_the_protocol_to_each_recipe, path half | 10 for both halves | 1, in the chain test | guide path removed from the contract; "Read" made "Do not read"; made "Read nothing and never open" | Chain test, all three. The old test missed both reversals. |
| test_adversary_routing.py | the same test, review half | see above | 0 | the reviewer contract names `adversarial.md` | None. Loss: a reviewer may be pointed at the attack guide. Small: an extra read. |
| test_adversary_routing.py | test_review_uses_the_same_native_result_declaration | 8 | 0 | `test_id` renamed in the review guide; the guide's link to `swift-evidence.md` removed | None. Loss: one guide shows a wrong key, or the Swift page is harder to find. Small: `finalize-review` validates the declaration. |
| test_adversary_recipe_code.py | test_recipe_names_every_class_to_draw_cases_from | 3 | 5, as test_recipe_table_keeps_every_case_class | each of the five rows removed, five runs; the table header removed; one class renamed | The new test fails for each removed row and for the header. A renamed class is None. Loss: a class swapped for another. Small: five classes remain, and a rename that keeps the meaning no longer fails. |
| test_adversary_recipe_code.py | test_case_class_helper_synthetic | 5 | 0 | none: it tests only the deleted helper | No guidance rule lost. |
| test_adversary_recipe_code.py | test_procedure_sentence_in_both_files_rejected | 2 | 0 | a sentence with each of the three phrases added to the contract, three runs | None. Loss and harm as in the first row. |
| test_adversary_recipe_code.py | test_procedure_fragments_helper_synthetic | 5 | 0 | none: it tests only the deleted helper | No guidance rule lost. |
| test_adversary_recipe_spec.py | test_procedure_sentence_in_both_files_rejected | 2 | 0 | a sentence with its one phrase added to the contract | None. Loss and harm as in the first row. |
| test_adversary_recipe_spec.py | test_procedure_fragments_helper_synthetic | 5 | 0 | none: it tests only the deleted helper | No guidance rule lost. |
| test_adversary_recipe_skill_gate.py | test_procedure_sentence_in_both_files_rejected | 2 | 0 | a sentence with each of the three phrases added to the contract, three runs | None. Loss and harm as in the first row. |
| test_adversary_recipe_skill_gate.py | test_procedure_fragments_helper_synthetic | 5 | 0 | none: it tests only the deleted helper | No guidance rule lost. |

## Kept against the list

`test_procedure_fragments_protocol_text_all_present` had no row of its own in `recheck.md`. It was the
only test that failed for three edits with serious harm, so two of its five phrases stay in
`test_update_weakens_no_case_and_discards_no_work`:

| rule in the guide | edit | without the kept test | with it | harm |
|---|---|---|---|---|
| An update never deletes, skips or weakens a case to make it pass. | removed; "never" dropped | None, both | fails, both | A defect the case caught passes. |
| Undo a mutation with the edit tool, never a discard command. | removed | None | fails | Uncommitted work can be destroyed. |
| the same rule | "never" made "with" | `test_build_mechanical_checks.py::test_no_added_sentence_overrides_pinned_rules` fails | both fail | as above |
