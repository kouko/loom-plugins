# Judge past decisions against current premises — plan
intent: 2026-12-25-reevaluate-past-decisions@20364ff7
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
- Files: loom-workflow/skills/git-memory/protocols/recall.md, README.md, loom-workflow/**/*.json, loom-workflow/README*.md, loom-workflow/CHANGELOG.md, loom-workflow/tests/scripts/test_release_metadata.py, loom-workflow/tests/scripts/test_git_memory_compaction.py
- Test: A1 positive: premise_holds_kept; negative: premise_changed_copied. A2 positive: internal_change_told; negative: outcome_change_unasked. A3 positive: unknown_reason_stated; negative: preference_overturns.
- Risk: agent-decided — #466's premise, no silent reversal, still holds, so preference alone cannot reverse. Existing command pins stay unchanged. Minor version, because guidance changes.

### Wave 2 — planning uses it

**W2-01 Planning looks up decisions on what it changes**  after: W1-01  acceptance: 4, 5, 6
- Files: loom-code/skills/write-plan/SKILL.md, loom-code/skills/write-plan/references/*.md, loom-code/skills/closing-review/references/lenses.md, README.md, loom-code/**/*.json, loom-code/README*.md, loom-code/CHANGELOG.md, loom-code/tests/test_write_plan_station_text.py
- Test: A4 positive: lookup_recorded; negative: nothing_found_stated. A5 positive: twelve_of_twelve; negative: old_text_compared. A6 positive: complete_suite; negative: no_new_check_or_field.
- Risk: agent-decided — points to `loom-workflow:git-memory`; when absent, plain `git log` plus the premise test. The door's `Check first` keeps only user decisions whose premises hold. `test_one_way_door_question_rule.py` coverage is preserved.

### Wave 3 — let go when following it bends the design

**W3-01 Rewrite the recall rule around four points**  after: W2-01  acceptance: 7
- Files: loom-workflow/skills/git-memory/protocols/recall.md, loom-workflow/skills/git-memory/SKILL.md, loom-workflow/CHANGELOG.md
- Test: A7 positive: stale_decision_replaced_whole; negative: detour_kept_beside_it.
- Risk: agent-decided — order becomes when, judge, act, ask, because agents follow a stated precedence better than a request to report. Command pins in `test_git_memory_compaction.py` are preserved. About as long as the text it replaces, because the adversary's five fixes added words.

**W3-02 Apply it in planning and building**  after: W3-01  acceptance: 8
- Files: loom-code/skills/write-plan/SKILL.md, loom-code/skills/build/references/implementation.md, loom-code/agents/implementer.md, loom-code/CHANGELOG.md
- Test: A8 positive: stale_replaced_three_of_three; negative: valid_kept_three_of_three.
- Risk: agent-decided — the implementer reports the decision and the main agent judges it, since one task cannot see the whole change. The fallback without loom-workflow shrinks to one or two sentences. Existing station-text tests are preserved.

## Simplicity check
- none found

## Questions asked
① — what — 這樣符合你的意思嗎？
① — what — 範圍沒問題的話，回「好」我就開始。

① — what — 要我照這樣改 PR #275 嗎？
① — what — 要照這四點改 PR #275 嗎？

## Risks
1. user-decided — the user's own old decisions are judged the same way, because they also rest on old premises (2026-12-25).
2. user-decided — shorten both texts, and say that a met condition for reconsidering is not permission, after the second trial showed only a small gain (2026-12-25).
3. user-decided — `closing-review` also limits "not asked again" to choices whose premises still hold (2026-12-25).
4. agent-decided — reasons go on existing plan lines (evidence bullets, a task's Risk), so no field is added.
5. agent-decided — wording is checked by trials with fresh agents and by review; no test pins the sentences, which would only check phrasing.
6. The trial shows how the text is read in constructed cases, not how often real planning looks up a decision.
7. user-decided — the change continues after its first finished review: stop and re-evaluate when obeying an old decision needs a detour; use the four points from the research; restructure the text for agents (2026-12-25).
8. user-decided — ask before weakening a safeguard (2026-12-25).
9. Continuity: the renewed confirmation adds Acceptance 7 and 8, so review starts again on the whole branch. The complete suite, both reviews and the acceptance test at 2ea86101 cover the old text only; trials one to four stay as history.
