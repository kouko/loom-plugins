# Put late rules before the steps that need them — plan
intent: 2026-12-25-reorder-misplaced-rules@84e0ec64
charter: 1.1

## Current State Evidence
- Forward: `docs/loom/2026-12-25-reorder-misplaced-rules/evidence/move-map.md` lists, for each of the 19 files, the misplaced lines and the step that needs them.
- Reverse: each file is loaded by its own SKILL.md, a sibling reference, or an agent dispatch; the move map names step numbers that other files cite.
- Error: `loom-code/skills/write-plan/SKILL.md` sends `no` to step 5 while its intake check says every branch runs it.
- Data: compare words and rules against commit 40ebd9a0.
- Boundary: `loom-code/tests`, `loom-workflow/tests` and `loom-design/tests` pin sentences and some positions in these files.

## Task DAG

### Wave 1 — guidance

**W1-01 Reorder write-plan guidance**  after: none  acceptance: 1, 2, 3, 4, 5
- Files: loom-code/skills/write-plan/SKILL.md, loom-code/skills/write-plan/references/confirm-intent.md
- Test: A1 positive: rule-before-step; negative: rule-after-step. A2 positive: rule-kept; negative: rule-lost. A3 positive: words-not-higher; negative: rule-added. A4 positive: output-same; negative: format-changed. A5 positive: reference-valid; negative: stale-step.
- Risk: agent-decided: follow the move map, keep wording. `test_write_plan_station_text.py` coverage is preserved; change a position assertion only when it contradicts the new order. No new text pin.

**W1-02 Reorder build guidance**  after: none  acceptance: 1, 2, 3, 4, 5
- Files: loom-code/skills/build/references/implementation.md, loom-code/skills/build/references/adversarial.md, loom-code/agents/implementer.md
- Test: A1 positive: rule-before-step; negative: rule-after-step. A2 positive: rule-kept; negative: rule-lost. A3 positive: words-not-higher; negative: rule-added. A4 positive: output-same; negative: format-changed. A5 positive: reference-valid; negative: stale-step.
- Risk: agent-decided: keep "One task" as Role contract 1. `test_build_mechanical_checks.py` and the adversary tests keep their coverage.

**W1-03 Reorder closing-review guidance**  after: none  acceptance: 1, 2, 3, 4, 5
- Files: loom-code/skills/closing-review/SKILL.md, loom-code/skills/closing-review/references/reviewer-dispatch.md, loom-code/skills/closing-review/references/acceptance.md, loom-code/agents/acceptance-tester.md
- Test: A1 positive: rule-before-step; negative: rule-after-step. A2 positive: rule-kept; negative: rule-lost. A3 positive: words-not-higher; negative: rule-added. A4 positive: output-same; negative: format-changed. A5 positive: reference-valid; negative: stale-step.
- Risk: agent-decided: keep gate markers with their paragraphs; no commit may become possible while the suite runs. `test_review_convergence_contract.py` coverage is preserved.

**W1-04 Reorder ship and research guidance**  after: none  acceptance: 1, 2, 3, 4, 5
- Files: loom-code/skills/ship/SKILL.md, loom-code/skills/ship/references/close-out.md, loom-code/skills/engineering-research/SKILL.md
- Test: A1 positive: rule-before-step; negative: rule-after-step. A2 positive: rule-kept; negative: rule-lost. A3 positive: words-not-higher; negative: rule-added. A4 positive: output-same; negative: format-changed. A5 positive: reference-valid; negative: stale-step.
- Risk: agent-decided: keep close-out step numbers. `test_ship_close_out.py` and `test_ship_station_text.py` coverage is preserved.

**W1-05 Reorder loom-visualization guidance**  after: none  acceptance: 1, 2, 3, 4, 5
- Files: loom-workflow/skills/loom-visualization/references/fidelity-check.md, loom-workflow/skills/loom-visualization/references/page-mode.md, loom-workflow/skills/loom-visualization/references/ascii-execution.md
- Test: A1 positive: rule-before-step; negative: rule-after-step. A2 positive: rule-kept; negative: rule-lost. A3 positive: words-not-higher; negative: rule-added. A4 positive: output-same; negative: format-changed. A5 positive: reference-valid; negative: stale-step.
- Risk: agent-decided: move whole sections so nearby references still resolve. Existing visualization tests keep their coverage.

**W1-06 Reorder remaining skill guidance**  after: none  acceptance: 1, 2, 3, 4, 5
- Files: loom-workflow/skills/skill-on-demand/references/discovery.md, loom-workflow/skills/second-opinion/references/explore.md, loom-workflow/skills/skill-retro/SKILL.md, loom-design/skills/prototype/references/concept.md
- Test: A1 positive: rule-before-step; negative: rule-after-step. A2 positive: rule-kept; negative: rule-lost. A3 positive: words-not-higher; negative: rule-added. A4 positive: output-same; negative: format-changed. A5 positive: reference-valid; negative: stale-step.
- Risk: agent-decided: four small independent moves share one task. Existing tests of each skill keep their coverage.

### Wave 2 — release

**W2-01 Release the three plugins**  after: W1-01, W1-02, W1-03, W1-04, W1-05, W1-06  acceptance: 6
- Files: three .claude-plugin/plugin.json, three CHANGELOG.md, plugin README*.md, README.md, version pin tests, derived manifests, scripts/controlled_role_dogfood.py
- Test: A6 positive: package-suite-passes; negative: stale-version-rejected.
- Risk: agent-decided: minor bump each because station guidance changes; derived manifests come from the sync script. The dogfood excerpt anchor follows the moved implementer-dispatch paragraph, or the excerpt silently loses it.

## Simplicity check
- Leave the intake check in place and only repoint `no` — taken
- Move only the width rules, "What gates" and the source-note section in loom-visualization — taken
- Move only the input contract and prose sweep in `implementer.md`, and only the two lists in `confirm-intent.md` — taken
- Three guidance tasks instead of six — declined: the user asked to split work across more subagents for speed

## Questions asked
① — what — 這是你要的嗎？如果那約 37 份也要一起改，請直接告訴我，我會先核對再加進範圍。

## Risks
1. A rule can be lost or change meaning in a move. Reviewers and acceptance testing compare each file against 40ebd9a0, sentence by sentence.
2. user-decided — order only; the sole wording exception is write-plan's `no` branch, which now runs the intake check.
3. Prose order is checked by review and acceptance testing, not by new literal-sentence tests.
4. The combined word count of the 19 files must not exceed the count at 7c0dd20d, the trunk merged in; #276 (5726230c) and #275 (7c0dd20d) added words there. Line numbers in the move map stay those of 40ebd9a0.
- user-decided — second-vendor selection-confirmed: codex
