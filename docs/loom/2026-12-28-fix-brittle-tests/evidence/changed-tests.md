# Changed tests and what covers them now

Each row is one removed or loosened check, or a group changed the same way in one
file. "Narrower" marks a case that used to fail a test and no longer does.

## Removed checks

| Test | What it protected against | What covers that now |
|---|---|---|
| `loom-code/tests/test_adversarial_version_metadata_sync.py::test_contract_manifest_version_is_untouched_as_the_changelog_claims` | The contract manifest version differing from a sentence in the 3.7.3 changelog entry | None needed: the sentence describes one past release. |
| `loom-code/tests/test_test_budget_text.py::test_no_new_gate_marker` | A change in the number of `<!-- gate:` strings in `implementer.md`, `adversarial.md` and `lenses.md` | The CI step `loom-code/scripts/check_mechanisms.py --baseline origin/main` reports a well-formed marker that is not registered in `docs/loom/evidence/mechanisms.yaml`, and a registered one that is gone. **Narrower:** the package suite no longer checks this, and a second copy of a registered marker or a malformed marker is not reported. |
| `loom-code/tests/test_loom_checker_intent.py::test_the_repos_own_intent_is_accepted` | The checker refusing a valid intent, tried on one real document | `test_complete_intent_passes` and the other accepting fixtures in the same file. **Narrower:** a wrong refusal caused only by that document's wording is not detected. The removed test also passed when the document was missing. |
| `loom-code/tests/test_simplified_station_text.py::test_ship_step_names_example_matches_the_checker_mapping` | Nothing in the product: it compared a constant in the test file with a literal | `test_ship_explains_a_skipped_acceptance_test_in_plain_words` in the same file, which reads the real Ship text. |
| `loom-code/tests/test_write_plan_station_text.py::test_current_release_metadata_is_synchronized`, the 1.5.1 heading | Loss of the 1.5.1 changelog heading | None needed: it is one past release. The same test still requires the current version's heading. |
| `loom-code/tests/local/test-code-team-coexistence.sh` check 1, code-team file | `domain-teams/skills/code-team/SKILL.md` missing from this repository | None needed: that plugin is not in this repository. Check 3 still looks for the installed plugin. |
| `loom-design/tests/interface/test_knowledge_triage.py::test_pin_block_byte_untouched_vs_head` | An uncommitted edit of the pinned vocabulary block | `test_pin_block_transcribed_verbatim` in the same file, which compares the block with the plan. **Narrower:** the same edit made to both the block and the plan is not detected. |
| `tests/test_agy_install_docs.py::test_principles_name_antigravity_cli` and `test_principles_name_opencode`, the dated `ratified-by:` text | Loss of the 2026-09-14 and 2026-09-29 approval notes | None needed for past dates. Both tests still require the platform names, and `tests/test_principles_ratification.py::test_exactly_one_ratified_by_line` requires one approval line. |
| `tests/test_loom_skill_description_catalog.py::test_candidate_rendered_description_total_counts_router_overhead`, 11 exact lengths | A change in the length of one of 11 skill descriptions | The total budget in the same test. **Narrower:** one description may grow while the total stays within budget. |
| Same file, `test_frozen_leaf_baseline_is_accounted_before_router_edits`, live skill list | A skill added, removed or renamed without updating the test's lists | `test_router_tables_preserve_direct_leaf_targets` in the same file compares each router table with the skills on disk. Exact skill lists remain for loom-design (`DESIGN_SKILLS` in `tests/test_loom_plugin_install_layout.py`, which includes the router-exempt `prototype`) and loom-code (`test_loom_code_station_names_match_skill_dirs` in `loom-code/tests/test_contract_manifest.py`). **Narrower:** in loom-workflow, a skill added or removed together with its router row passes these checks. The size, hash and count checks on the frozen baseline stay. |
| Same file, `test_candidate_has_exactly_one_router_per_loom_plugin`, live skill total | An unplanned change in the number of skills | The same router-table comparison and the total budget, with the same narrowing. The check that each plugin has its router stays. |
| `loom-workflow/tests/test-privacy-gate-compose-pr.sh` checks 2, 3 and `test-git-memory-raw-footer-mandate.sh` check 2, the missing-anchor branch | The section heading being gone | Check 1 of each file reads the same section and reports the missing heading. Checks 2 and 3 now search the text check 1 read, so they still fail too. |
| `test_frontmatter_and_routing` in `loom-workflow/tests/handoff/test_handoff_skill_md.py` and in `loom-workflow/tests/recap-state/test_skill_md.py` | The same things as the class `TestFrontmatterAndRouting` above it, written a second time | That class, in the same file. |
| `loom-design/tests/spec/test_capture_intent_contract.py`: `test_station_summary_is_byte_identical_to_write_plan`, `test_station_summary_three_station_copies_byte_identical`, `test_station_summary_mismatch_missing_resource_and_negated_load_are_rejected` | The "Station summary" section of `capture-intent`, `write-spec` or `write-plan` leading to no file, to a different summary or to an instruction not to read it; also any added line in that section | `test_three_stations_route_to_one_identical_summary` in the same file, now the only test of that route. `test_summary_route_check_rejects_only_defects` tries it on one harmless line and five defects. **Narrower:** a section may hold other text, and the summary file has one fixed name. |
| Same file, `test_station_procedure_edit_leaves_workflow_copies_unchanged` | Nothing in the product: it added a line to a copy and compared files that the line could not change | None needed. |
| `loom-design/tests/spec/test_write_spec_contract.py::test_checker_rules_named_exist` and `_station_skill` in `loom-code/tests/test_simplified_station_text.py`, reading the route | The same route, a second and third time | The route test above. Both still read the summary file, by its name, for their own checks. |
| `test_tool_carries_no_station_summary` in `loom-design/tests/principles/test_principles_ratified_line.py` and in `loom-design/tests/interface/test_design_system_skill.py`, and the same line in `test_station_summaries_do_not_duplicate_reviewer_counts` | A tool skill carrying the station summary | `test_tool_skills_carry_no_station_table` in `test_capture_intent_contract.py`, for all three tool skills. It now looks for the shorter table heading the removed tests used. |
| `loom-code/tests/test_write_plan_shape_text.py::test_template_placeholder_names_table_and_diagram` | The "UI flows" section of `spec-minimal.md` losing its placeholder or gaining a line | `test_markdown_templates_carry_declared_fields` in `loom-code/tests/test_contract_manifest.py`, which now requires a heading and a placeholder for every section the contract manifest declares for a template. **Narrower:** the section may hold more than the placeholder. |

