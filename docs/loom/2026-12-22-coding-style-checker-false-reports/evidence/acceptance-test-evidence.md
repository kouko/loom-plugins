# Fewer false reports from the coding-style comment checker — acceptance test evidence

Tried on 2026-12-23, in a clean copy of the project at 2bdec1e90db7387274400800a1b0da7687766c2d.
Base for comparison: b32121c89 (origin/main). Earlier runs tested 204486bc9 and
e705b64ed. Sections 1, 2, 3, 5 and 6 are from this run; section 4 is carried over.

Setup: a new detached `git worktree`; the checker ran there with plain
`python3 loom-code/skills/coding-style/scripts/checker_minimal.py <file>` and
no installation. "Base" below is the same script taken from b32121c89.

Tests covering this change, run in the clean copy:
`env -u FORCE_COLOR -u CLAUDE_CODE_SESSION_ID uv run --isolated --with-requirements requirements-package-tests.lock python -m pytest -q -p no:cacheprovider loom-code/tests/test_coding_style*.py loom-code/tests/test_adversarial_nul_after_indented_block.py loom-code/tests/test_adversarial_wrapped_trailing_comment.py`
gave `90 passed in 2.31s`. The full package suite was not run here; it belongs to finalize-review.

## 1. Python 字串裡以 `#` 或 `//` 開頭的行，不會被回報為註解問題。
- How I tried it: hand-made Python files, base and changed checker, Python 3.15.
- What came back:
  - Triple-quoted string holding `# removed the old parser`, `// changed to use v2`, and an indented `# refactored in PR 12`: base reported 3 findings, exit 1; changed reported none, exit 0.
  - The same kind of lines in an f-string and a raw string: base 2 findings; changed none.
  - Control, a real comment `# removed the old parser`: both reported it at line 2, exit 1.
- Limit confirmed: in a Python file that does not parse, `# removed the old parser` inside a string is still reported. The changelog says so.

## 2. 一段註解折成連續多行時，不會因為後面某一行的開頭字詞而被回報。
- How I tried it: a comment wrapped so later lines begin with "removed by the owner" and "updated data", in `.py`, `.ts`, `.sh` and `.swift`, plus a Python comment that starts after code and wraps below it.
- What came back: base reported the later lines in all five files; changed reported none, exit 0.
- Control, narration on the first line (`# removed the old parser because it was` / `# slow on large files`): changed still reported it at line 2, with the wrapped text joined.
- Limit confirmed: `# Reads the config once at start.` / `# removed the old parser in PR 12.` was reported by base and is not reported by changed.

## 3. 2026-12-22 測得的誤報中，前兩類共 16 個不再出現；當時正確的 5 個仍會被回報。
- How I tried it: both checkers, one command per file, over `git ls-files *.py *.ts *.tsx *.sh *.swift` (747 files), then compared every output line.
- What came back: comment findings went from 27 to 10; 17 gone, 10 kept, 0 new. No run wrote to stderr.
- Gone, inside Python strings (11):
  - `docs/loom/2026-09-27-prose-evidence-class/evidence/probes/`: `test_exemption_mixed_delta.py:42` and `:48`, `test_exemption_non_test_py_under_evidence.py:42` and `:48`, `test_exemption_py_under_change_store.py:46` and `:52`, `test_exemption_sh_under_evidence.py:41` and `:47`
  - `loom-code/scripts/loom_checker.py:540`, `loom-code/tests/test_loom_checker_intake.py:1214`, `loom-code/tests/test_loom_checker_intent.py:19`
- Gone, wrapped comments (5): `second_vendor_policy.py:38`, `test_probes_coldread_abuse_coldread_wave1.py:173`, `test_abuse_coldread_wave1.py:173`, `verify_cot_html.py:713`, `check-memory-store-integrity.sh:39`
- Gone, one more: `loom-code/tests/test_adversary_routing.py:1079`, counted in the third category of the intent but also a wrapped line.
- Kept, correct (5): `test_propose.py:712` and `:719`, `classify-test-files.py:1146`, `refs.unit.ts:225` (line 224 before main moved it; same comment, "Add to existingFiles"), `test_references.py:659`
- Kept, false (5): `test_probe_maintenance_abuse.py:298`, `memory-grep.sh:91`, `test_handoff_skill_md.py:164`, `test_skill_md.py:142` (recap-state), `test_independent_advisor_compaction.py:77`

