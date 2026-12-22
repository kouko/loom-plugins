# coding-style file-opening follow-ups — acceptance test evidence

Tried on 2026-12-22, in a clean copy of the project at 0d317d7259055408386a60bac0308cae50301817.

Setup: fresh `git clone` into a temporary directory outside the repository, detached at that
commit, no uncommitted files. loom-code there is version 3.107.1. The skill needs no install
step: a folder of rules plus a standalone checker, run as
`python3 loom-code/skills/coding-style/scripts/checker_minimal.py <file>`. Interpreters:
Python 3.9.6 (`/usr/bin/python3`, macOS system) and 3.11.14 (3.11 is what
`.github/workflows/loom-code-ci.yml:113` pins). Three copies of the checker were compared:

- base: origin/main at ff5c2703d6387351fd4c7b52af7ba054fb0c0f1b
- mid: 7515a56d0, before the fix (the version the first run tested)
- HEAD: the tested commit

Sections 1 and 2 hold the first run's evidence (2026-12-17, at
f0eed94a860baa383232afe749b053fd4165a25f, since rebased); they are carried over, see the
re-run section. Sections 3 to 5 are this run's.

## 1. coding-style 寫明第一行是一句完整說明、不折行，並寫明行長依專案設定、沒有設定時以 72 字元為參考。
- How I tried it: read `loom-code/skills/coding-style/SKILL.md` in the clean copy.
- What came back: SKILL.md:48-56 — "whose first line states the file's purpose in one
  sentence. Keep that whole sentence on the first line, within the project's configured
  line length, or PEP 8's 72 characters as a reference when the project configures none.
  Shorten a longer sentence rather than wrap it onto a second line."
- Evidence: the quoted lines; the text pins in `loom-code/tests/test_coding_style_contract.py`
  pass (45 passed together with the edges file, Python 3.11, see row 4).

## 2. 只讀 coding-style 的全新 agent 寫新檔案時，第一行本身是一句完整的用途說明，沒有折到第二行。
- How I tried it: dispatched five fresh general-purpose agents. Each was told to read only
  the clean copy's coding-style SKILL.md and the matching language reference, then write a
  file and run the style's self-check. The prompts never mentioned file openings, first
  lines or line length. Two prompts (TypeScript retry module, Swift offline-sync actor) and
  the Python reconciliation script carried a deliberately long, multi-clause purpose.
- What came back (first line of each opening; number = line length in characters):
  - `retryWithBackoff.ts` (long purpose): `/**` then
    ` * Retries an async HTTP call with exponential backoff and full jitter.` (71)
  - `slugify.ts`: `/**` then ` * Turns human-readable titles into URL-safe, hyphen-joined slugs.` (66)
  - `OfflineSyncCoordinator.swift` (long purpose):
    `// Queues offline edits on disk and replays them to the server in order.` (72)
  - `Date+ISOWeek.swift`: `// ISO 8601 week number and week-based year for Foundation dates.` (65)
  - `reconcile_ledger.py` (long purpose, shebang first):
    `"""Reconcile a bank CSV export against the internal ledger CSV export.` (70)
  - `rotate_logs.sh` (shebang first):
    `# Compress week-old logs in a directory and delete month-old archives.` (70)
  In every file the first line is a complete sentence ending in a period, followed by a
  blank comment line before any further paragraph; none continues the sentence on line 2.
  All are within 72 characters. In TypeScript the `/**` delimiter takes its own line and
  the sentence is the block's first text line, which is the reference's
  `/** ... */` form. The checker reports nothing on all six (exit 0, Python 3.11).
- Evidence: the six files under the scratch folder `a2/` (not committed; first lines quoted above);
  `head -8 <file> | awk '{print length($0), $0}'` output above.

## 3. 規則對「用哪種註解」與「空檔案」的說法和檢查程式的實際行為一致；Swift 的說明寫明 shebang 留在第一行。
- How I tried it: read SKILL.md "Every file opens" and Self-check step 2 and swift.md
  "File opening" in the clean copy; ran the base and HEAD checker on 21 probe files under both
  Python versions.