## Loosened content checks

| Test | What it protected against | What covers that now |
|---|---|---|
| `loom-code/tests/test_adversarial_version_metadata_sync.py::test_no_readme_states_a_loom_code_version_other_than_the_manifest` | Any `3.x.y` in the READMEs other than the current version | The same test checks versions of any major number written directly after the loom-code name. `test_readme_version_matches_manifest` and `test_current_release_metadata_is_synchronized` in `test_write_plan_station_text.py` check the main version lines and the table row. **Narrower:** a stale version elsewhere that does not follow the name, such as "Version 3.1.0 of loom-code" or "since 3.1.0", is not detected. |
| `loom-code/tests/test_adversary_routing.py::test_no_new_file_hand_lists_a_routed_recipe` | A recipe's name left in any file that its removal would not update | The same test checks every other tracked file it checked before. **Narrower:** any `CHANGELOG.md` is exempt; none needed there, because a changelog records history. |
| `loom-code/tests/test_reviewer_mechanical_evidence.py::test_reviewer_spells_the_lenses_path_one_way` | A number of citations of `lenses.md` other than four | The same test requires one citation, rejects the wrong spelling and checks that the file exists. **Narrower:** losing some but not all citations is not detected. |
| `loom-code/tests/test_probes_language_policy.py::_template_files` | A number of templates other than six | The helper requires at least one, and `test_templates_cjk_absent` checks each. **Narrower:** this file does not detect a missing template. Other tests open each current template by name: `tests/test_contract_template_copies.py` (`intent.md`, `PRINCIPLES-interview.md`, `KICKOFF-DEFAULTS.md`, `spec-minimal.md`), `loom-code/tests/test_plan_field_caps.py` (`plan.md`) and `loom-code/tests/test_review_json_template.py` (`attestation.json`). |
| `loom-code/tests/test_probes_charter_charter.py::test_charter_command_renders_complete_rows_on_valid_manifest` | An artifact without a row in the charter table, by a hand-kept count | The same test compares the row count with the artifacts in the manifest it supplies. |
| `loom-code/tests/test_preparation_json.py::test_readonly_json_typed_observations_and_text_parity` | A reported contract version other than `2.3.1` | The same test compares it with the version in `contract/manifest.yaml`. |
| `loom-workflow/tests/loom-memory/test_skill_contract.py::test_description_within_133_chars`, now `test_description_keeps_the_host_memory_trigger` | Any change to the loom-memory description | The same test keeps the block form and "your own memory". **Narrower:** losing "repo-wide", "asked to remember" or the recall, reconcile and forget wording, or negating the trigger, is not detected here. |
| `loom-workflow/tests/critique/test_mode_modules.py::retire_policy` | The first sentence of the critique description changing | None needed: this is fixture setup. It now replaces the whole description and requires exactly one replacement. |
| Same file, `policy_mentions`, and `loom-workflow/tests/scripts/test_critique_compaction.py::test_mode_routing_is_declared_before_either_lens` | "mode: proposal" and "mode: complexity" changing in the critique description | Both require the two mode names in the description. **Narrower:** the "mode:" form is not required there, and any word starting with "proposal" or "complexity" counts. |
| `loom-workflow/tests/critique/test_mode_modules.py::test_locate_actual_rule_rejects_entry_leak` and `loom-workflow/tests/loom-memory/test_skill_contract.py::test_operation_change_and_locate_boundaries` | None in the product: they copied a rule chosen by its position in the file | Both choose the paragraph by its content and still require the leaked copy to be rejected. |
| `loom-workflow/tests/skill-retro/test_prompts_parseable.py::test_retrospective_scope_accepts_current_snapshots_and_readable_targets`, `opening` and `readme` cases | The session scope being lost, negated or not starting with "Review" | The same test still requires past or completed and current Claude Code and Codex sessions, without a negation, plus "readable target". **Narrower:** the verb "Review" is not required. |
| Same test, `description` case | The same scope, as one phrase in the description | The same case requires each word separately and rejects a negation in the first sentence with "current". **Narrower:** the words may be in different sentences, "selected" and "target" are not required, and a negation in another sentence passes. |
| Description length limits: 133 characters in the loom-memory test above; 250 in `loom-design/tests/test_design_research_package.py`, `loom-design/tests/test_prototype_package.py` and `loom-code/tests/engineering-research/test_package.py`; 400 in the `capture-intent`, `write-spec`, `design-system` and `architecture-design` tests | One description growing past its own limit | The total budget in `tests/test_loom_skill_description_catalog.py`. Each test still requires a description that is not empty or that has its trigger words. **Narrower:** one description may be longer while the total stays within budget. Renamed because the name stated the limit: `test_description_within_cap` to `test_description_is_a_non_empty_block`, and `test_description_within_codex_limit_and_carries_triggers` to `test_description_carries_triggers`. |
| `loom-design/tests/spec/test_capture_intent_contract.py::test_loom_design_version_2_17_0_consistent` and `tests/test_file_preview_registration.py::test_plugin_listed_and_versions_synchronized`, root `README.md` section | A stale or missing version line, or any line above it | Both read the first line starting with "Version" and a version number in that plugin's section. **Narrower:** the line's place in the section is not checked. |
| `loom-code/tests/test_write_plan_station_text.py::test_current_release_metadata_is_synchronized`, "Five stations" | The words after the version in the root `README.md` changing | `test_root_readme_loom_code_section_version_matches_manifest` in the same file checks the version line. **Narrower:** the number of stations the line gives is not checked. |
| `loom-workflow/tests/loom-herdr/test_skill_md.py::test_description_requires_herdr_mention` and `test_no_background_trigger` | The skill triggering without herdr being named, in one fixed word order | The same tests require one description sentence with "herdr" and "only" or "explicitly", and one with "not", "background", "parallel" and "delegat", in any order. **Narrower:** what "only", "explicitly" and "not" refer to is not checked. |
| `loom-workflow/tests/project-retro/test_routing.py::test_japanese_furikaeri_routes_by_requested_purpose`, the two descriptions | "振り返り" leading to the wrong skill | The same test requires "振り返り" in both descriptions and "improve" in project-retro, and still checks the router phrases. **Narrower:** "improve" may be in another sentence than "振り返り", a negated trigger such as "never for 振り返り" passes, and "in-session recap of current progress" is not required. |
| `loom-workflow/tests/whats-next/test_contract.py::test_pre_completion_checks_cover_each_artifact_type_inline`, the description | Loss of the trigger outside a Loom change | The same test requires "outside" and "Loom change". **Narrower:** the two words in separate sentences, a negation, or losing "Use for" before them is not detected. |
| `tests/test_loom_skill_description_catalog.py::test_interactive_diagram_description_names_default_format_and_readback`, now `test_interactive_diagram_description_keeps_its_trigger_words` | Loss of drawing a diagram, reading back saved changes, or draw.io as the default | The new test requires "diagram", "saved" and "draw.io". **Narrower:** draw.io being the default, the old phrase "including draw.io files", and what the words say together are not checked: they may stand in unrelated sentences or be negated. |
| Same file, `test_entry_descriptions_claim_unnamed_feature_and_bug_fix_requests` | Four phrases changing: "fix a bug", "before editing", "loom is not named", "confirmed intent" | The same test requires the deciding words, "not named" among them. **Narrower:** "fix" and "before" are not required. The words may stand in unrelated places, "loom" and "not named" or "confirmed" and "intent" included, and a negation passes. |
| `loom-code/tests/test_session_start_loom_code_only_entry.py::test_write_plan_description_loom_code_only_keeps_entry_role` | "when loom-design is not installed" changing | The same test requires "loom-design" and "not installed", and still bans "not the entry". **Narrower:** the two in separate sentences, or a sentence that no longer says "when", are not detected. |
| `loom-code/tests/test_ship_risk_section_agent_decided_door.py::_door_criteria` | None in the product: it found the definition sentence by its position in the file | It finds the sentence by its opening words, "A one-way door is". The two copies must still agree. **Narrower:** the sentence may stand anywhere before the five classes. |
| `loom-code/tests/test_coding_style_contract.py::test_skill_routes_dbt_model_to_bundled_reference_and_validator` | "dbt SQL models" changing | The same test requires "dbt". **Narrower:** "SQL models" is not required, and a negated mention such as "Not for dbt" passes. |

