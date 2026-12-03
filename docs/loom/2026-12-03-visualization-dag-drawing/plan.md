# loom-visualization DAG drawing and plain-ASCII connector checks — plan
intent: 2026-12-03-visualization-dag-drawing@93b55ce46
spec: docs/loom/2026-12-03-visualization-dag-drawing/spec.md@93b55ce46
charter: 1.1

## Task DAG

Wave 1 builds the check, the palette and the template; wave 2 releases.

**W1-01 Plain-ASCII connector check**  after: none  acceptance: 3, 4
- Files: loom-workflow/skills/loom-visualization/scripts/checks_ascii.py, loom-workflow/skills/loom-visualization/scripts/align.py, loom-workflow/skills/loom-visualization/scripts/checks_kink.py, loom-workflow/tests/loom-visualization/test_ascii_checks.py, loom-workflow/tests/loom-visualization/test_ascii_cli.py
- Test: A3 positive: ascii_broken_pipe_flagged_with_line_col; negative: ascii_aligned_dag_no_drift. A4 positive: existing_box_drawing_tests_unchanged; boundary: gfm_and_ascii_only_table_not_seams.
- Risk: new module wired in align.py; activate on ASCII connector signature only (agent-decided, spec). Existing `test_ascii_cli.py` join/handoff cases are coverage spec: preserved; narrow checks_kink blocks deleted only if subsumed.

**W1-02 Box-drawing palette reference**  after: none  acceptance: 5
- Files: loom-workflow/skills/loom-visualization/references/box-drawing-palette.md, loom-workflow/skills/loom-visualization/SKILL.md, loom-workflow/tests/loom-visualization/test_references.py
- Test: A5 positive: palette_covers_ascii_graph_styles_and_uses; negative: skill_step4_without_palette_pointer_fails.
- Risk: reference file plus one pointer in SKILL.md Step 4 hand-drawing paragraph (agent-decided, spec). Run `loom-code/scripts/check-skill-crossrefs.py` and `check_contract_citations.py` locally; CI-only checks missed a new reference before.

**W1-03 DAG / lineage template rewrite**  after: W1-01, W1-02  acceptance: 1, 2
- Files: loom-workflow/skills/loom-visualization/templates/12-task-dependencies.md, loom-workflow/skills/loom-visualization/SKILL.md, loom-workflow/tests/loom-visualization/test_templates.py, docs/loom/2026-12-03-visualization-dag-drawing/lineage-fixture.md
- Test: A1 positive: dag_signal_routes_to_template_12; negative: template_12_ascii_has_no_plus_arrow. A2 positive: template_dag_every_node_connected; boundary: lineage_fixture_redrawn_by_acceptance_tester.
- Risk: rewrites pinned template; `test_templates.py` join-column pin narrows to box-drawing seams, label and parallel-join pins preserved. Fixture anonymized, same edges and name lengths (agent-decided, public repo).

**W2-01 Release loom-workflow 5.29.0**  after: W1-01, W1-02, W1-03  acceptance: 6
- Files: loom-workflow/.claude-plugin/plugin.json, loom-workflow/CHANGELOG.md, loom-workflow/README.md, loom-workflow/README.ja.md, loom-workflow/README.zh-TW.md, README.md, loom-workflow/tests/scripts/test_release_metadata.py
- Test: A6 positive: release_metadata_synchronized; negative: package_suite_full_run.
- Risk: minor bump (new reference, check behaviour); derived manifests via `scripts/sync_codex_manifests.py --all`, never hand-edited. Bump before finalize-review.

## Simplicity check
- Palette pointer only in SKILL.md Step 4 (on every hand-drawn path), not in six hand-drawn templates — taken
- Extend glyphs.py/checks_seam with `+ - |` instead of a new check module — declined: would read GFM and ascii_only tables as seams.

## Questions asked
① — what — 要不要先貼一張爛圖讓我確認原因，還是直接照 A 開一個 intent？
① — what — 要我照「A + B」開始嗎？
① — consequence — 你回答「好」等於同意：這份 intent 成立；之後實作、自動審查都通過後，會自動推送分支並開一個待合併的 PR。
① — what — 你選哪一種？（只寫進 DAG 範例／整張表搬進 SKILL.md／這次不加）

## Risks
1. Acceptance 2 is model behaviour; only the acceptance tester redrawing the anonymized fixture proves it, not unit tests.
2. A broad ASCII seam check may flag prose pipes; the activation signature and GFM-table boundary case guard it.
3. Run suites with `env -u FORCE_COLOR -u CLAUDE_CODE_SESSION_ID`; both leak into nested pytest on this host.
4. Review Round 2 kept a blocker from line-level table guesses; agent-decided re-look: detect markdown tables per region by the GFM delimiter row only.
5. user-decided — trunk took 5.27.0 (#196) and 5.28.0 (#198) during ship, so the release became 5.29.0 after sync-trunk; the user asked for one more review of the merged content (「合併後重新做一次審查」, 2026-12-04), a fourth functional digest beyond the three-digest episode limit.
