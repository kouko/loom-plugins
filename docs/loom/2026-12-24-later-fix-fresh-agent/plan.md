# A fresh agent finds the cause of every later fix — plan
intent: 2026-12-24-later-fix-fresh-agent@449f81764
charter: 1.1

## Current State Evidence
- Forward: `loom-code/skills/engineering-quality/references/fixing-standard.md` "Second fix of the same decision" asks for an agent without part in an earlier fix; "Third or later fix" names nobody.
- Reverse: `loom-code/skills/build/SKILL.md` "Fixing standard, search and rerun" sends every fix to that standard; no other file repeats the rule.
- Error: a reader may let the author of two failed fixes diagnose the third.
- Data: `docs/loom/2026-12-23-fix-levels/evidence/trial-record.md` holds the cases and method of the last trial.
- Boundary: the level rule for a third fix stays as it is.

## Task DAG

### Wave 1 — wording and release

**W1-01 Extend the fresh-agent rule and release**  acceptance: 1, 2, 3, 4, 5
- Files: loom-code/skills/engineering-quality/references/fixing-standard.md, README.md, loom-code/**/plugin.json, loom-code/package.json, loom-code/README*.md, loom-code/CHANGELOG.md, loom-code/tests/test_write_plan_station_text.py
- Test: A1 positive: later_fix_fresh_agent; negative: earlier_author_excluded. A2 positive: cause_decides_second; boundary: third_goes_up_one. A3 positive: six_of_six; negative: failures_kept. A4 positive: words_within_ten; negative: no_new_test. A5 positive: complete_suite; boundary: live_agy.
- Risk: agent-decided — the sentence is split, because "second or later" alone would contradict the level rule for a third fix. No test pins the wording; the trial by fresh agents checks it. Minor version, because the rule changes.

## Simplicity check
- Name the previous level in the second-fix rule instead of "the same one" — taken
- Say "any earlier fix", so one author is not enough to exclude — taken
- One "second or later" rule without a split — declined: it would contradict the level rule for a third fix

## Questions asked
① — what — 第三次修正，也要由沒參與的 agent 找原因嗎？

## Risks
1. user-decided — every later fix is diagnosed by an agent without part in earlier fixes; the cost is one more agent per later fix (2026-12-24).
2. user-decided — merge without asking again when acceptance, reviews and CI all pass; stop and report when any Acceptance line fails; no outside review (2026-12-24).
3. Six trial answers show that the text is understood, not that it improves fixes.
