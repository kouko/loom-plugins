# coding-style file-opening follow-ups — plan
intent: 2026-12-17-coding-style-file-opening-followups@203b9e868
charter: 1.1

## Current State Evidence
- Forward: loom-code/skills/coding-style/SKILL.md:48-54 requires a "native doc comment" whose first line states the purpose, with no line-length or no-wrap wording; references/swift.md:5 lacks a shebang clause.
- Reverse: SKILL.md:125 Self-check step 2 says the checker "reports a Python, TypeScript, Shell or Swift file with no file opening"; loom-code/tests/test_coding_style_contract.py:150-175 pins the rule with prose_pin.affirms.
- Error: loom-code/skills/coding-style/scripts/checker_minimal.py:171 catches only SyntaxError; ast.parse raises ValueError on a NUL byte before Python 3.12, so the CLI crashes with a traceback.
- Data: checker_minimal.py:178 parse-failure fallback matches only triple-quoted openings; :202 strips the BOM via an invisible literal character.
- Boundary: checker_minimal.py:207 `_has_opening` returns True when the file has no non-blank line, so an empty file is never reported.

## Task DAG
Wave 1 — rule text and checker edge fixes touch disjoint files and share no symbol.

**W1-01 Opening rule states first line, line length, comment kind and non-empty scope**  after: none  acceptance: 1, 2, 3
- Files: loom-code/skills/coding-style/SKILL.md, loom-code/skills/coding-style/references/swift.md, loom-code/tests/test_coding_style_contract.py
- Test: A1 positive: rule_states_first_line_one_sentence_no_wrap; negative: line_length_pin_rejects_negation. A2 positive: rule_states_first_line_one_sentence_no_wrap; boundary: line_length_pin_rejects_negation. A3 positive: swift_reference_keeps_shebang_first; boundary: empty_file_not_reported.
- Risk: agent-decided — rule says "native leading comment (a module docstring in Python)" and "non-empty file", matching checker behaviour; preserves existing contract.py pins, widens wording only.

**W1-02 Checker survives NUL bytes and accepts single-quoted docstrings on parse failure**  after: none  acceptance: 4, 5
- Files: loom-code/skills/coding-style/scripts/checker_minimal.py, loom-code/tests/test_coding_style_file_opening_edges.py
- Test: A4 positive: nul_byte_python_file_does_not_crash; negative: unparseable_single_quoted_docstring_not_reported. A5 positive: existing contract.py checker cases; boundary: existing edges.py BOM and extensionless cases.
- Risk: agent-decided — catch ValueError beside SyntaxError; NUL RED forced by patching ast.parse to raise ValueError because CI Python 3.11 already raises SyntaxError; BOM literal becomes "\ufeff"; preserves edges.py cases.

**W1-03 Parse-failure fallback accepts only a real docstring; graduate probe**  after: W1-02, W1-01  acceptance: 3, 4, 5
- Files: loom-code/skills/coding-style/scripts/checker_minimal.py, loom-code/skills/coding-style/SKILL.md, loom-code/tests/test_coding_style_file_opening_edges.py, docs/loom/2026-12-17-coding-style-file-opening-followups/evidence/probes/test_unparseable_string_opening.py
- Test: A5 positive: unparseable_empty_or_expression_string_reported; negative: unparseable_single_quoted_docstring_not_reported. A4 positive: deep_expression_does_not_crash; boundary: nul_byte_python_file_does_not_crash. A3 positive: rule_names_blank_and_shebang_only_files; boundary: empty_file_not_reported.
- Risk: agent-decided — adversary probe caught the fallback accepting '' and "".join(); accept only a closed non-empty string literal ending the statement; also catch RecursionError; probe graduates into edges.py.

**W1-04 Parse-failure fallback reads an unclosed or long docstring in linear time**  after: W1-03  acceptance: 4, 5
- Files: loom-code/skills/coding-style/scripts/checker_minimal.py, loom-code/tests/test_coding_style_file_opening_edges.py
- Test: A5 positive: unclosed_triple_quoted_opening_not_reported; negative: unparseable_empty_or_expression_string_reported. A4 positive: unparseable_single_quoted_docstring_not_reported; boundary: nul_byte_python_file_does_not_crash.
- Risk: agent-decided — W1-03's loop newly reports unclosed triple-quoted openings, quadratically; guessing their end failed acceptance (16 of 699). Accept every triple-quoted opening as trunk does; strict checks cover only newly accepted single-quoted forms.

**W1-05 Swift opening keeps the tools-version line first; review nits**  after: W1-04  acceptance: 3
- Files: loom-code/skills/coding-style/references/swift.md, loom-code/skills/coding-style/references/typescript.md, loom-code/skills/coding-style/references/shell.md, loom-code/tests/test_coding_style_contract.py, loom-code/tests/test_coding_style_file_opening_edges.py, loom-code/CHANGELOG.md
- Test: A3 positive: swift_reference_keeps_shebang_first; negative: file_opening_pins_reject_negated_sentences.
- Risk: agent-decided — closing review reproduced a Package.swift broken by an opening above its tools-version line; the same bullet gains that exception.

## Simplicity check
- Release metadata as a Build fix-round step instead of a planned task — taken
- No line-length check in the checker; intent Constraints exclude it — taken
- Keep empty files unreported and change the rule wording instead of the checker — taken

## Questions asked
① — what — 對於一行的長度定義是？（user question）
① — consequence — 「第一行一句話」要用 A（第一行就是完整一句，不折行）還是 B（第一句可折行）？第一行的規則要照「不超過專案行長，無設定時以 72 字元為參考，寫不下就改短」這樣寫嗎？ → OK
① — done — 確認這份目標說明？ → 是

## Risks
1. A2 is behavioural; tests pin the rule text, acceptance testing proves a fresh agent keeps the first line unwrapped.
2. user-decided — first line is one complete sentence, no wrap; length follows the project setting, else PEP 8's 72 characters as reference; the checker does not measure it (kouko, 2026-12-17).
3. agent-decided — release loom-code 3.107.1, above trunk 3.107.0 (patch: rule clarification and checker bug fixes) at Build's last fix round, before finalize-review.
