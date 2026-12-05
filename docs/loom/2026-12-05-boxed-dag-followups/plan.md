# Boxed-DAG follow-ups: three record fixes and the loom-workflow 5.31.1 release — plan
intent: 2026-12-05-boxed-dag-followups@9a169e101
charter: 1.1

## Current State Evidence
- Forward: loom-workflow/skills/loom-visualization/templates/12-task-dependencies.md:35-36 already scopes the 40-cell budget to generator payloads; :43 sets the 180-column default ceiling.
- Reverse: loom-workflow/skills/loom-visualization/references/node-structure.md:36-39 states the 40-cell budget with no scope, so it reads as governing template 12's boxed nodes too.
- Error: docs/loom/memory/word-context-for-v-glyphs-lives-in-one-shared-predicate.md:32-33 counts "(14 here)" — no recorded run shows 14; :6 sources omit the narrowing commit; the width-deferral decision lives only inside the merged change store.
- Data: docs/loom/2026-12-04-visualization-boxed-dag-nodes/evidence/acceptance-test-evidence.md:284 records a 23-input differential and :508 a 24-input one; both carry broken-diagram inputs N1–N8.
- Boundary: loom-workflow/tests/loom-visualization/test_references.py:624-626 pins "40" and "width budget" in node-structure.md; :642-644 forbids any "docs/loom" citation there.

## Task DAG

Wave 1 repairs the three text records in parallel (no file overlaps); wave 2 releases loom-workflow.

**W1-01 Memory-entry count and sources**  after: none  acceptance: 1
- Files: docs/loom/memory/word-context-for-v-glyphs-lives-in-one-shared-predicate.md
- Test: A1 positive: entry_count_matches_recorded_runs; boundary: sources_cite_fix_and_narrowing_commits.
- Risk: Replace "(14 here)" with the evidence-recorded population (8 broken-diagram inputs N1–N8 inside a 23/24-input differential) or drop the parenthetical; append ", narrowed in 1caee2aa7" to sources; frontmatter stays valid.

**W1-02 Width-budget scope in node-structure.md**  after: none  acceptance: 2
- Files: loom-workflow/skills/loom-visualization/references/node-structure.md
- Test: A2 positive: width_budget_scoped_to_generator_payload; negative: node_structure_pins_still_pass.
- Risk: Keep the pinned strings "40" and "width budget" and add no docs/loom path; the clause mirrors template 12's own scoping sentence (agent-decided wording).

**W1-03 Deferral memory entry and index**  after: none  acceptance: 3
- Files: docs/loom/memory/boxed-style-choice-depends-on-drafter-chosen-box-width.md, docs/loom/memory/index.md
- Test: A3 positive: memory_store_validates_with_regenerated_index; boundary: entry_findable_outside_change_store.
- Risk: index.md is generated — run loom_memory.py regenerate-index from the repo root, never hand-edit; entry is an English gotcha with Why/How-to-apply; grep the store for contradictions first (agent-decided).

**W2-01 Release loom-workflow 5.31.1**  after: W1-01, W1-02, W1-03  acceptance: 4
- Files: loom-workflow/.claude-plugin/plugin.json, loom-workflow/CHANGELOG.md, loom-workflow/README.md, loom-workflow/README.ja.md, loom-workflow/README.zh-TW.md, README.md, loom-workflow/tests/scripts/test_release_metadata.py
- Test: A4 positive: release_metadata_synchronized; negative: package_suite_full_run.
- Risk: patch bump via the SSOT plus scripts/sync_codex_manifests.py --all; CHANGELOG section in the same commit; verify 5.31.1 still free on origin/main before finalize-review.

## Simplicity check
- none found

## Questions asked
① — what — 上面的問題、驗收範圍是不是你要的？
① — consequence — 回答「是」同時授權之後自動開 PR——closing-review 通過、PR-opening 檢查通過後，會執行非強迫 push 並建立／更新一個 Ready PR 等待合併；合併本身仍是分開的決定。你可以在 PR 開啟前明確收回這個授權。

## Risks
1. Memory entries and the skill reference are functional content: every durable record must be committed before finalize-review, or the attestation goes stale.
2. Run suites with `env -u FORCE_COLOR -u CLAUDE_CODE_SESSION_ID`; both leak into nested pytest on this host.
3. A green package suite does not cover CI's separate check steps; run every CI workflow check step locally before push.