The words each description must still contain are listed at the end of this file.

## Changed document sections

These shell tests are in `loom-workflow/tests/`. They read to the end of a section
instead of a fixed number of lines, and every required phrase stays. **Narrower**, wherever
the section is longer than the old window: a required phrase that moves further down
the same section still passes. They all load the new helper
`loom-workflow/tests/section_after.sh`, which prints one section of a file.

| Test | Old window | Now | Effect |
|---|---|---|---|
| `test-loom-memory-charter-pins.sh` checks 1, 2 | 20, 30 lines | Whole section | Phrases missing from the section still fail |
| `test-git-memory-privacy-gate-ref.sh` check 1 | 6 lines | To the next heading | Phrases missing before "Privacy gate" still fail |
| Same file, check 2 | The commit row only | Commit or PR row | **Narrower:** one live link is enough here. `git-memory/test_compose_commit.py` and `git-memory/test_compose_pr.py` each require their own link. |
| `test-git-memory-raw-footer-mandate.sh` checks 1, 2 | 60, 90 lines | Whole placement section | Phrases missing from the section still fail |
| Same file, check 3 | 15, 18 lines | Whole "Step 1" and merge sections | Phrases missing from either section still fail |
| Same file, check 5 | 26 lines | Whole caveat section; the refuted phrase is banned in the whole file | The ban is wider |
| `test-git-memory-carrier-doctrine.sh` check 1 | First 20 lines | Everything before the first `## ` heading | Phrases missing from the introduction still fail |
| Same file, checks 4, 5 | 25, 10 lines | Whole `non-loom-pr.md`, whole `SKILL.md` | The bans are wider; the caveat heading and the checkpoint text must still exist |
| `test-privacy-gate-compose-commit.sh` checks 1–3, 4 | 30, 15 lines | Gate section; advisory to the next heading | Phrases missing from the section still fail |
| `test-privacy-gate-compose-pr.sh` checks 1–3 | 30 lines | Gate section | Phrases missing from the section still fail |
| Same file, check 4 | 30 lines | `quality_note` is banned in the whole file | The ban is wider; check 1 still reports a missing gate section |
| `test-privacy-judge-spec.sh` checks 1–5 | 25 or 30 lines | Each its own section | Phrases missing from their section still fail |

