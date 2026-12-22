# Trim three everyday loom-workflow skills — plan
intent: 2026-12-22-trim-everyday-loom-workflow-skills@bde2d9c4f
charter: 1.1

## Current State Evidence
- Forward: `loom-workflow/skills/git-memory/SKILL.md` "Compose at each git boundary" requires the conventions and the full procedure before drafting anything.
- Reverse: `loom-workflow/skills/loom-visualization/SKILL.md` sends prose replies to `references/plain-language.md`; three `tables-*.md` files point into its situation tables.
- Error: `loom-workflow/skills/loom-visualization/scripts/detect_client.py` always returns `mermaid: false`; Step 3 runs it although "the client never decides between the two".
- Data: words at 100217459: `loom-workflow/skills/loom-visualization/references/plain-language.md` 3679, tables about 1770; `loom-workflow/skills/handoff/references/handoff-schema.md` 4105, repeats about 1300.
- Boundary: `loom-workflow/tests/loom-visualization/test_adversarial_probes.py` freezes the detector's five output keys and client names; adversarial programs may not be edited.

## Task DAG

### Wave 1 — one skill per task

**W1-01 Routine commits skip the authoring text**  after: none  acceptance: 1, 2, 6
- Files: loom-workflow/skills/git-memory/SKILL.md, loom-workflow/skills/git-memory/protocols/compose-commit.md, loom-workflow/tests/git-memory/test_compose_commit.py, loom-workflow/tests/git-memory/test_loom_delegation.py
- Test: A1 positive: entry-carries-routine-commit-limits; negative: privacy-gate-still-applies-to-routine. A2 positive: earned-memory-reads-procedure; boundary: pr-route-unchanged. A6 positive: skill-words-fewer; negative: no-added-step.
- Risk: agent-decided: move the why-not-what body rule, 72-character limits and diagram rule into the entry; delete the procedure's copies and duplicate filters. Step 5 confirms added memory only, so it stays. `test_compose_commit.py` coverage preserved.

**W1-02 Prose replies skip the table rules**  after: none  acceptance: 3, 4, 6
- Files: loom-workflow/skills/loom-visualization/SKILL.md, loom-workflow/skills/loom-visualization/references/, loom-workflow/tests/loom-visualization/test_references.py, loom-workflow/tests/loom-visualization/test_templates.py, loom-workflow/tests/scripts/test_loom_visualization_compaction.py
- Test: A3 positive: table-need-routes-to-table-file; negative: prose-route-omits-table-rules. A4 positive: vault-target-check-unchanged; negative: no-client-probe-before-drawing. A6 positive: skill-words-fewer; boundary: every-table-rule-kept-once.
- Risk: agent-decided: tables move to one new reference; repeated text goes. Repoint rule 5 and leftover client-check mentions, Mermaid condition unchanged. Keep `detect_client.py` (frozen probes). `test_references.py` coverage preserved.

**W1-03 Handoff tells each rule once**  after: none  acceptance: 5, 6
- Files: loom-workflow/skills/handoff/references/handoff-schema.md, loom-workflow/skills/handoff/references/prepare.md, loom-workflow/tests/handoff/test_handoff_schema.py, loom-workflow/tests/handoff/test_handoff_prepare.py
- Test: A5 positive: ten-blocks-and-principles-present; negative: confirmation-pause-not-dropped. A6 positive: skill-words-fewer; negative: no-added-rule.
- Risk: agent-decided: delete both bad examples and principle rationales; keep every rule and the good examples. `test_handoff_schema.py` and `test_handoff_prepare.py` lose only their bad-example heading checks.

### Wave 2 — release

**W2-01 Release loom-workflow 5.40.0**  after: W1-01, W1-02, W1-03  acceptance: 6
- Files: loom-workflow/.claude-plugin/plugin.json, loom-workflow/CHANGELOG.md, loom-workflow/README.md, loom-workflow/README.ja.md, loom-workflow/README.zh-TW.md, README.md, loom-workflow/tests/scripts/test_release_metadata.py, derived manifests
- Test: A6 positive: release-metadata-synchronized; negative: stale-version-rejected.
- Risk: agent-decided: minor bump because station guidance changes; derived manifests come from `scripts/sync_codex_manifests.py --all`.

## Simplicity check
- Drop only the detection step instead of rewriting the detector and its tests — taken
- Leave the table rules in place and tell agents to stop reading early — declined: reading the file loads them anyway
- Delete the duplicated commit filters instead of keeping them in both files — taken

## Questions asked
① — what — 這是你要的嗎？

## Risks
1. An agent may skip the second read and write a table or a memory trailer without its rules; acceptance testing covers both routes with fresh agents.
2. Close-out: after confirming at ①, the user wrote 「是說沒問題就直接合併吧 不用問了」, a request to carry this change through its merge.
