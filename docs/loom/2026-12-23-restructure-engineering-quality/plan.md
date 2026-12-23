# Restructure the engineering quality standards — plan
intent: 2026-12-23-restructure-engineering-quality@ecbeb6f80
charter: 1.1

## Current State Evidence
- Forward: `loom-code/skills/engineering-quality/SKILL.md` "Existing-code assessment" is 308 of 607 words, read on every standards consultation.
- Reverse: `loom-code/skills/closing-review/references/lenses.md` cites standards by section number; `loom-code/agents/implementer.md` asks for `baseline` "including all its dependencies".
- Error: `loom-code/skills/engineering-quality/SKILL.md` "Standards consultation" stops an incomplete consultation; the assessment section repeats that for its own standards.
- Data: a `baseline` consultation reads 3,130 words: entry 607, baseline 929, tests 595, code-design 528, docs 471.
- Boundary: `loom-code/tests/test_adversarial_backfill_pin_a1.py` and `_a2.py` rewrite the backfill text, line breaks included, through `BASELINE_MD` of `test_prose_pin_rule_text.py`.

## Task DAG

### Wave 1 — restructure and release

**W1-01 Standards read by need, baseline in work order**  after: none  acceptance: 1, 2, 3, 4, 5, 6, 7, 8
- Files: loom-code/skills/engineering-quality/, loom-code/agents/implementer.md, loom-code/tests/, docs/loom/2026-12-23-restructure-engineering-quality/evidence/rule-map.md, loom-code/.claude-plugin/plugin.json, loom-code/CHANGELOG.md, README files, derived manifests
- Test: A1 positive: code-only-under-2348; negative: tests-design-still-read. A2 positive: topics-15-less; negative: mixed-reads-docs. A3 positive: docs-before-prose; negative: backfill-trigger-kept. A4 positive: assessment-routed; negative: read-only. A5 positive: missing-stops; negative: no-false-complete. A6 positive: mapped; negative: unmapped-listed. A7 positive: total-fewer; boundary: lines-shrink. A8 positive: work-order; negative: no-duplicate-rule.
- Risk: agent-decided: word counts, order and mapping use one-off evidence. `test_{tests,code_design,docs}_standard_text.py`, `test_prose_pin_rule_text.py`, `test_engineering_quality_contract.py` keep every rule pinned, following rewritten sentences. Minor bump last.

## Simplicity check
- Move assessment and backfill out, make docs conditional, reorder the baseline, trim intros; in the topic standards split only overloaded sentences in tests §4 and code-design §4 — taken
- Keep the docs rules verbatim, so their rule pins need no edits — taken
- Map verbatim blocks by location; compare clause by clause only rewritten, merged or removed sentences — taken
- Keep a baseline trigger named "Code-first backfill", so `build/references/implementation.md` stays unedited — taken

## Questions asked
① — what — 這是你要的嗎？
① — what — 這樣對嗎？

## Risks
1. Rewriting a rule can loosen or tighten it; `evidence/rule-map.md` compares every rewritten clause and locates verbatim blocks, and the adversary checks polarity, conditions and exceptions against the base.
2. agent-decided: section numbers of the tests, code-design and docs standards stay, because the review lenses and agent contracts cite them.
3. agent-decided: `baseline` pulls in `docs` only when the work writes docs or skill text, which is what its own pointer already says.
4. agent-decided: legacy and code-first backfill move together, line breaks unchanged, so the frozen adversarial programs keep testing them through the repointed path constant.
5. `refactor/2026-12-23-fix-levels` edits `fixing-standard.md`; this change leaves that file alone and syncs main if that branch merges first.
6. Close-out: the confirmation message said 「對」 means merging once review and checks pass; the user answered 「對」. Ask again if a line fails or acceptance testing touches user data.
7. Guidance, scripts and tests together must shrink in lines; added tests need at least as many lines removed.
