# coding-style file-opening description rule — plan
intent: 2026-12-14-coding-style-file-opening-description@6b777d8d5
charter: 1.1

## Current State Evidence
- Forward: loom-code/skills/coding-style/SKILL.md:42 "MUST — every public interface item carries a doc comment" names modules but sets no file-opening rule; only references/python.md:5 requires a module docstring.
- Reverse: SKILL.md:116 Self-check step 2 runs `checker_minimal.py <file>` and says "It reads only `#` and `//` line comments"; loom-code/tests/test_coding_style_contract.py:126-160 and test_coding_style_self_check_cwd.py drive the checker CLI on tmp files.
- Error: loom-code/skills/coding-style/scripts/checker_minimal.py:147 main() exits 2 on usage or missing file, 1 on findings, 0 when clean.
- Data: checker_minimal.py:143 check_file(path) returns check_text(text) findings, each Finding(line_number, reason); check_text has no file-type awareness.
- Boundary: tests/test_skill_capability_boundaries.py:95 _check_absent rejects the same rule paragraph in two routed references, so shared rule text belongs in SKILL.md and each reference states only its own placement.

## Task DAG
Wave 1 — one task: the checker finding and the rule text that names it change together.

**W1-01 File-opening rule and checker finding in coding-style**  after: none  acceptance: 1, 2, 3, 4
- Files: loom-code/skills/coding-style/scripts/checker_minimal.py, loom-code/skills/coding-style/SKILL.md, loom-code/skills/coding-style/references/{python,typescript,shell,swift}.md, loom-code/tests/test_coding_style_contract.py
- Test: A1 positive: skill_states_file_opening_rule; negative: rule_excludes_author_date_changelog. A2 positive: skill_states_file_opening_rule; boundary: rule_excludes_author_date_changelog. A3 positive: missing_opening_reported_per_language; negative: opening_present_not_reported_including_shebang. A4 positive: existing narration and restatement checker tests; boundary: existing clean-comment checker test.
- Risk: agent-decided — opening check inside check_file, check_text untouched; preserves contract.py checker cases, clean fixture gains a docstring; Self-check step 2 wording updated.

**W1-02 Opening check handles a byte-order mark and extensionless scripts; graduate probes**  after: W1-01  acceptance: 3
- Files: loom-code/skills/coding-style/scripts/checker_minimal.py, loom-code/tests/test_coding_style_file_opening_edges.py, docs/loom/2026-12-14-coding-style-file-opening-description/evidence/probes/test_checker_bom_opening_not_reported.py, docs/loom/2026-12-14-coding-style-file-opening-description/evidence/probes/test_checker_extensionless_script_missing_opening_reported.py
- Test: A3 positive: extensionless_script_missing_opening_reported; negative: bom_before_opening_not_reported.
- Risk: agent-decided — adversary probes caught both; strip a leading BOM for the opening check only, so check_text input is unchanged; classify a suffix-less file by its shebang interpreter; probes graduate into one suite file, probe files deleted.

## Simplicity check
- Drop planned fresh-agent pytest cases for A2; acceptance testing proves agent behaviour (Risk 1), A2 pairs reuse the A1 text pins — taken
- Put the new checker cases beside the existing ones in test_coding_style_contract.py instead of a new test file — taken
- Drop a dedicated check_text_results_unchanged case; existing narration, restatement and clean tests cover A4 — taken
- Drop the extra read-through checklist item; the checker and the Mandatory rule already carry it — taken
- Merge the checker and rule-text tasks into one task — taken
- Release metadata as a Build fix-round step instead of a planned task — taken

## Questions asked
① — what — 好，開一個改動把檔案開頭說明寫進 coding-style（user request）
① — consequence — AIDEV-NOTE 標記註解規則要不要放進這次改動：A 不放（建議）；B 一起放 → user chose A
① — done — 確認這份目標說明？ → 確認

## Risks
1. A2 is behavioural (a fresh agent follows the new rule); tests prove the rule text and checker, acceptance testing proves an agent applies them.
2. user-decided — anchor comments for agent-binding rules (AIDEV-NOTE) stay out of this change (kouko, 2026-12-14, option A).
3. agent-decided — the checker accepts any leading comment for TypeScript, Shell (after a shebang) and Swift, even a bare marker, and requires a non-empty module docstring for Python; it does not judge wording, per intent Constraints.
4. Agents editing an existing file without an opening will now get a finding and add one line; accepted with the intent's no-exception constraint.
5. agent-decided — release loom-code 3.105.0 (minor: new rule and checker finding) at Build's last fix round, before finalize-review.
