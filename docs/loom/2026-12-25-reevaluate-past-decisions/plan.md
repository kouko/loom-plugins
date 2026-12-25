# Judge past decisions against current premises — plan
intent: 2026-12-25-reevaluate-past-decisions@ae253214e
charter: 1.1

## Current State Evidence
- Forward: `loom-workflow/skills/git-memory/protocols/recall.md` "A decision covers the question" says cite it, "don't re-derive it".
- Reverse: `loom-code/skills/write-plan/SKILL.md` "Check existing decisions" names no place to look; `references/one-way-door.md` "Check first" follows any existing user decision.
- Error: `loom-workflow/skills/git-memory/protocols/recall.md` "Nothing relevant" covers a missing record, not a record without reasons.
- Data: `git show 87437ffe` (#466) added the cite rule against silent reversals; `git show 5331bd4c` (#124) added the planning sentence against avoidable questions.
- Boundary: `loom-workflow/tests/scripts/test_git_memory_compaction.py` pins recall's commands; `loom-code/tests/test_one_way_door_question_rule.py` pins deciding with a reason and not re-asking a pinned choice.

## Task DAG

### Wave 1 — the rule

**W1-01 Judge a recalled decision by its premises**  acceptance: 1, 2, 3
- Files: loom-workflow/skills/git-memory/protocols/recall.md, README.md, loom-workflow/**/*.json, loom-workflow/README*.md, loom-workflow/CHANGELOG.md, loom-workflow/tests/scripts/test_release_metadata.py
- Test: A1 positive: premise_holds_kept; negative: premise_changed_copied. A2 positive: internal_change_told; negative: outcome_change_unasked. A3 positive: unknown_reason_stated; negative: preference_overturns.
- Risk: agent-decided — #466's premise, no silent reversal, still holds, so preference alone cannot reverse. Existing command pins stay unchanged. Minor version, because guidance changes.

### Wave 2 — planning uses it

**W2-01 Planning looks up decisions on what it changes**  after: W1-01  acceptance: 4, 5, 6
- Files: loom-code/skills/write-plan/SKILL.md, loom-code/skills/write-plan/references/*.md, loom-code/skills/closing-review/references/lenses.md, README.md, loom-code/**/*.json, loom-code/README*.md, loom-code/CHANGELOG.md, loom-code/tests/test_write_plan_station_text.py
- Test: A4 positive: lookup_recorded; negative: nothing_found_stated. A5 positive: twelve_of_twelve; negative: old_text_compared. A6 positive: complete_suite; negative: no_new_check_or_field.
- Risk: agent-decided — points to `loom-workflow:git-memory`; when absent, plain `git log` plus the premise test. The door's `Check first` keeps only user decisions whose premises hold. `test_one_way_door_question_rule.py` coverage is preserved.

## Simplicity check
- none found

## Questions asked
① — what — 這樣符合你的意思嗎？
① — what — 範圍沒問題的話，回「好」我就開始。

## Risks
1. user-decided — the user's own old decisions are judged the same way, because they also rest on old premises (2026-12-25).
2. user-decided — shorten both texts, and say that a met condition for reconsidering is not permission, after the second trial showed only a small gain (2026-12-25).
3. user-decided — `closing-review` also limits "not asked again" to choices whose premises still hold (2026-12-25).
4. agent-decided — reasons go on existing plan lines (evidence bullets, a task's Risk), so no field is added.
5. agent-decided — wording is checked by trials with fresh agents and by review; no test pins the sentences, which would only check phrasing.
6. The trial shows how the text is read in constructed cases, not how often real planning looks up a decision.