## Loosened time limits

No case was removed. **Narrower** in every row: a delay that ends before the new limit
is not detected. A program that never ends still fails.

Rows marked **ready first** also start the product's own limit only once the fake
program has reported that it is running, or has exited. The fake's start-up then does
not count towards that limit, so the limit itself can be short.

| Test | Old | Now | What still catches a hang |
|---|---|---|---|
| `loom-workflow/tests/loom-interactive-diagram/test_wait_nonfinite_arguments.py::test_wait_nonfinite_rejected` | 0.5 s | 45 s | The limit; a value wrongly accepted also fails on the exit code or on `READY` |
| `loom-workflow/tests/loom-interactive-diagram/test_wait_for_save.py`: `line_from`, `test_changed_save_reports_after_ready`, `test_unchanged_save_and_unrelated_sibling_time_out`, `test_missing_diagram_is_named`, `test_disappearing_diagram_is_named`, `test_unreadable_diagram_is_named` | 2 s | 45 s | The limit |
| Same file, `start_wait` default waiter timeout | 0.3 s | 60 s | It is longer than the 45 s limit, so a missed change fails. The case that expects a timeout passes 0.3 s itself. |
| `loom-code/tests/test_external_review.py::test_agy_discovery_times_out_when_descendant_holds_stdout` | 9 s | 45 s; product limit 1 s, **ready first** | The fake program ends by itself only after 60 s |
| Same file, `test_codex_discovery_times_out_when_app_server_never_answers` | Product limit 6 s, including the start | Product limit 1 s, **ready first** | The fake program answers after 60 s, so the reported reason differs |
| Same file, `test_codex_discovery_keeps_stdin_open_for_model_list`, `test_list_mode_runs_without_a_record` | Product limit 15 s, including the start | Product limit 15 s, **ready first** | The product limit |
| Same file, `test_discovery_prints_no_progress` | Product limit 15 s | Product limit 45 s | The product limit |
| Same file, `test_agy_discovery_exit_with_lingering_descendant_is_not_timeout` | 8 s | 45 s | The test sets the discovery limit to 45 s, so waiting for it fails |
| Same file, `test_review_stage_times_out_when_descendant_holds_stdout` | 15 s | 45 s; probe limit 2 s and review limit 3 s, **ready first** | The fake program ends by itself only after 60 s |
| Same file, `test_codex_exit_before_answer_reports_exit_code` | `CODEX_DISCOVERY_TIMEOUT`, 15 s | 45 s | The test sets the discovery limit to 45 s, so waiting for it fails |
| `loom-code/tests/test_external_review_adversarial.py::test_codex_app_server_descendant_holds_stdout_times_out` | 10 s | 45 s | The fake program ends by itself only after 60 s (previously 30 s) |
| Same file, `test_unreadPromptOverPipeBuffer_timesOutAtLimit` | 15 s | 45 s; probe limit 2 s and review limit 3 s, **ready first** | The fake program ends by itself only after 60 s |

