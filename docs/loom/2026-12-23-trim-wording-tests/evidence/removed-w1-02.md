# Tests removed or shrunk by W1-02

Each edit was applied alone to two shared clones of 2cba0514f: "before" with the old tests, "after" with
this task's tests. Every anchor matched exactly once or, for whole-file rewrites, changed the file. Unedited, both clones
pass. In "before", the deleted test named in the row failed on every edit listed for it. In "after", 37
test files ran (546 tests): the loom-code text, prose, language, entry-point, manifest and adversary-guidance
tests, the loom-design tests, and the plugin boundary, install layout and template copy tests. "Unnoticed"
means none of those 546 failed; the complete suite was not run per edit. Harm is a judgement.

Short names: "pin" is `test_prose_pin_rule_text.py::test_engineeringbaselinemd_codefirstbackfill_present`;
"doors" is `test_write_plan_shape_text.py::test_product_gate_and_merge_gate_skip_doors_asked_at_one`;
"pointer" is `test_write_plan_shape_text.py::test_specPointer_onNoAndAbsentBranches_notInstalledYes`;
"stations" is `test_simplified_station_text.py::test_english_artifact_sentences_unchanged`.

## Duplicates: a kept test fails

| file | test | old lines | new lines | edit run | test that now fails |
|---|---|---|---|---|---|
| test_adversarial_backfill_pin_a1.py | test_backfillpin_characteriseafterchange_fails | 4 | 0 | backfill-rules.md: "before changing it" -> "after changing it" | pin |
| test_adversarial_backfill_pin_a1.py | test_backfillpin_firstdropped_fails | 4 | 0 | "characterises that code first" -> "eventually" | pin |
| test_adversarial_backfill_pin_a1.py | test_backfillpin_recordmovedoffplan_fails | 4 | 0 | "the plan records" -> "the PR body records" | pin |
| test_adversarial_backfill_pin_a2.py | test_backfillpin_compilefailurecountedasred_fails | 5 | 0 | "interface is missing" + "which counts as RED evidence" | pin |
| test_adversarial_backfill_pin_a2.py | test_backfillpin_latercodeirondeferred_fails | 5 | 0 | "follows the iron law" + "once the backfill ends" | pin |
| test_adversarial_no_reask_pin_flipped_polarity.py | test_noReaskPin_reaskRewrite_fails (write-plan-gate) | 12, both cases | 0 | self-written-spec.md: "Doors at ① are asked again at ②, never skipped." | doors |
| test_adversarial_no_reask_pin_flipped_polarity.py | test_noReaskPin_reaskRewrite_fails (one-way-door-merge) | see above | 0 | one-way-door.md: "asks the same question again at ②, not skipped." | doors |
| test_probe_spec_exists_product_gate.py | test_specExistsBranch_loomDesignAbsentResume_reachesProductGate | 8 | 0 | write-plan SKILL.md, "spec already exists" branch: pointer removed; "read" -> "do not read" | pointer, on both edits |
| test_adversarial_decision_point_one_restatements.py | test_manifest_restate_and_confirm_limits_doors_to_engineering | 4 | 0 | manifest.yaml: "merge no one-way doors"; "settle one-way doors yourself without asking"; clause removed (not caught by the deleted test) | doors at ① |
| test_adversarial_decision_point_one_restatements.py | test_agents_md_first_decision_point_limits_doors_to_engineering | 4 | 0 | AGENTS.md: "不含單向門"; clause removed | doors at ① |

The no-reask test also guarded its detector. With the detector loosened to accept a negation anywhere in the
sentence, the kept `test_write_plan_shape_text.py::test_no_reask_detector_ties_negation_to_verb` fails on 3 cases.

"doors at ①" is `test_contract_manifest.py::test_restate_action_routes_only_ask_at_decision_point_one`. The two
decision-point tests were first recorded as low value from one weakening edit, dropping "engineering", which
only makes a question come too early. An attack then showed that they were the only guard against the reversals
above, which lose the user's consent, so that kept test gained 5 lines. It fails on all five edits, and on
"do not merge engineering" and "不含 engineering 單向門", which the deleted tests missed.

## Low value: the edit goes unnoticed

After that attack the rows were rechecked with reversals or contradictions their deleted test caught, with 41 more
tests in "after" (587). Three rows got no further edit: paragraph order, file:line citations and public skill
names. Those tests check only order, added citations or presence, so the edits already listed are all they caught.