- What came back: the rule says "native leading comment (a module docstring in Python)" and
  covers a file "that holds content beyond blank lines and a shebang"; swift.md says "A `#!`
  line, when present, stays first and the opening follows it." Identical on base and HEAD, 3.9
  and 3.11:
  - not reported: empty .py/.ts/.sh/.swift; blank-only .py/.ts; shebang-only .py/.sh/.swift;
    shebang + `//` .swift; `//`, `///`, `/* */` .swift; `/** */`, `//` .ts; docstring .py;
    shebang + `#` .sh
  - reported: no comment .swift/.ts; `#` comment without docstring .py; shebang + no comment .sh
- Note (nit, unchanged from base): the checker also accepts `/* */` in Swift and TypeScript,
  which the two language references do not list.

## 4. 在專案支援的最低 Python 版本上，含 NUL 字元的 Python 檔案不會讓檢查程式當掉；解析失敗但以單引號 docstring 開頭的檔案不會被回報缺少說明。
- How I tried it: ran the base and HEAD checker as a command on each probe file, both versions;
  then the criterion's tests in the clean copy:
  `env -u FORCE_COLOR -u CLAUDE_CODE_SESSION_ID uv run --no-project --python 3.11 --with pytest --with pyyaml python -m pytest -q loom-code/tests/test_coding_style_file_opening_edges.py loom-code/tests/test_coding_style_contract.py`
  and the edges file alone with `--python /usr/bin/python3`.
- What came back (HEAD is the same on both versions):

  | file | base 3.9.6 | base 3.11.14 | HEAD |
  |---|---|---|---|
  | docstring, NUL later in the file | crash (ValueError) | not reported | not reported |
  | NUL inside the docstring | crash | not reported | not reported |
  | `'Purpose.'`, NUL later | crash | reported | not reported |
  | no docstring, NUL | crash | reported | reported |
  | NUL as first byte | crash | reported | reported |
  | `'Purpose.'` / `"Purpose."` / `r'Purpose.'` + syntax error | reported | reported | not reported |
  | `'It\'s the purpose.'` + syntax error | reported | reported | not reported |
  | shebang + coding line + `'Purpose.'` + syntax error | reported | reported | not reported |
  | `"Purpose."` + 100000-deep parentheses | reported | reported | not reported |
  | no docstring + 100000-deep parentheses | reported | reported | reported |
  | `''`, `"".join(x)`, `x = 1`, unclosed `'Purpose.` + syntax error | reported | reported | reported |

  Tests: 3.11 — 49 passed; 3.9.6 — edges file 21 passed. HEAD never crashed on any input in
  this section or section 5.
- The package suite (`python3 scripts/run_package_tests.py --loom-family`) was not run here;
  finalize-review executes it and refuses the attestation when it fails.

## 5. 檢查程式原有的檢查（記錄改了什麼、重複程式碼、缺少開頭說明）對其他輸入的結果不變。
- How I tried it: a script imported base and HEAD and compared `check_file` results (line and
  reason) for every tracked .py/.ts/.tsx/.mts/.cts/.sh/.bash/.zsh/.swift file plus
  extensionless `#!` files, then for broken variants of all 699 tracked .py files, then for
  22,800 generated openings (10 preambles x 38 openings x 20 continuations x 3 ways to break
  the parse). Then I timed the checker command on growing files.
- What came back, 3.9.6 and 3.11.14 giving the same counts unless noted:

  | input | count | differences base -> HEAD |
  |---|---|---|
  | tracked files | 752 (109 with findings) | 0 |
  | syntax error appended | 699 | 0 |
  | docstring never closed (all later triple quotes removed) | 699 | 0 |
  | docstring's closing quotes removed, later ones kept | 699 | 16 newly reported |
  | 500-line docstring, closed + syntax error | 699 | 0 |
  | 500-line docstring, unclosed | 699 | 0 |
  | BOM + syntax error; CRLF + syntax error | 699 each | 0 |
  | backslash path text (`C:\\Users\\x`) inserted in docstring; all still parse | 699 | 0 |
  | NUL appended; NUL inside docstring | 699 each | 3.11: 0. 3.9: 699 and 663 base crashes gone |
  | random truncation; random deletion | 3495 each | 0 |
  | random damage in the first 300 characters | 3495 | 54 newly reported; 3.9: also 509 base crashes gone |

  The change-narration and restatement findings never differed in any comparison.

