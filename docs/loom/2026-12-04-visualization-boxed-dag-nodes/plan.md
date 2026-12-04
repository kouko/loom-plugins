# loom-visualization boxed DAG nodes, wide-diagram width and prose-pipe fix — plan
intent: 2026-12-04-visualization-boxed-dag-nodes@c1f91075b
spec: docs/loom/2026-12-04-visualization-boxed-dag-nodes/spec.md@c1f91075b
charter: 1.1

## Task DAG

Wave 1 fixes the check and builds both candidate approaches; wave 2 compares them on the fixture and keeps the winner; wave 3 releases.

**W1-01 Prose-pipe false positive**  after: none  acceptance: 1
- Files: loom-workflow/skills/loom-visualization/scripts/checks_ascii.py, loom-workflow/tests/loom-visualization/test_ascii_checks.py
- Test: A1 positive: prose_pipe_over_v_word_no_issue; negative: ascii_broken_pipe_flagged_with_line_col.
- Risk: restore standalone guard on `|`/`v` and `^`/`|` pairs (spec REQ-1); `test_ascii_checks.py` and `test_adversarial_ascii_connectors.py` cases preserved, coverage widened.

**W1-02 Generator spike**  after: none  acceptance: 2, 4
- Files: docs/loom/2026-12-04-visualization-boxed-dag-nodes/evidence/gen_dag_spike.py
- Test: A2 positive: spike_boxed_nodes_pass_align; boundary: spike_body_over_three_lines_rejected. A4 positive: spike_default_width_180; boundary: spike_named_width_overrides_default.
- Risk: spike only, outside the skill tree; no `generate.py` route or skill test until it wins (plan review); node interior via `width.render_structured_node` (spec agent-decided).

**W1-03 Boxed style, selection rule and width in template 12**  after: W1-01  acceptance: 2, 3, 4, 7
- Files: loom-workflow/skills/loom-visualization/templates/12-task-dependencies.md, loom-workflow/skills/loom-visualization/SKILL.md, loom-workflow/tests/loom-visualization/test_templates.py, loom-workflow/tests/loom-visualization/test_references.py
- Test: A2 positive: template_12_boxed_block_passes_align; boundary: template_12_has_no_72_rule. A3 positive: template_12_states_style_condition; boundary: template_12_has_no_72_rule. A4 positive: template_12_width_180; negative: template_12_has_no_72_rule. A7 positive: step4_lists_ascii_check; boundary: step4_states_blank_line_rule.
- Risk: rewrites pinned template 12; `test_templates.py:147` block count updated, existing pins preserved; 180 scoped to template 12 (spec agent-decided).

**W2-01 Fixture comparison**  after: W1-02, W1-03  acceptance: 5, 6
- Files: docs/loom/2026-12-04-visualization-boxed-dag-nodes/comparison.md, docs/loom/2026-12-04-visualization-boxed-dag-nodes/evidence/fixture-dag.json
- Test: A5 positive: comparison records 35/35 edges per approach; boundary: widest line ≤180. A6 positive: align.py exit recorded per approach; boundary: winner named with reason.
- Risk: generator side runs the spike on the fixture JSON (deterministic); one fresh agent, not an implementer, hand-draws from template 12 (agent-decided, writer ≠ judge).

**W2-02 Keep the winner**  after: W2-01  acceptance: 6
- Files: loom-workflow/skills/loom-visualization/scripts/gen_dag.py, loom-workflow/skills/loom-visualization/scripts/generate.py, loom-workflow/tests/loom-visualization/test_dag_generator.py, loom-workflow/skills/loom-visualization/templates/12-task-dependencies.md, loom-workflow/skills/loom-visualization/SKILL.md, docs/loom/2026-12-04-visualization-boxed-dag-nodes/evidence/gen_dag_spike.py
- Test: A6 positive: skill_routes_to_winning_approach; negative: losing_approach_removed.
- Risk: template wins → delete spike only; generator wins → promote spike to `scripts/gen_dag.py`, add `dag` route and A2/A4 tests, trim template's hand-drawn boxed section (user-decided).

**W3-01 Release loom-workflow 5.30.0**  after: W2-02  acceptance: 8
- Files: loom-workflow/.claude-plugin/plugin.json, loom-workflow/CHANGELOG.md, loom-workflow/README.md, loom-workflow/README.ja.md, loom-workflow/README.zh-TW.md, README.md, loom-workflow/tests/scripts/test_release_metadata.py
- Test: A8 positive: release_metadata_synchronized; negative: package_suite_full_run.
- Risk: minor bump; derived manifests via `scripts/sync_codex_manifests.py --all`; check 5.30.0 still free on origin/main before finalize-review.

## Simplicity check
- Build the generator as a spike under the change's evidence folder; promote to the skill only if it wins — taken
- Drop three W1-03 tests that only prove a missing pin fails — taken
- Record W2-01's checks inside comparison.md instead of named test functions — taken
- Run the generator deterministically and dispatch one fresh agent only for the hand-drawn side — taken

## Questions asked
① — what — 兩種樣式怎麼選：由 Skill 寫死條件（推薦），還是讓 agent 自由判斷？
① — what — 產生器與手畫範例比較完後：只留贏的那個（推薦），還是兩個都留？
① — what — 寬度：固定預設 180、使用者可改（推薦），還是另外試做自動偵測終端機寬度？
① — consequence — 你回答「好」也等於同意：之後實作、自動審查都通過後，會自動推送分支並開一個待合併的 PR；合併仍是你另外決定。

## Risks
1. Acceptance 5 and 6 are drawing behaviour; only fresh agents drawing the fixture prove them, not unit tests.
2. Run suites with `env -u FORCE_COLOR -u CLAUDE_CODE_SESSION_ID`; both leak into nested pytest on this host.
3. Never commit the original lineage's model names; the anonymized fixture from 2026-12-03 is the only data.
4. A box repeated inside one code block is a template rule, not a check: `align.py` passes it (verified in W2-02), so reviewers must read for it.