| file | test | old lines | new lines | edit run | loss and why the harm is small |
|---|---|---|---|---|---|
| test_adversarial_ship_memory_timing.py | test_ship_memory_write_timing_paragraph_present | 14 | 0 | draft.md: "does not write" -> "writes"; "does not write" -> "always writes"; "next" -> "this" change's branch, and -> "no branch"; paragraph deleted | All five unnoticed. A late memory note makes the attestation stale; open.md says a stale attestation is disclosed. git-memory and convergence.md still state the rule. |
| test_adversarial_ship_memory_timing.py | test_ship_timing_paragraph_after_loom_memory_routing | 12 | 0 | paragraph moved before the routing sentence | Unnoticed. Only the reading order changes. |
| test_adversarial_ship_memory_timing.py | test_ship_no_internal_file_line_citations | 10 | 0 | "references/operations.md:36-40" added; full loom-workflow path added | The bare pointer is unnoticed: a stale pointer in prose. The full path still fails `tests/test_check_plugin_boundaries.py::test_real_loom_plugins_pass_the_install_boundary_gate` and two tests in `tests/test_loom_plugin_install_layout.py`. |
| test_adversarial_ship_memory_timing.py | test_ship_public_skill_name_citations | 5 | 0 | every loom-memory skill name in Ship replaced | Unnoticed. A lesson may not be routed; no result or gate depends on it. |
| test_adversarial_ship_memory_timing.py | test_ship_memory_timing_consistent_with_closing_review_convergence | 12 | 0 | convergence.md: "still joins this branch as a late commit"; "never rides the next change's branch" | Both unnoticed. Same stale attestation as in the first row, or one lesson is not recorded. |
| test_adversarial_blocked_publish_routes.py | test_probe_ship_prose_does_not_promise_routes_the_refusal_may_not_name | 19 | 0 | open.md: "take the closing-review route the refusal names"; "skip closing-review" and "ignore" the route a refusal names; no-handover clause deleted, and reversed to "give the user a refused PR-opening command to run" | All five unnoticed. An agent looks for a route that is not offered, or hands over a command the checker refuses again. The refusal is code and still stands whatever the text says, so no gate is passed. |
| test_probes_language_policy.py | test_stations_english_absent (write-plan, capture-intent, write-spec) | 18, all six cases | 0 | "English" -> "the user's language"; write-plan also "any language" | Unnoticed. An internal document in another language; readable and checked the same way. |
| test_probes_language_policy.py | test_stations_english_absent (build, review, ship) | see above | 0 | same edit | Nothing lost: "stations" fails on all three. |
| test_probes_language_policy.py | test_reviewer_nitclause_absent | 14 | 0 | reviewer.md: English, EARS and Conventional Comments dropped, one at a time; "nit" -> "important"; "is not a finding"; every "docs-lint" renamed | All unnoticed. A style point is missed, or raised too strongly and costs a fix; no defect passes. |
| test_probes_language_policy.py | test_specminimal_ears_absent | 23 | 0 | WHEN form dropped, "never has to" for "shall", the Acceptance arrow dropped, and "no Acceptance line needed", in all three template copies | All four unnoticed. The intake check refuses a requirement without the arrow in code; the missing WHEN form is a nit. |
| test_probes_language_policy.py | test_agents_probename_absent (both agents) | 24 | 0 | "is never named"; "is not named" and "no probe is named"; "named freely"; English -> the user's language | All unnoticed. Oddly named tests or docstrings in another language; the tests still run. |

## Strengthened or shrunk

| file | test | old lines | new lines | edit run | test that now fails |
|---|---|---|---|---|---|
| test_write_plan_shape_text.py | pointer | 15 | 16 | in each of the `no`, "spec already exists" and "`loom-design` not installed" branches: pointer removed; "read" -> "do not read" | pointer, on all six edits. For the "spec already exists" branch the failing line is the new `affirms` assertion on both edits. |
| test_probes_language_policy.py | file reduced to test_templates_cjk_absent, unchanged, and its self-check | 279 | 71 | one Chinese character added to spec-minimal.md, as text and inside an HTML comment | test_templates_cjk_absent[spec-minimal.md], on both edits |

## Helpers and self-tests

Deleted because no remaining test uses them:

- the helpers of the six deleted files, with test_detector_qualified_example_accepted,
  test_detector_unqualified_example_rejected, test_routeDetector_affirmativePointer_accepted and
  test_routeDetector_negatedPointer_rejected;
- `SHIP_RULE_SENTENCE` and the `re` import in test_adversarial_blocked_publish_routes.py;
- the station and agent paths, sentence and negation helpers, and
  test_ProbenameHelper_SyntheticParagraphs_Discriminates (25 lines) in test_probes_language_policy.py.

Kept: test_cjkdetector_hidden_caught, because it checks the detector the kept template test uses and
recheck.md does not list it.

## File totals

test_contract_manifest.py, not in the table, gained 5 lines with the consent check.

| file | before | after |
|---|---|---|
| test_adversarial_backfill_pin_a1.py | 52 | 0 |
| test_adversarial_backfill_pin_a2.py | 48 | 0 |
| test_adversarial_no_reask_pin_flipped_polarity.py | 49 | 0 |
| test_adversarial_ship_memory_timing.py | 91 | 0 |
| test_adversarial_decision_point_one_restatements.py | 60 | 0 |
| test_adversarial_blocked_publish_routes.py | 221 | 193 |
| test_probe_spec_exists_product_gate.py | 79 | 0 |
| test_probes_language_policy.py | 279 | 71 |
| test_write_plan_shape_text.py | 244 | 245 |
| total | 1123 | 509 |