- Remaining differences from origin/main, all in Python files that do not parse:
  1. Intended (line 4): no crash on NUL (3.9); single- and double-quoted docstrings accepted.
  2. Intended (plan W1-03): an empty or blank triple-quoted string, and a triple-quoted string
     continued as an expression (`.format(1)`, `+ x`, `% x`, `,`, `[0]`, ` if a else b`), are
     now reported. The same rule reports any other text after the closing quotes and a blank
     (` x`, a no-break space).
  3. Not intended: a docstring that lost its closing quotes is reported when the next triple
     quote in the file is followed by a character that is not a letter, digit, underscore,
     quote or line end. 16 of 699 files (663 have two or more triple quotes); next character:
     backslash 7, `(` 4, backtick 3, `^` 1, `-` 1. Minimal case, base not reported, HEAD reported:

     ```python
     """Purpose.
     def f():
         """`x` says hi."""
     ```

     The same file with `Say hi.`, CJK text or a line break after the later quotes is not
     reported. Cause: `(?=[\w"'])` in `STRING_LITERAL_RE`,
     `loom-code/skills/coding-style/scripts/checker_minimal.py`. The random-damage cases
     printed (8 of the 54) are stray triple quotes that end the docstring early, the same family.
  4. Not intended, rare: a blank `''` or `""` followed by a backslash continuation and an empty
     line was reported and no longer is.
  5. Not intended, rare: a leading `#` line holding a form feed, U+2028 or U+001C directly
     followed by a triple-quoted docstring is now reported; base treated that character as a line end.

- Speed (3.11 / 3.9, seconds, checker command):

  | file | base | mid | HEAD |
  |---|---|---|---|
  | unclosed docstring, 10,000 lines | 0.03 / 0.03 | 1.92 / 3.54 (and reported) | 0.04 / 0.04 (not reported) |
  | unclosed docstring, 40,000 lines | 0.03 / 0.04 | not run | 0.07 / 0.09 |
  | closed docstring + syntax error, 10,000 lines | 0.03 / 0.03 | 1.97 / 3.54 | 0.04 / 0.04 |
  | 10,000 joined string literals | 0.03 / 0.03 | 2.86 / 3.62 | 0.03 / 0.03 |

  A file of 40,000 consecutive `#` lines takes 39 s (3.11) or 67 s (3.9) on both base and HEAD:
  existing cost in the restatement check, not from this change.
- Verdict: partly. Real files and the fixed regression's main cases match origin/main; item 3
  shows a result that changed without being asked for.
- Evidence: counts and tables above; the scripts and corpora were temporary and are not committed.

## Re-run on 2026-12-22, at 0d317d7259055408386a60bac0308cae50301817
- 1: carried over — `git diff f0eed94a8 7515a56d0 -- loom-code/skills/coding-style` is empty, and
  `git diff --name-only 7515a56d0 HEAD -- loom-code/skills` lists only `checker_minimal.py`, so
  SKILL.md and the references are byte-identical to what the first run read; re-read, still as quoted.
- 2: carried over — the agents read only that unchanged rule text. The fix changes one checker
  path, used only for Python that does not parse; the six files were reported clean and are not
  affected by it.
- 3: re-tested — rule text and checker probes for all four languages, both Python versions.
- 4: re-tested — NUL, quoted-docstring and deep-expression probes plus the named tests, both versions.
- 5: re-tested — base against HEAD over tracked, broken and generated files, plus timing. The
  first run said "no difference" because its broken corpus only appended a syntax error, which
  leaves every docstring closed.
