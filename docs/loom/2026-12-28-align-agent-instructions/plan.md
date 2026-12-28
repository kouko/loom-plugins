# Align agent instructions with current behaviour — plan
intent: 2026-12-28-align-agent-instructions@2efecb65
charter: 1.1

## Current State Evidence
- Forward: `loom-code/hooks/session-start:96` says "exactly three times"; pinned by `loom-code/tests/test_session_start_words.py`; READMEs in loom-code, loom-design and the root repeat the count.
- Reverse: `loom-code/opencode/loader.js` prepends the plugin root to roles; `antigravity-tools.md` passes absolute role paths; Claude Code substitutes `${CLAUDE_PLUGIN_ROOT}` in agent bodies.
- Error: `loom-code/scripts/check-skill-crossrefs.py` checks backtick paths ending in `.md` only, so roles citing `contract/manifest.yaml` or `scripts/loom_checker/xcresult.py` have no existence check.
- Data: `skill-retro/scripts/main.py:339` and its `SKILL.md:18` assume 4 characters per token; the current published ratio is 2.5M characters per 1M tokens.
- Boundary: earlier decisions checked by file history; the 1M-context Sonnet choice is kept, its version and ratio are replaced because the model changed.

## Task DAG

### Wave 0 — independent groups

**W0-01 State when to ask**  acceptance: 1, 2
- Files: loom-code/hooks/session-start (entry), loom-code/tests/test_session_start_words.py, README.md, loom-code/README*.md, loom-design/README*.md
- Test: A1 positive: hook_names_three_points_and_ask_cases; negative: hook_has_no_exact_count. A2 positive: changed_premise_reopens_confirmed_choice; boundary: other_choices_stay_agent_decided.
- Risk: Preserves pins in test_session_start_words.py except the count sentence. Agent-decided: station procedures that require asking stay valid; README wording is checked by reading, with no permanent prose test.

**W0-02 Give role files a plugin root**  acceptance: 3, 4, 7, 8
- Files: loom-code/agents/, loom-code/scripts/check-skill-crossrefs.py (entry), loom-code/skills/build/references/recovery.md, loom-code/skills/closing-review/references/absence-recovery.md, loom-code/tests/
- Test: A3 positive: each_role_defines_root; negative: undefined_root_reported. A4 positive: missing_role_file_reported; boundary: non_md_role_path_checked. A7 positive: reviewer_reads_only; negative: edit_rule_absent. A8 positive: other_roles_keep_edit_rule; boundary: three_roles_exactly.
- Risk: Widens test_check_skill_crossrefs.py; recovery-rule tests preserved with updated paths. Agent-decided: define the root in each role file, not at dispatch, because write-spec dispatches without the shared profile.

**W0-03 Align skill-retro with the current model**  acceptance: 5, 6
- Files: loom-workflow/skills/skill-retro/scripts/main.py (entry), loom-workflow/skills/skill-retro/scripts/report.py, loom-workflow/skills/skill-retro/SKILL.md, loom-workflow/skills/skill-retro/agents/, loom-workflow/skills/skill-retro/references/, loom-workflow/tests/skill-retro/
- Test: A5 positive: known_length_gives_published_token_estimate; boundary: skill_limit_equals_window_at_same_ratio. A6 positive: skill_retro_names_only_existing_skills; negative: retired_skill_names_absent.
- Risk: Preserves tests in loom-workflow/tests/skill-retro/, updating version pins. Agent-decided: one ratio constant, with a test tying the SKILL.md limit to it; no new blocking script.

**W0-04 Repair git-memory references**  acceptance: 6, 7, 8
- Files: loom-workflow/skills/git-memory/protocols/privacy-judge-spec.md, loom-workflow/skills/git-memory/protocols/compose-commit.md, loom-workflow/skills/git-memory/scripts/privacy-scan.py (entry), loom-code/scripts/check_contract_citations.py, loom-code/tests/test_check_contract_citations.py
- Test: A6 positive: citation_scan_clean; negative: missing_record_paths_absent. A7 positive: layer_two_sentence_complete; negative: truncated_clause_absent. A8 positive: malformed_verdict_blocks; boundary: dispatch_failure_blocks.
- Risk: Safeguard text: both fail-closed conditions stay word for word; only citations go. Existing privacy tests preserved. Both scripts change comments and the empty debt list only.

**W0-05 Correct remaining text**  acceptance: 6, 7, 8
- Files: loom-code/skills/build/references/implementation.md, loom-code/skills/write-plan/references/no-intent-interview.md, loom-workflow/skills/recap-state/references/seven-block-schema.md, loom-workflow/skills/loom-visualization/references/fidelity-check.md, loom-workflow/skills/loom-interactive-diagram/SKILL.md, loom-code/tests/test_engineering_quality_contract.py, loom-workflow/tests/recap-state/test_seven_block_schema.py
- Test: A6 positive: diagram_skill_defines_plugin_root; negative: retired_docs_review_name_absent. A7 positive: both_parallel_rules_share_exceptions; negative: handwriting_advice_absent. A8 positive: parallel_default_kept; boundary: dependent_tasks_sequential.
- Risk: The recap lineage pin is narrowed by one obsolete path assertion; other cases preserved.

### Wave 1 — release

**W1-01 Release metadata**  after: W0-01, W0-02, W0-03, W0-04, W0-05  acceptance: 6
- Files: loom-code/, loom-design/, loom-workflow/, README.md
- Test: A6 positive: version_pins_synchronized; boundary: changelog_entries_present.
- Risk: Minor bumps for loom-code and loom-workflow, patch for loom-design. Edit each `.claude-plugin/plugin.json`, run the sync script, add CHANGELOG entries, README versions and pin tests.

## Simplicity check
- Keep role citations as written and define the root in one sentence per role — taken
- Limit the wider file check to role files, with no placeholder resolution — taken
- Merge the README task into the asking-rule task — taken
- Leave the two recovery references unchanged too — declined: stations read them in other repositories, where `loom-code/contract/manifest.yaml` does not resolve

## Questions asked
① — what — 「照上一則的提案開始做，可以嗎？回答「是」也代表同意在檢查通過後推送分支，並開一個等待合併的 PR；合併仍由你另外決定。」

## Risks
1. Role loading was observed only on Claude Code; acceptance testing must disclose Codex, OpenCode and Antigravity as untested, and nobody runs `agy`.
2. The 2.5 characters-per-token figure is a published average; JSON may differ, so estimates stay labelled approximate.
3. user-decided — change the asking rule together with the other fixes, because an agent holding to old decisions after conditions change produces odd implementations.
