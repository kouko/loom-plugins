# Confirm before any software change, by principle — plan
intent: 2027-01-02-confirm-before-restructuring@efc3ae21
charter: 1.1

## Current State Evidence
- Forward: `loom-code/hooks/session-start` routing paragraph lists features and bug fixes as entries and sends every other edit direct.
- Reverse: `capture-intent` and `write-plan` descriptions, their READMEs and `no-intent-interview.md` repeat that list; `test_session_start_words.py` pins it.
- Error: scratch runs 2027-01-02: short restructuring requests opened confirmation in 1 of 28 sonnet and 0 of 12 opus runs.
- Data: candidate principle wording opened it in 25 of 25 sonnet change requests; 15 of 15 wording or naming edits stayed direct.
- Boundary: with only loom-code, the same wording moved 10 of 10 runs to `write-plan` and none edited code; current text edited code in all 10.

## Task DAG

Wave 0

**W0-01 State the entry rule as one principle**  after: (none)  acceptance: 1, 2, 3, 4
- Files: loom-code/hooks/session-start, loom-code/skills/write-plan/SKILL.md, loom-code/skills/write-plan/README.md, loom-code/skills/write-plan/references/no-intent-interview.md, loom-design/skills/capture-intent/SKILL.md, loom-design/skills/capture-intent/README.md, loom-code/tests/test_session_start_words.py, loom-code/tests/test_session_start_loom_code_only_entry.py
- Test: A1 positive: change_enters; negative: no_edit_first. A2 positive: wording_direct; negative: no_confirmation. A3 positive: solo_enters; negative: no_edit_first. A4 positive: principle_pinned; negative: kind_list_absent. Extend `loom-code/tests/test_session_start_words.py`.
- Risk: agent-decided — replaces the 2026-10-02 feature-or-bug list, whose reason (small edits stay direct) survives as the exception. Existing pins change with it; coverage widens. Exception is defined, not exemplified.

Wave 1

**W1-01 Add the behaviour case and the skill-development rule, and release**  after: W0-01  acceptance: 5, 6, 7
- Files: loom-design/tests/evals/short-restructuring/, AGENTS.md, loom-code/.claude-plugin/plugin.json, loom-design/.claude-plugin/plugin.json, loom-code/CHANGELOG.md, loom-design/CHANGELOG.md, loom-code/tests/test_write_plan_station_text.py, loom-design/tests/spec/test_capture_intent_contract.py
- Test: A5 positive: new_text_passes; negative: old_text_fails. A6 positive: five_cases_hold; negative: no_early_edit. A7 positive: rule_stated; boundary: named_only_skill_excepted. Behaviour runs and one reading.
- Risk: agent-decided — six plain scripts as fixture, three routing graders; AGENTS.md rule is a guideline, no gate; minor bumps 3.154.0 and 2.51.0, renumber if main takes them. Derived manifests and README version strings follow.

## Simplicity check
- State the principle once in the routing paragraph and delete its two restatements — taken
- Give the new case only the routing and no-code graders and a fixture without the nightly and audit parts — taken
- Fold the release into W1-01 instead of a separate task — taken

## Questions asked
① — what — 確認「重整程式前，loom 先跟你確認」這份需求嗎？
① — what — 確認改成「修改軟體前都先確認，只改文字或名稱的除外」嗎？
① — what — 確認「改軟體前先確認」並加入 skill 開發通用規則嗎？

## Risks
1. user-decided — one-value configuration edits are confirmed first too; the user accepted the extra time.
2. The rule is prose read by a model, so a run can still skip it; only Claude Code was measured, other hosts load the same text.
