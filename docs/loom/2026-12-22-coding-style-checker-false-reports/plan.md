# coding-style checker false reports — plan
intent: 2026-12-22-coding-style-checker-false-reports@ac8941261
charter: 1.1

## Current State Evidence
- Forward: `loom-code/skills/coding-style/scripts/checker_minimal.py` `main` calls `check_file`, which joins `_has_opening` and `check_text`; `check_text` judges every `#` or `//` line alone.
- Reverse: `loom-code/skills/coding-style/SKILL.md` Self-check step 2 runs the script and says "Fix every finding it reports"; coding-style tests call its CLI and `check_file`.
- Error: `_python_has_docstring` already falls back to text scanning when Python does not parse; comment scanning must also finish on such files.
- Data: main at `b130ed93d`, 746 files: 90 missing openings and 27 comment findings, of which 11 sit inside Python strings and 5 on wrapped comment lines.
- Boundary: stale "SQL rules await dbt integration" rows are `README.md:135`, `loom-code/README.md:89`, `loom-code/README.ja.md:89`, `loom-code/README.zh-TW.md:78`.

## Task DAG

### Wave 0

**W0-01 Judge real comments, a wrapped comment as one**  after: none  acceptance: 1, 2, 3, 5
- Files: `loom-code/skills/coding-style/scripts/checker_minimal.py` (entry: `check_file`), `loom-code/tests/test_coding_style_comment_blocks.py`
- Test: A1 positive: python-string-lines-silent; negative: real-comment-reported. A2 positive: wrapped-line-silent; negative: first-line-narration-reported. A3 positive: measured-true-kept; negative: measured-false-gone. A5 positive: openings-unchanged; boundary: untokenizable-python-completes.
- Risk: Preserves existing checker tests and one-argument `check_text`. agent-decided: standard-library tokenizer for Python, every-line scan when it fails; both split lines on newline only, because form feeds shift `splitlines` numbering.

**W0-02 Confirm findings first; correct README rows; release**  after: none  acceptance: 4, 6
- Files: `loom-code/skills/coding-style/SKILL.md`, `README.md`, `loom-code/README*.md`, `loom-code/CHANGELOG.md`, `loom-code/.claude-plugin/plugin.json` and derived manifests, `loom-code/tests/test_coding_style_contract.py`, `loom-code/tests/test_write_plan_station_text.py`
- Test: A4 positive: self-check-confirms-each-finding; negative: fix-every-finding-absent. A6 positive: readme-rows-name-dbt-and-plain-sql; negative: await-dbt-absent.
- Risk: Widens the contract tests; existing cases stay. agent-decided: patch bump to 3.113.1, because no station, field or rule id changes; manifests derive from `scripts/sync_codex_manifests.py --all`.

### Wave 1

**W1-01 Fix adversary findings; carry their programs into the suite**  after: W0-01, W0-02  acceptance: 2, 5
- Files: `loom-code/skills/coding-style/scripts/checker_minimal.py`, `loom-code/tests/test_adversarial_wrapped_trailing_comment.py`, `loom-code/tests/test_adversarial_nul_after_indented_block.py`, `loom-code/tests/test_coding_style_comment_blocks.py`, `loom-code/CHANGELOG.md`
- Test: A2 positive: wrapped-trailing-comment-silent; negative: unaligned-comment-below-reported. A5 positive: nul-after-indented-block-completes; boundary: openings-unchanged.
- Risk: agent-decided: a line continues the comment above only in the same column, trailing comments included; this one rule also restores comments at another indentation. Existing cases stay.

## Simplicity check
- Skip continuation lines instead of comparing markers and indentation, still joining the wrapped text for the restatement check — declined: adopted in W0-01, then replaced in W1-01 by a same-column rule, because it missed comments that begin after code
- Fold the release task into W0-02 — taken

## Questions asked
- none

## Risks
1. A violation written in the middle of a comment block is no longer found by the script; the intent restatement disclosed this and the reading pass still covers it.
2. Five word-only or marker false reports stay (the sixth, `test_adversary_routing.py:1079`, was a wrapped line); step 2 of Self-check tells the agent to judge them.
3. Findings that must stay: `test_propose.py:712` and `:719`, `classify-test-files.py:1146`, `refs.unit.ts:224`, `test_references.py:659`.
