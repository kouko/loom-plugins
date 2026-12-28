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

## Loosened content checks

| Test | What it protected against | What covers that now |
|---|---|---|
| `loom-code/tests/test_adversarial_version_metadata_sync.py::test_no_readme_states_a_loom_code_version_other_than_the_manifest` | Any `3.x.y` in the READMEs other than the current version | The same test checks versions of any major number written directly after the loom-code name. `test_readme_version_matches_manifest` and `test_current_release_metadata_is_synchronized` in `test_write_plan_station_text.py` check the main version lines and the table row. **Narrower:** a stale version elsewhere that does not follow the name, such as "Version 3.1.0 of loom-code" or "since 3.1.0", is not detected. |
| `loom-code/tests/test_adversary_routing.py::test_no_new_file_hand_lists_a_routed_recipe` | A recipe's name left in any file that its removal would not update | The same test checks every other tracked file it checked before. **Narrower:** any `CHANGELOG.md` is exempt; none needed there, because a changelog records history. |
| `loom-code/tests/test_reviewer_mechanical_evidence.py::test_reviewer_spells_the_lenses_path_one_way` | A number of citations of `lenses.md` other than four | The same test requires one citation, rejects the wrong spelling and checks that the file exists. **Narrower:** losing some but not all citations is not detected. |
| `loom-code/tests/test_probes_language_policy.py::_template_files` | A number of templates other than six | The helper requires at least one, and `test_templates_cjk_absent` checks each. **Narrower:** this file does not detect a missing template. Other tests open each current template by name: `tests/test_contract_template_copies.py` (`intent.md`, `PRINCIPLES-interview.md`, `KICKOFF-DEFAULTS.md`, `spec-minimal.md`), `loom-code/tests/test_plan_field_caps.py` (`plan.md`) and `loom-code/tests/test_review_json_template.py` (`attestation.json`). |
| `loom-code/tests/test_probes_charter_charter.py::test_charter_command_renders_complete_rows_on_valid_manifest` | An artifact without a row in the charter table, by a hand-kept count | The same test compares the row count with the artifacts in the manifest it supplies. |
| `loom-code/tests/test_preparation_json.py::test_readonly_json_typed_observations_and_text_parity` | A reported contract version other than `2.3.1` | The same test compares it with the version in `contract/manifest.yaml`. |
| `loom-workflow/tests/loom-memory/test_skill_contract.py::test_description_within_133_chars` | Any change to the loom-memory description | The same test keeps the 133-character limit, the block form and "your own memory". **Narrower:** losing "repo-wide", "asked to remember" or the recall, reconcile and forget wording is not detected here. |
| `loom-workflow/tests/critique/test_mode_modules.py::retire_policy` | The first sentence of the critique description changing | None needed: this is fixture setup. It now replaces the whole description and requires exactly one replacement. |
| `loom-workflow/tests/skill-retro/test_prompts_parseable.py::test_retrospective_scope_accepts_current_snapshots_and_readable_targets` | The session scope being lost, negated or not starting with "Review" | The same test still requires past or completed and current Claude Code and Codex sessions, without a negation, plus "readable target". **Narrower:** the verb "Review" is not required. |

## Changed document sections

These shell tests are in `loom-workflow/tests/`. They read to the end of a section
instead of a fixed number of lines, and every required phrase stays. **Narrower**, wherever
the section is longer than the old window: a required phrase that moves further down
the same section still passes.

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

| Test | Old | Now | What still catches a hang |
|---|---|---|---|
| `loom-workflow/tests/loom-interactive-diagram/test_wait_nonfinite_arguments.py::test_wait_nonfinite_rejected` | 0.5 s | 45 s | The limit; a value wrongly accepted also fails on the exit code or on `READY` |
| `loom-workflow/tests/loom-interactive-diagram/test_wait_for_save.py`: `line_from`, `test_changed_save_reports_after_ready`, `test_unchanged_save_and_unrelated_sibling_time_out`, `test_missing_diagram_is_named`, `test_disappearing_diagram_is_named`, `test_unreadable_diagram_is_named` | 2 s | 45 s | The limit |
| Same file, `start_wait` default waiter timeout | 0.3 s | 60 s | It is longer than the 45 s limit, so a missed change fails. The case that expects a timeout passes 0.3 s itself. |
| `loom-code/tests/test_external_review.py::test_agy_discovery_times_out_when_descendant_holds_stdout` | 9 s | 45 s | The fake program ends by itself only after 60 s |
| Same file, `test_agy_discovery_exit_with_lingering_descendant_is_not_timeout` | 8 s | 45 s | The test sets the discovery limit to 45 s, so waiting for it fails |
| Same file, `test_review_stage_times_out_when_descendant_holds_stdout` | 15 s | 45 s | The fake program ends by itself only after 60 s |
| Same file, `test_codex_exit_before_answer_reports_exit_code` | `CODEX_DISCOVERY_TIMEOUT`, 15 s | 45 s | The test sets the discovery limit to 45 s, so waiting for it fails |
| `loom-code/tests/test_external_review_adversarial.py::test_codex_app_server_descendant_holds_stdout_times_out` | 10 s | 45 s | The fake program ends by itself only after 60 s (previously 30 s) |
| Same file, `test_unreadPromptOverPipeBuffer_timesOutAtLimit` | 15 s | 45 s | The fake program ends by itself only after 60 s |

## Changed for isolation only

No check was removed from these files:

- `tests/conftest.py`, `loom-code/tests/conftest.py`, `loom-workflow/tests/skill-retro/conftest.py`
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
except for the 1.5.1 heading listed under removed checks.

## Phrase checks kept on purpose

Checks on words that decide when a skill triggers are kept, so rewording those
particular words in a skill description still fails a test. Examples are "in-session"
in handoff, "away-summary" in recap-state and "dbt SQL models" in coding-style.
