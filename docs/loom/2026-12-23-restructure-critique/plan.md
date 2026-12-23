# Restructure the critique complexity check — plan
intent: 2026-12-23-restructure-critique@340def885
charter: 1.1

## Current State Evidence
- Forward: `loom-workflow/skills/critique/SKILL.md` selects a mode and routes to `references/proposal.md` or `references/complexity.md`.
- Reverse: `loom-design/skills/capture-intent/SKILL.md` Step 4 runs complexity mode and takes only the verdict and the smaller alternative.
- Error: `loom-workflow/skills/critique/references/complexity.md` "Required mindset" demands one full mindset file per run; 9 of 35 recorded sessions show no such read.
- Data: `loom-workflow/skills/critique/references/complexity.md` "Verdict" defines the four verdicts, which stay as they are.
- Boundary: `loom-workflow/tests/scripts/test_critique_compaction.py` compares both files word for word with a frozen baseline; `loom-workflow/tests/critique/test_mode_modules.py` pins the route and one selection sentence.

## Task DAG

### Wave 1 — restructure and release

**W1-01 Complexity procedure in judging order, mode selection settled**  after: none  acceptance: 1, 2, 3, 4, 5, 6, 7, 8
- Files: loom-workflow/skills/critique/SKILL.md, loom-workflow/skills/critique/references/complexity.md, critique READMEs, NOTICE and test-prompts.json, loom-workflow/tests/critique/test_mode_modules.py, loom-workflow/tests/scripts/test_critique_compaction.py, loom-workflow release files, derived manifests
- Test: A1 positive: half-the-words; boundary: one-full-principle-file. A2 positive: judging-order; negative: no-duplicate. A3 positive: guidance-units; negative: code-units-kept. A4 positive: short-principles; boundary: opens-full-file. A5 positive: same-verdicts; negative: old-rerun-difference. A6 positive: single-defaults-complexity; negative: named-mode-only. A7 positive: reasons-then-size; negative: unproven-rejects. A8 positive: mapped; negative: unmapped-listed.
- Risk: agent-decided: selection rule replaces the three-or-more passage; no new file. `test_critique_compaction.py` narrows from word-for-word to key rules, as the user decided; `test_mode_modules.py` preserves every case. Minor bump last.

## Simplicity check
- Keep only routing order, key rules and links in test_critique_compaction.py — taken
- Rewrite the selection passage once and delete its second statement — taken
- State each repeated idea once instead of rewriting everything — taken
- Replace the READMEs' question lists with one linking sentence — taken
- A permanent word-limit test — declined: a one-off measurement settles it and later edits would need test edits
- Run the new version once — declined: the user wants the effect confirmed, and two runs show whether it is stable

## Questions asked
① — what — 這樣對嗎？

## Risks
1. user-decided — dogfood both versions: uninvolved agents run ten cases twice on each version, unaware which one they have; verdicts, files read and order are compared.
2. user-decided — the word-for-word baseline comparison goes; the baseline file stays as history.
3. Moving the total after the deletions and the rationale check before the verdict changes behaviour on purpose; the user confirmed it.
4. Short principles can lose force compared with a full read; the old and new verdict comparison is the check, and the full files stay one link away.
5. A caller that names a mode, such as capture-intent, must keep getting only that mode.
6. A conclusion-only caller must still get a verdict word and a smaller alternative.
7. The four mindset files and `proposal.md` do not change; their canonical copies live in another plugin.
8. Guidance and tests together must shrink in lines.
9. Old version, measured before any edit: eight cases gave the same verdict twice; two differed (REJECT or DROP, REJECT or DEFER) because the mode was ambiguous.
10. A combined conclusion uses the four complexity verdicts, so callers see one vocabulary.
11. test_critique_compaction.py carries a concern line; editing it is the exception the user decided in the intent's Constraints.
12. Close-out: the confirmation message said 「對」 means merging once review and checks pass; the user answered 「對」. Ask again if a line fails or acceptance testing touches user data.
