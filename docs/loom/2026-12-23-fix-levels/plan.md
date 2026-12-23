# Choose the level of a repeated fix by its cause — plan
intent: 2026-12-23-fix-levels@043a334e6
charter: 1.1

## Current State Evidence
- Forward: `loom-code/skills/engineering-quality/references/fixing-standard.md` "This project's rules" says a second fix must "change the design or remove the feature", without saying what design covers.
- Reverse: `loom-code/skills/build/references/fix.md` and `loom-code/agents/implementer.md` require the `fixing` standard before any fix; `convergence.md` cites it for when to ask the user.
- Error: `convergence.md` "Treat the episode as stuck" orders a "technical design re-look" and does not define it either.
- Data: commits d46509694 and 66d930063 of pull request 250 fixed the same case-placement decision twice; only the second moved it to the checker.
- Boundary: `loom-code/tests/test_review_convergence_contract.py` ties no re-look to Round 3; `test_engineering_quality_contract.py` keeps the standard at one path.

## Task DAG

### Wave 1 — guidance

**W1-01 Define the levels and let the cause pick one**  acceptance: 1, 2, 3, 5
- Files: loom-code/skills/engineering-quality/references/fixing-standard.md, loom-code/skills/closing-review/references/convergence.md
- Test: A1 positive: levels_before_rules; negative: undefined_level. A2 positive: second_and_third_fix; boundary: requirements_asks_user. A3 positive: stuck_uses_levels; negative: old_sentence. A5 positive: lines_not_up; boundary: words_not_up.
- Risk: agent-decided — add no wording test; the trial checks behaviour. Offset new words by cutting restated sentences in these two files, every rule kept. `test_review_convergence_contract.py` coverage is preserved.

### Wave 2 — trial and release

**W2-01 Try the new text on fresh agents**  after: W1-01  acceptance: 4
- Files: docs/loom/2026-12-23-fix-levels/evidence/trial-record.md
- Test: A4 positive: cause_above; negative: cause_at_same_level.
- Risk: agent-decided — cases and expected levels are fixed in the record before any run. Fresh agents see no plan, intent or expected answer. Every run is recorded; under 8 of 9 in the second trial stops the change.

**W2-02 Release 3.117.0**  after: W1-01, W2-01  acceptance: 5, 6
- Files: loom-code/**/plugin.json, loom-code/package.json, loom-code/README*.md, loom-code/CHANGELOG.md, README.md, loom-code/tests/test_write_plan_station_text.py
- Test: A5 positive: totals_not_up; boundary: words_not_up. A6 positive: complete_suite; boundary: live_agy.
- Risk: agent-decided — minor version, because agents choose repeated fixes differently. Pull request 251 took 3.115.0.

## Simplicity check
- none found

## Questions asked
① — what — 這是你要的嗎？
① — what — 這個版本可以嗎？

## Risks
1. user-decided — merge without asking again when acceptance, reviews and CI all pass; stop and report when any Acceptance line fails; no outside review (2026-12-23).
2. user-decided — the second fix follows the cause and only the third must go up a level, so that work does not jump levels too fast (2026-12-23).
3. user-decided — do not record a level on every fix (2026-12-23).
4. No source read requires going up a level when a fix recurs; the standard marks that rule as this project's own.
5. SWEBOK describes software, and says stages have no strict boundaries; treating a guidance file as a component is this project's extension.
6. A few runs on three cases can show a clear failure of the wording, not a small one; the third-fix rule is not tried.
7. user-decided — after the first trial (4 of 6, bar 5), define the boundary of the two design levels, add an unseen same-level case, and require 8 of 9; Acceptance 4 is reconfirmed (2026-12-23).
8. agent-decided — main released 3.116.0 with #253 while this change waited for CI, so it is released as 3.117.0.