## 4. coding-style 要求 agent 逐項確認檢查程式的回報，只修正確實違規的註解，並說明判定為誤報的項目。
- Carried over from the run at e705b64ed; reason in the last section.
- How I tried it: read the changed Self-check and followed it literally on a small Python file. The base text said "Fix every finding it reports"; that sentence is gone from the skill folder.
- What came back:
  1. Formatter: skipped; the scratch file belongs to no project with a formatter.
  2. Checker, exit 1, two findings:
     - line 3 `Fixed delay between attempts, because the server bans clients that speed up.` Judged false: "Fixed" is an adjective and the comment gives a reason. Left unchanged.
     - line 6 `Changed from 3 to 8 after the outage.` Judged true: it records a past change. Replaced with `A sync job gives up after this many tries.`
  3. Second run, exit 1, only line 3 remains. The text now says a false report left in place is reported again and keeps the exit code at 1, and the step still succeeds, so the check ends there.
- What this proves: the text asks for all three things and can be followed from start to end.
- What it does not prove: that every agent will follow it, or judge each finding correctly. One tester who knew the intent followed it; no separate agent was tried blind.

## 5. 缺少檔案開頭說明的檢查結果不變；無法解析的 Python 檔案仍能完成檢查。
- How I tried it: compared missing-opening lines from the 747-file run; ran ten hand-made Python files on Python 3.9.6, 3.12.11, 3.13.5 and 3.15.3, base and changed.
- What came back:
  - Missing openings: 88 before and 88 after, identical lines in identical order.
  - Broken files (8): unclosed bracket, bad indentation, unclosed string, NUL byte, NUL byte after an indented block (with and without an opening), 5000 nested brackets, merge-conflict markers. Every run finished without a traceback on all four versions, with the same output as base, including the real violation wherever one was placed.
  - A valid file with no opening was reported; an empty file was not. Both as before.

## 6. 四處 README 說明 coding-style 已包含 dbt model 規則，且一般 SQL 尚未涵蓋。
- How I tried it: read the coding-style row in all four files and searched them, and the skill folder, for the old "await dbt integration" wording in English, Japanese and Chinese.
- What came back: no old wording left. The rows say:
  - `README.md:135` and `loom-code/README.md:89`: "dbt model rules are included; plain SQL outside dbt is not covered yet."
  - `loom-code/README.ja.md:89`: 「dbt model の規則を含む。dbt 以外の通常の SQL は未対応。」
  - `loom-code/README.zh-TW.md:78`: 「已包含 dbt model 規則，dbt 以外的一般 SQL 尚未涵蓋。」
- The claim matches the skill: its folder holds `references/dbt-model.md` and SKILL.md says plain SQL outside dbt is not covered yet.

## Re-run on 2026-12-23, at e705b64ed

Changes since 204486bc9: replayed onto main 3.113.0, version 3.113.1, one more
sentence in Self-check step 2, and a more precise changelog bullet. The diff
from 204486bc9 to e705b64ed over the checker script and its three test files
is empty. The version reads 3.113.1 in the root README, the three loom-code
READMEs and the four manifests.

- 1: re-tested — string cases and the real-comment control; same results.
- 2: re-tested — five wrapped files, the first-line control and the mid-comment limit; same results.
- 3: re-tested — the whole tracked file set, now 747 files; same 17 gone, 10 kept, 0 new.
- 4: re-tested — the new text followed from the start on a fresh copy of the sample file.
- 5: re-tested — 90 missing openings, identical to base, and all ten hand-made files on four Python versions; same results.
- 6: re-tested — all four README rows and the search for old wording; same results.

## Re-run on 2026-12-23, at 2bdec1e90

Changes since e705b64ed: a merge of main (file-preview 0.2.3, its documents,
one root-level test and two file-preview lines in the root README), plus this
change's own report, evidence and attestation. `git diff --quiet e705b64ed
2bdec1e90 -- loom-code` exits 0: everything under `loom-code/` is identical.
Setup check: the new clean copy ran the checker and the 90 tests.

- 1: re-tested — string cases, the real-comment control and the unparsable-file limit; same results.
- 2: re-tested — five wrapped files, the first-line control and the mid-comment limit; same results.
- 3: re-tested — the whole tracked file set, 747 files, base b32121c89: 27 to 10; same 17 gone, 10 kept, 0 new. One kept finding moved from `refs.unit.ts:224` to `:225`.
- 4: carried over — the skill text and the checker it runs are both under `loom-code/`, which is identical, and the sample file came from no project file.
- 5: re-tested — missing openings are now 88, identical in base and changed (90 before this merge, because main changed the file-preview files); all ten hand-made files on four Python versions gave the same results.
- 6: re-tested — all four README rows and the search for old wording; the merge changed only file-preview lines in the root README.