**The fakes no longer read their input.** The fake programs behind five of these tests now
recognise the probe as their first run instead of by reading the prompt. These tests
therefore no longer detect two product faults. Breaking the product in each way, before and
after the change, gave this list:

| Fault | Tests that no longer detect it | Two of the tests that still do |
|---|---|---|
| The product never closes the program's input | `test_agy_discovery_exit_with_lingering_descendant_is_not_timeout`, `test_agy_discovery_times_out_when_descendant_holds_stdout`, `test_discovery_prints_no_progress`, `test_review_stage_times_out_when_descendant_holds_stdout` | `test_json_result_unchanged_with_progress`, `test_step_shorter_than_interval_prints_no_progress` |
| The product never sends the input | `test_review_stage_times_out_when_descendant_holds_stdout`, `test_unreadPromptOverPipeBuffer_timesOutAtLimit` | `test_codex_discovery_keeps_stdin_open_for_model_list`, `test_list_mode_runs_without_a_record` |

All are in `loom-code/tests/test_external_review.py`, except
`test_unreadPromptOverPipeBuffer_timesOutAtLimit`.

**Remaining bound.** A start can still be too slow, because 45 s must stay below the
60 s after which the fakes end by themselves. A test that starts one program tolerates
a start of a little over 40 s. A test that starts two in turn under one 45 s limit
tolerates about 20 s for each: the two review-limit tests and
`test_codex_exit_before_answer_reports_exit_code`.

