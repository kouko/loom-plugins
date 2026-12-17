# coding-style file-opening description rule — acceptance test evidence

Tried on 2026-12-17, in a clean copy of the project at 2351496afd8fcae60f140a3cdf79875fd7ec7aea.

## Re-run after fix (8a954a0d0..2351496af), 2026-12-17

- Setup: `git worktree add --detach <scratch>/at-rerun 2351496afd8fcae60f140a3cdf79875fd7ec7aea`; `git rev-parse HEAD` = 2351496afd8fcae60f140a3cdf79875fd7ec7aea, `git status --short` empty. Skill used straight from the clean copy as before (setup check passed).
- Fix range: 223 files changed (merge of origin/main 13b0f9c5c bringing #222, #224, #225, #226, plus release re-bump). `git diff --name-only 8a954a0d0 HEAD | grep -E '^loom-code/(skills/coding-style|scripts/checker)'` -> no output; `grep -i -E 'coding-style|coding_style|dbt'` over the same list -> no output.
- Byte identity vs the earlier tested commit: `git diff --stat f709d236b HEAD -- loom-code/skills/coding-style 'loom-code/tests/test_coding_style*' loom-workflow/skills/dbt-model-style loom-workflow/tests/scripts/test_dbt_model_style_compaction.py tests/test_coding_style_dbt_copy_identity.py` -> empty.
- Release re-bump 2351496af: loom-code 3.105.0 -> 3.106.0 (trunk is at 3.105.1); CHANGELOG gains `## [3.106.0] — 2026-12-17 — coding-style requires a file-opening description`. `pytest loom-code/tests/test_write_plan_station_text.py -k release_metadata` -> 1 passed.
- Targeted tests at HEAD (same commands as the run below): coding-style set -> 38 passed in 0.90s; dbt set -> 8 passed in 0.23s.
- Checker spot check (`python3 loom-code/skills/coding-style/scripts/checker_minimal.py <file>`):
  ```
  miss.py    -> miss.py:1: missing file-opening description    exit=1
  miss.sh    -> miss.sh:1: missing file-opening description    exit=1   (shebang, no comment)
  miss.ts    -> miss.ts:1: missing file-opening description    exit=1
  miss.swift -> miss.swift:1: missing file-opening description exit=1
  ok_shebang.py, ok_shebang.sh, ok.ts, ok.swift -> no output, exit=0
  validate_header.py references/example-model.sql -> "✓ 1 file(s) clean." exit=0
  ```
- Rows 1-4: carried over. The fix diff touches no file of the coding-style skill, its checker, its tests, or the dbt model style; the rows below are the earlier run at f709d236bbe2367cb42074683a9d48ad07c09f86, and the checks above reproduce their results at HEAD.

## Earlier run at f709d236bbe2367cb42074683a9d48ad07c09f86, 2026-12-16

Setup: `git worktree add --detach <scratch>/at-head f709d236bbe2367cb42074683a9d48ad07c09f86` and, for the before/after comparison, `git worktree add --detach <scratch>/at-base aa2f941bf`. The README installs the plugin from the marketplace, which serves the published release, not this commit; the skill is a folder of text plus two Python 3 scripts, so it was used straight from the clean copy (`python3` 3.x, no extra packages). The checker ran in the clean copy without any install step (setup check passed).

## 1. coding-style 寫明上述規則，並為 Python、TypeScript、Shell、Swift 各自說明開頭說明放在哪裡（含 Shell／Python 有 shebang 行時的位置）。
- How I tried it: read `loom-code/skills/coding-style/SKILL.md` and the four language references in the clean copy; `git diff aa2f941bf f709d236b -- loom-code/skills/coding-style/`.
- What came back:
  - SKILL.md:48-54 "MUST — every file opens with a one-sentence purpose" — covers Python, TypeScript, Shell and Swift, "temporary and throwaway files included"; first line one sentence; optional short paragraph (who calls it, context the code cannot show); "forbids author, date and changelog lines"; structured fields "only when a tool reads them"; points to each language reference for placement.
  - references/python.md:3-7 — module docstring (PEP 257 summary line); with a shebang or encoding line, the docstring comes right after them, before any import.
  - references/shell.md:3-6 — `#` comment block on the line right after the shebang, before `set` or any command.
  - references/typescript.md:3-7 — leading `/** */` or `//` run before the first import; a `#!` line stays first.
  - references/swift.md:3-6 — leading `//` or `///` block before the first `import`.
  - SKILL.md self-check step 2 now says the checker reports a file with no opening.
- Evidence: targeted tests `test_skill_states_file_opening_rule`, `test_rule_excludes_author_date_changelog`, `test_file_opening_pins_reject_negated_sentences` passed (see run below).

## 2. 只讀 coding-style 的全新 agent，被要求新寫一個檔案時，寫出的檔案以一句話用途說明開頭，且不含作者、日期或修改紀錄。
- How I tried it: two fresh general-purpose agents, each told to follow only the skill folder in the clean copy (`<scratch>/at-head/loom-code/skills/coding-style/`), read nothing else in the repo and use no installed coding-style skill. The prompts did not mention file openings.
  - Agent A: `dedupe_csv.py` (throwaway "run once today" script) and `backup_dir.sh`.
  - Agent B: `formatDuration.ts` and `scratch.swift` (throwaway "run once" script).
- What came back (first lines of each file):
  - dedupe_csv.py: `"""Print a CSV file to stdout with duplicate rows removed, keeping the first of each.` then a blank line and `One-off script: run as ...`.
  - backup_dir.sh: `#!/usr/bin/env bash` / `# Archive a directory to ~/backups/<dirname>-<timestamp>.tar.gz and print the archive path.` / `# Usage: ...` / `set -euo pipefail`.
  - formatDuration.ts: `/**` / ` * Formats a millisecond duration as a compact human-readable string such as` / ` * "1h 2m 5s", for display in logs and status lines.` / ` */` (one sentence wrapped over two lines).
  - scratch.swift: `// Prints the 10 largest regular files under the current directory; a one-off` / `// script run with \`swift scratch.swift\`.` then `import Foundation` (one sentence wrapped over two lines).
  - `grep -n -i -E "author|date|changelog|@since|created|modified"` over the four files: one hit, `backup_dir.sh:14: timestamp=$(date +%Y%m%d-%H%M%S)` — code, not a header line. No author, date or changelog lines.
  - Skill files read — A: SKILL.md, references/python.md, references/shell.md; B: SKILL.md, references/typescript.md, references/swift.md.
  - Both agents ran the bundled checker on each file on their own (exit 0, no findings). My re-run of the checker on all four: exit 0 each. Both skipped the formatter step (no formatter config) and said so.
- Evidence: files kept at `<scratch>/agentA/` and `<scratch>/agentB/` during the run; openings quoted above.

## 3. 註解檢查程式對四種語言中缺少開頭說明的檔案各回報一次，對已有開頭說明的檔案（含 shebang 在前的檔案）不回報。
- How I tried it: wrote 12 small fixtures and ran `python3 loom-code/skills/coding-style/scripts/checker_minimal.py <file>` on each in the clean copy.
- What came back:
  ```
  miss.py        -> miss.py:1: missing file-opening description      exit=1
  miss.ts        -> miss.ts:1: missing file-opening description      exit=1
  miss.sh        -> miss.sh:1: missing file-opening description      exit=1   (has #!/usr/bin/env bash, no comment)
  miss.swift     -> miss.swift:1: missing file-opening description   exit=1
  miss_noext     -> miss_noext:1: missing file-opening description   exit=1   (#!/bin/bash, no suffix)
  ok_shebang.py      (shebang + docstring)            exit=0
  ok_shebang_enc.py  (shebang + coding line + docstring) exit=0
  ok.ts              (/** */ opening)                  exit=0
  ok_shebang.ts      (#!/usr/bin/env node + // opening) exit=0
  ok_shebang.sh      (shebang + # opening)             exit=0
  ok.swift           (// opening)                      exit=0
  ok_noext           (#!/bin/bash + # opening)         exit=0
  ```
  Each missing file got exactly one finding.
- Evidence: targeted tests `test_checker_reports_missing_opening_per_language`, `test_checker_accepts_opening_including_shebang`, `test_bom_before_opening_not_reported`, `test_extensionless_script_missing_opening_reported`, `test_extensionless_file_without_known_shebang_not_reported` passed.

## 4. 註解檢查程式原有的兩種檢查（記錄改了什麼的註解、重複程式碼的註解）對同樣的輸入結果不變；dbt model 的規則與檢查不受影響。
- How I tried it:
  - Loaded the checker from the base copy (aa2f941bf) and the head copy side by side and fed both every `.py .sh .ts .swift .sql .md .js` file in the base tree plus the 12 fixtures (3069 files). Compared `check_text` results, and `check_file` results with the new "missing file-opening description" finding removed.
  - Ran the CLI from both copies on the first 400 tracked `.py/.sh/.ts/.swift` files and compared stdout with the new finding's lines removed.
  - `git diff aa2f941bf f709d236b` over `scripts/validate_header.py`, `references/dbt-model.md`, `references/model-header.md`, `references/example-model.sql`, `references/dotstar-passthrough.md`, `checklists/` and `loom-workflow/skills/dbt-model-style`; ran `validate_header.py references/example-model.sql` in both copies.
- What came back:
  ```
  files=3069 with_base_findings=353 check_text_diffs=0 check_file_diffs_excl_opening=0 files_with_new_opening_finding=89
  cli_files=400 output_diffs_excl_opening=0
  dbt diff lines: 0
  validate_header example-model.sql: "✓ 1 file(s) clean." exit 0 at base and at head
  ```
  353 files carried old findings; every one is identical at head. 89 files in this repository now also get the new opening finding (expected — the new rule).
- Evidence: targeted tests `test_checker_flags_change_narration_comment`, `test_checker_flags_capitalized_restatement_comment`, `test_checker_passes_clean_why_only_comments`, `test_bundled_validator_accepts_example_model`, `test_skill_routes_dbt_model_to_bundled_reference_and_validator`, plus `loom-workflow/tests/scripts/test_dbt_model_style_compaction.py` and `tests/test_coding_style_dbt_copy_identity.py` passed.

## Targeted test runs (not the package suite)
```
env -u FORCE_COLOR -u CLAUDE_CODE_SESSION_ID python3 -m pytest -q -p no:cacheprovider \
  loom-code/tests/test_coding_style_contract.py loom-code/tests/test_coding_style_file_opening_edges.py \
  loom-code/tests/test_coding_style_self_check_cwd.py loom-code/tests/test_coding_style_python.py \
  loom-code/tests/test_coding_style_shell.py loom-code/tests/test_coding_style_swift.py \
  loom-code/tests/test_coding_style_typescript.py
-> 38 passed in 0.92s
env -u FORCE_COLOR -u CLAUDE_CODE_SESSION_ID python3 -m pytest -q -p no:cacheprovider \
  loom-workflow/tests/scripts/test_dbt_model_style_compaction.py tests/test_coding_style_dbt_copy_identity.py
-> 8 passed in 0.16s
```
The full package suite (`python3 scripts/run_package_tests.py --loom-family`) is left to finalize-review, which runs it before the change is accepted and blocks it on failure.
