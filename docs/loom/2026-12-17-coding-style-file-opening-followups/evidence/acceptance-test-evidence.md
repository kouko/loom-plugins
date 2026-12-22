# coding-style file-opening follow-ups — acceptance test evidence

Tried on 2026-12-22, in a clean copy of the project at 945df1f074964104c7610f73c8a61b3309be883f.

Setup: fresh `git clone` into a temporary directory outside the repository, detached at that
commit, no uncommitted files. loom-code there is version 3.107.1. The skill needs no install
step: a folder of rules plus a standalone checker, run as
`python3 loom-code/skills/coding-style/scripts/checker_minimal.py <file>`. Interpreters:
Python 3.9.6 (`/usr/bin/python3`, macOS system) and 3.11.14 (3.11 is what
`.github/workflows/loom-code-ci.yml:113` pins). Two copies of the checker were compared:

- base: origin/main at ff5c2703d6387351fd4c7b52af7ba054fb0c0f1b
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
- How I tried it: ran the base and HEAD checker (its `check_file`, imported in one process) on each probe
  file, both versions;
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
  | NUL inside `'Purpose.'` | crash | reported | not reported |
  | `'Purpose.'` / `"Purpose."` / `r'Purpose.'` + syntax error | reported | reported | not reported |
  | `'It\'s the purpose.'` + syntax error | reported | reported | not reported |
  | shebang + coding line + `'Purpose.'` + syntax error | reported | reported | not reported |
  | BOM + `'Purpose.'`; `'Purpose.'  # note`; `'Purpose.'; x = 1`; bad escape inside `'...'`; each + syntax error | reported | reported | not reported |
  | `"Purpose."` + 100000-deep parentheses | reported | reported | not reported |
  | no docstring + 100000-deep parentheses | reported | reported | reported |
  | `''`, `"".join(x)`, `x = 1`, unclosed `'Purpose.` + syntax error | reported | reported | reported |
  | `' '`, `''` or `""` + backslash continuation, `'P' + x`, `b'P'`, `f'P'`, each + syntax error | reported | reported | reported |
  | `'One.' 'Two.'`, `('Purpose.')`, `'...'` continued over a line with a backslash, each + syntax error | reported | reported | reported |
  | no docstring + attribute chain 100000 long | reported | crash (RecursionError) | reported |
  | docstring + attribute chain 100000 long | not reported | crash (RecursionError) | not reported |

  The strict check covers one literal on one line, so joined, parenthesized and
  backslash-continued strings keep base's result.
- All 699 tracked .py files with the docstring rewritten as its first line in single or double
  quotes, plus a syntax error: 616 were reported by base and are not reported by HEAD; no file
  that has an opening was still reported.
- Tests: 3.11 — 50 passed; 3.9.6 — edges file 22 passed.
- Note (nit, unchanged from base): on 3.11 an expression of 100000 consecutive `-` signs crashes
  both base and HEAD with MemoryError; 3.9 does not crash. No NUL byte is involved.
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
  | docstring's closing quotes removed, later ones kept | 699 | 0 |
  | 500-line docstring, closed + syntax error | 699 | 0 |
  | 500-line docstring, unclosed | 699 | 0 |
  | BOM + syntax error; CRLF + syntax error | 699 each | 0 |
  | backslash path text (`C:\\Users\\x`) inserted in docstring; all still parse | 699 | 0 |
  | NUL appended; NUL inside docstring | 699 each | 3.11: 0. 3.9: 699 and 663 base crashes gone |
  | random truncation; random deletion | 3495 each | 0 |
  | random damage in the first 300 characters | 3495 | 3.11: 0. 3.9: 509 base crashes gone |
  | generated openings | 22800 | 3.11: 486 no longer reported. 3.9: 324 no longer reported, 7600 base crashes gone |

  Every "no longer reported" case opens with a `'...'` or `"..."` string (checked by the script),
  which is what line 4 asks for. Nothing is newly reported. HEAD gives the same result on 3.9
  and 3.11 for every input and never crashed on these. Where base crashed on 3.9, HEAD's result
  equals base's on 3.11, except for 162 generated openings with an accepted quoted docstring.
  The change-narration and restatement findings never differed.
- The three cases the previous run flagged now match base on both versions: an unclosed
  docstring whose next triple quote is followed by a backtick or `(` (not reported); a blank
  `''` or `""` followed by a backslash continuation (reported); a `#` line holding a form feed,
  U+2028 or U+001C before a triple-quoted docstring (not reported). An empty triple-quoted string
  and `"""P {}""".format(1)` in a file that does not parse are again not reported, as on base.
- All remaining differences from origin/main:
  1. A NUL byte no longer crashes the checker on 3.9 (line 4).
  2. In a file that does not parse, a complete, non-blank `'...'` or `"..."` docstring on one
     line is accepted (line 4).
  3. An expression too deep for the parser (attribute chain, 3.11) no longer crashes it with
     RecursionError. Not asked for by line 4; it replaces a crash with a normal result.
- Speed (3.11 / 3.9, seconds, checker command):

  | file | base | HEAD |
  |---|---|---|
  | unclosed docstring, 10,000 lines | 0.03 / 0.03 | 0.03 / 0.03 |
  | unclosed docstring, 40,000 lines | 0.03 / 0.04 | 0.03 / 0.04 |
  | closed docstring + syntax error, 40,000 lines | 0.03 / 0.04 | 0.03 / 0.04 |
  | 40,000 joined string literals | 0.03 / 0.04 | 0.03 / 0.04 |

  Many consecutive `#` lines are slow on base too (40,000 lines: 39 s / 67 s on both checkers,
  measured at 0d317d725, not repeated here): existing cost in the restatement check.
- Evidence: counts and tables above; the scripts and corpora were temporary and are not committed.

## Re-run on 2026-12-22, at 945df1f074964104c7610f73c8a61b3309be883f
- 1: carried over — `git diff f0eed94a8 7515a56d0 -- loom-code/skills/coding-style` is empty, and
  `git diff --name-only` over `loom-code/skills` lists only `checker_minimal.py` for both
  7515a56d0..0d317d725 and 0d317d725..945df1f07, so SKILL.md and the references are
  byte-identical to what the first run read.
- 2: carried over — the agents read only that unchanged rule text. The fix changes one checker
  path, used only for Python that does not parse, so it does not affect the six files.
- 3: re-tested — checker probes for all four languages, both Python versions; rule text unchanged.
- 4: re-tested — NUL, quoted-docstring and deep-expression probes plus the named tests, both versions.
- 5: re-tested — base against HEAD over tracked, broken and generated files, plus timing. The run
  at 0d317d725 gave "partly" (16 of 699 files newly reported); that result is gone.