## Changed for isolation only

No check was removed from these files:

- `tests/conftest.py`, `loom-code/tests/conftest.py`, `loom-workflow/tests/skill-retro/conftest.py`, and the new `loom-design/tests/conftest.py`, `loom-workflow/tests/conftest.py` and `loom-workflow/tests/git-memory/conftest.py`; they all call the new `loom-code/tests/isolated_environment.py`, which the new `loom-code/tests/test_isolated_environment.py` checks
- `loom-workflow/tests/test-memory-grep-verify.sh`, `test-memory-grep-verify-merged.sh`, `test-memory-grep-verify-strict.sh`, `test-agy-validate-skill-folder.sh`, `test-adversarial-agy-skill-folder.sh`, and the new `isolate_git.sh` they all load
- `claude-only/file-preview/tests/diff.unit.ts`

`test_no_check_breaks_when_kinds_are_edited_added_and_removed` in
`loom-code/tests/test_adversary_routing.py` also changed for isolation: its copy is now
its own git repository. The loosened check in that file is listed above.

## Changed for the release only

The version comparisons in `loom-code/tests/test_write_plan_station_text.py`,
`loom-design/tests/spec/test_capture_intent_contract.py`,
`loom-workflow/tests/scripts/test_release_metadata.py` and
`tests/test_file_preview_registration.py` name the new versions and are otherwise unchanged,
except for the 1.5.1 heading listed under removed checks and the root `README.md` section
checks listed under loosened content checks.

## Checks kept on purpose

The user decided on 2026-12-28 to keep three kinds of check, and Acceptance 4 of the
intent names them as exceptions: an ordinary edit can still fail them.

### Skill trigger words

14 of the 35 skill descriptions must still contain the words below, because they decide
when the skill triggers or which other skill it names. Everything else in a description
can be reworded while the total stays within budget. The list comes from replacing all 35
descriptions with neutral text and reading every test that then failed.

| Skill | Words its description must contain |
|---|---|
| `capture-intent` | "feature", "bug", "edit", "loom", "not named", "typo", "rename", "non-software" |
| `write-plan` | "confirmed", "intent", "loom-design", "not installed" |
| `coding-style` | "dbt" |
| `architecture-design` | "架構規則", "アーキテクチャ" |
| `design-system` | "視覺設計系統", "デザインシステム" |
| `critique` | "proposal", "complexity" |
| `handoff` | "handoff", "recap-state", "in-session", and "wrap up" or "save state" |
| `loom-herdr` | one sentence with "herdr" and "only" or "explicitly"; and one sentence with "not", "background", "parallel" and "delegat" |
| `loom-interactive-diagram` | "diagram", "saved", "draw.io" |
| `loom-memory` | "your own memory" |
| `project-retro` | "振り返り", "improve" |
| `recap-state` | "/recap", "in-session", "away-summary", "振り返り", "我們" or "剛剛", and "where were we" or "I'm lost" |
| `skill-retro` | "past" or "completed", "current", "Claude Code", "Codex", "readable"; no "not", "never", "exclude" or "forbid" in the first sentence with "current" |
| `whats-next` | "outside", "Loom change" |

