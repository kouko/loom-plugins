# Fix what contradicts confirmed requirements without asking — plan
intent: 2026-12-24-fix-without-asking@238ed05f0
charter: 1.1

## Current State Evidence
- Forward: `loom-code/skills/engineering-quality/references/fixing-standard.md` "Ask the user before changing Requirements or behaviour they see" covers every visible bug.
- Reverse: `loom-code/skills/closing-review/references/convergence.md` "would change requirements, visible behavior, or guarantees" repeats the limit for a stuck review.
- Error: `loom-code/skills/ship/references/ci.md` "requirements, visible behaviour, or guarantees" makes a visible fix a blocker after a failed check.
- Data: `docs/loom/2026-12-24-later-fix-fresh-agent/evidence/trial-record.md` shows the trial method and that no old-text comparison was made.
- Boundary: no other guidance, program or test states the limit.

## Task DAG

### Wave 1 — wording and release

**W1-01 Exempt restoring confirmed results and release**  acceptance: 1, 2, 3, 4, 5, 6
- Files: loom-code/skills/engineering-quality/references/fixing-standard.md, loom-code/skills/closing-review/references/convergence.md, loom-code/skills/ship/references/ci.md, README.md, loom-code/**/*.json, loom-code/README*.md, loom-code/CHANGELOG.md, loom-code/tests/test_write_plan_station_text.py
- Test: A1 positive: contradiction_fixed; negative: user_told. A2 positive: open_result_asked; negative: correct_behaviour_asked. A3 positive: stuck_review_agrees; negative: failed_ci_agrees. A4 positive: twelve_of_twelve; negative: old_text_compared. A5 positive: words_within_fifteen; negative: no_new_test. A6 positive: complete_suite; boundary: live_agy.
- Risk: agent-decided — the two other files point to the `fixing` standard, not repeat its limit. No test pins the wording; the trial checks it. Minor version, because the rule changes.

## Simplicity check
- Point to the `fixing` standard in both other files instead of repeating the limit — taken
- Say that such a fix needs no question, not that every such defect must be fixed — taken

## Questions asked
① — what — 修一般的 bug，也要先問你嗎？

## Risks
1. user-decided — results that contradict confirmed requirements are fixed without asking; a misread requirement then shows only in the acceptance test report (2026-12-24).
2. user-decided — merge without asking again when acceptance, reviews and CI all pass; stop and report when any Acceptance line fails; no outside review (2026-12-24).
3. agent-decided — adding "confirmed" to the repeated limits would have let open or unconfirmed results change without a question, so the copies go. Both files keep "guarantees", which the standard does not name.
4. The trial shows how the text is read, not how often real fixes were delayed by a question.