Some old phrases stay banned from descriptions: "not the entry" and "starting work without
a plan" in `write-plan`, "bug report" in `maintain`, and "installed skill" or "installed
target skill" in `skill-retro`.

### The loom-memory Record section

`loom-workflow/tests/loom-memory/test_skill_contract.py::test_record_section_matches_the_digest_the_cold_reader_eval_was_run_against`
fails on any change to the words of the "Record" section in
`loom-workflow/skills/loom-memory/references/record.md`. The failure means the evaluation in
`evals/record-timing.md` must be run again on the new text.

### Word limits on documents

| Document | Limit |
|---|---|
| `write-plan` `SKILL.md` body | Under 3,750 words; its "Decision boundary" section 90 |
| `loom-code` session-start hook output | 2,639 words |
| `capture-intent` `SKILL.md` body | 3,500 words |
| `capture-intent` `references/interview.md` | 1,200 words |
| `write-spec` `SKILL.md` | 1,913 words; under 2,944 together with `references/product-confirmation.md` |
| `write-spec` `references/spec-forms.md` | 900 words |
| `write-spec` `references/ui-flows.md` | 700 words |
| `design-system` and `product-principles` `SKILL.md` bodies | 2,500 words each |
| `architecture-design` `SKILL.md` body | 1,500 words |
| `loom-memory`, `loom-visualization` and `second-opinion` `SKILL.md` | 4,500 words each |
| `whats-next` `SKILL.md` | 1,138 words |
| `loom-visualization` `trigger-card.md` and `trigger-card-coexist.md` | 181 words each |
| `handoff` and `recap-state` `SKILL.md` bodies | 6,500 tokens each, counted as 26,000 characters |

For a `SKILL.md` without "body", the frontmatter counts too, so a longer description uses
part of that limit.

### Copies that must stay identical

These checks are not among the three exceptions, but an edit can still fail them: they
fail when one copy is edited alone, and pass once every copy has the same edit.

| Copies | Test |
|---|---|
| `references/station-summary.md` in the `capture-intent`, `write-spec` and `write-plan` skills | `loom-design/tests/spec/test_capture_intent_contract.py` |
| `intent.md`, `PRINCIPLES-interview.md`, `KICKOFF-DEFAULTS.md` and `spec-minimal.md` in `loom-code/contract/templates/`, and their copies in loom-design | `tests/test_contract_template_copies.py` |
| `intent.md`, `PRINCIPLES-interview.md`, `spec-minimal.md` and `plan.md` in the same folder, and their copies in the `write-plan` references | `loom-code/tests/test_write_plan_station_text.py` |
| `dispatch-profile.md`, `dispatch-failure.md`, `antigravity-tools.md` and `opencode-tools.md` in the `write-plan`, `build` and `closing-review` references | `tests/test_skill_capability_boundaries.py`; `loom-code/tests/test_agy_tool_mapping.py` for `opencode-tools.md` |
| The "Second vendor" section of `second-vendor.md` in `write-plan`, and the `closing-review` reference that repeats it | `loom-code/tests/test_review_convergence_contract.py`, which `test_adversary_routing.py` runs again |
| The definition and the five classes in `one-way-door.md`, in `write-plan` and `ship` | `loom-code/tests/test_ship_risk_section_agent_decided_door.py` |
| The `dbt-model-style` skill and its copy in `coding-style` | `tests/test_coding_style_dbt_copy_identity.py` |
| Rules one to three in `trigger-card.md` and `trigger-card-coexist.md` | `loom-workflow/tests/scripts/test_visualization_card_hook.py` |
| `trigger-card.md` and `loom-workflow/rules/AGENTS.md`, generated from it by `scripts/sync_codex_manifests.py --all` | `tests/test_sync_codex_manifests.py` |
| `memory-store-index.md` in the `loom-memory` templates, which must equal what the skill's own program generates | `loom-workflow/tests/loom-memory/test_loom_memory.py` |

The list comes from adding a different line to every section of the skill, agent, template
and README documents and reading each test that then failed. When every copy had the same
line, the rule file was regenerated, and the generated index, `record.md` and `ui-flows.md`
(close to its word limit) had no added line, no test failed.
