# coding-style file-opening follow-ups — acceptance test evidence

Tried on 2026-12-22, in a clean copy of the project at 74dbb391fbf35a58a21d4834d43fb6b11a6c2b7e.

What was run at that commit is in the last section; sections 1-5 hold the earlier, wider
measurements and name the commit each was made at.

Setup: fresh `git clone` into a temporary directory outside the repository, detached at that
commit, no uncommitted files. loom-code there is version 3.110.1. The skill needs no install
step: a folder of rules plus a standalone checker, run as
`python3 loom-code/skills/coding-style/scripts/checker_minimal.py <file>`. Interpreters:
Python 3.9.6 (`/usr/bin/python3`, macOS system) and 3.11.14 (3.11 is what
`.github/workflows/loom-code-ci.yml:113` pins). Two copies of the checker were compared:

- base: origin/main at ff5c2703d6387351fd4c7b52af7ba054fb0c0f1b, the base before the rebase; the
  later bases a2be227545ba022e48462c3ab3e3853b2285b2e0 and 5518974208458c9525eb9be55687f8917ccce9ae
  have the same checker (git blob 2a5bb82b1)
- HEAD: the checker at the tested commit (git blob f2af8150a), the same as at 945df1f07 and 64d09248e

The branch was rebased after the measurements in sections 1-5. The branch SHAs in the list
below and in those sections are pre-rebase and no longer in the branch's history; 64d09248e and 945df1f07 stay reachable from
branch backup/coding-style-followups-6f7977c88. e9cc9ce7eeb548d9ae6dcd682631f3486aa1daaa, the
commit of the previous re-run, is an ancestor of the tested commit.
Where each section was measured:

- Section 1 and the Python file in section 2: first run, 2026-12-17, at f0eed94a860baa383232afe749b053fd4165a25f
- Sections 4 and 5: 945df1f074964104c7610f73c8a61b3309be883f
- Sections 2 and 3: 64d09248e7d4c918820a11616692ce3232dd9e89

The last section says which lines were tried again at the tested commit and which are carried over.

## 1. coding-style 寫明第一行是一句完整說明、不折行，並寫明行長依專案設定、沒有設定時以 72 字元為參考。
- How I tried it: read `loom-code/skills/coding-style/SKILL.md` in the clean copy.
- What came back: SKILL.md:48-56 — "whose first line states the file's purpose in one
  sentence. Keep that whole sentence on the first line, within the project's configured
  line length, or PEP 8's 72 characters as a reference when the project configures none.
  Shorten a longer sentence rather than wrap it onto a second line."
- Evidence: the quoted lines; the text pins in `loom-code/tests/test_coding_style_contract.py`
  pass (45 passed together with the edges file, Python 3.11, see row 4).

## 2. 只讀 coding-style 的全新 agent 寫新檔案時，第一行本身是一句完整的用途說明，沒有折到第二行。
- How I tried it: dispatched three fresh general-purpose agents, one each for Swift, TypeScript
  and Shell. Each was told to read only the clean copy's SKILL.md and its language reference,
  write two files and run the self-check. The prompts never mentioned file openings, first
  lines, line length or where a tool line goes. The Swift actor, the retry module and the log
  script carried a deliberately long purpose; the other file in each pair needs a tool line first.
- What came back (number = line length in characters):

  | file | line 1 of the file | first line of the opening |
  |---|---|---|
  | `Package.swift` | `// swift-tools-version: 5.9` | `// Declares the TideTable library and its test target.` (54) |
  | `OfflineSyncCoordinator.swift` | the opening | `// Holds offline edits on disk and replays them to the server in order.` (71) |
  | `retryWithBackoff.ts` | `/**` | ` * Retry an async HTTP call with exponential backoff and full jitter.` (69) |
  | `toggleBanner.test.ts` | `/** @jest-environment jsdom */` | `// Check that a banner's hidden attribute can be toggled on and off.` (68) |
  | `rotate_logs.sh` | `#!/usr/bin/env bash` | `# Compress week-old logs in a directory and delete month-old archives.` (70) |
  | `_tidectl` | `#compdef tidectl` | `# Complete tidectl subcommands and options in zsh.` (50) |

  Each is one complete sentence that does not continue on the next line. The checker reports
  none of the six on 3.9.6 or 3.11.14. The three files with a tool line also work in the tool:
  `swift package dump-package` reads tools version 5.9.0, Jest 30.5.2 passes with `--env node` as
  the default, and `compinit` registers `_tidectl` for `tidectl`.
- Python, from the first run (SKILL.md and python.md are unchanged since): `reconcile_ledger.py`,
  shebang first, then `"""Reconcile a bank CSV export against the internal ledger CSV export.` (70).
- Evidence: the table; the files were temporary and are not committed.

## 3. 規則對「用哪種註解」與「空檔案」的說法和檢查程式的實際行為一致；Swift 的說明寫明 shebang 留在第一行。
- How I tried it: read SKILL.md "Every file opens" and Self-check step 2 and swift.md
  "File opening" in the clean copy; ran the base and HEAD checker on 21 probe files under both
  Python versions.
- What came back: the rule says "native leading comment (a module docstring in Python)" and
  covers a file "that holds content beyond blank lines and a shebang"; swift.md says "A `#!`
  line, or the `// swift-tools-version:` line in a `Package.swift`, stays first when present
  and the opening follows it." Identical on base and HEAD, 3.9
  and 3.11:
  - not reported: empty .py/.ts/.sh/.swift; blank-only .py/.ts; shebang-only .py/.sh/.swift;
    shebang + `//` .swift; `//`, `///`, `/* */` .swift; `/** */`, `//` .ts; docstring .py;
    shebang + `#` .sh
  - reported: no comment .swift/.ts; `#` comment without docstring .py; shebang + no comment .sh
- Note (nit, unchanged from base): the checker also accepts `/* */` in Swift and TypeScript,
  which the two language references do not list.
- Tool-required first lines (swift.md, typescript.md, shell.md): I wrote each file in the order
  the reference asks for and, as a contrast, with the opening above the tool line, then ran the
  real tool. Swift 6.4.4 and zsh 5.9 were already installed; Jest 30.5.2 with
  jest-environment-jsdom was installed only inside the temporary directory.

  | file | tool line first, then opening | opening above the tool line |
  |---|---|---|
  | `Package.swift`, tools version 5.9 | `swift package dump-package` reads 5.9.0 | error: "the manifest is backward-incompatible with Swift < 6.0 because the tools-version was specified in a subsequent line" |
  | `Package.swift`, tools version 6.0 | reads 6.0.0 | reads 6.0.0 |
  | Jest test, .ts and .js, opening as `/** */` or `//`, default environment node | passes, `document` exists | fails, `document` is undefined |
  | `_tidectl` completion file | `compinit` registers it | not registered |
  | Swift script with a `#!` line | runs, prints its output | not tried |

  The checker reports none of the files in the reference's order, on 3.9.6 and 3.11.14.
  The .ts Jest files hold no type syntax, so no TypeScript transform or type check was run.
- Tests on 3.11: `test_coding_style_file_opening_edges.py` and `test_coding_style_contract.py`,
  50 passed.
- Note (nit, not from this change): a file whose only comment is the tool line is not reported,
  because the checker takes that line as the opening. An extensionless `_tidectl` has no `#!`
  line, so the checker does not check its opening at all.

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
  | tracked files, counted at 945df1f07 on the old base | 752 (109 with findings) | 0 |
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

## Re-run on 2026-12-22, at e9cc9ce7eeb548d9ae6dcd682631f3486aa1daaa
- What changed: only the base, from ff5c2703d to a2be22754 (PR #231, loom-workflow critique text and
  version 5.38.1), and this change's plan, report and evidence documents.
- Identity: `git rev-parse <commit>:loom-code` gives tree d353a485ba79f5322bfa7585a15f4324ac3ce307 for
  both 64d09248e and the tested commit, so every file under loom-code/ is byte-identical. The base
  checker is the same blob on both bases.
- Run at the tested commit in a fresh clone: `test_coding_style_file_opening_edges.py` and
  `test_coding_style_contract.py` 50 passed on 3.11; the edges file 22 passed on 3.9.6. The checker
  command on six files, same on both versions: a docstring with a NUL byte, `'Purpose.'` before a
  syntax error, an unclosed docstring before a backtick docstring, and the fresh agent's
  `Package.swift` are not reported (exit 0); NUL without a docstring and a Swift file without a
  comment are reported (exit 1).
- The 752 and 699 file counts were not measured again. The rebase adds or removes no code file and
  edits one, `loom-workflow/tests/scripts/test_release_metadata.py` (a version string).
- 1: carried over — SKILL.md and the references are identical.
- 2: carried over — the rule text the agents read is identical.
- 3: carried over — rule text and checker are identical.
- 4: carried over — the checker is identical, and the short run above agrees.
- 5: carried over — the HEAD checker and the base checker are both identical.

## Re-run on 2026-12-22, at 74dbb391fbf35a58a21d4834d43fb6b11a6c2b7e
- What changed: trunk 5518974208458c9525eb9be55687f8917ccce9ae was merged in and the release was
  renumbered to loom-code 3.110.1.
- Identity: `git rev-parse <commit>:loom-code/skills/coding-style` gives tree
  1b15d934f43c4821c9dcd91ec9e7f9e1fb03b783 for e9cc9ce7e, a969eab1a and the tested commit.
  `test_coding_style_contract.py` (blob e75405938) and `test_coding_style_file_opening_edges.py`
  (blob 0275e016c) are also the same at all three.
- Setup: fresh `git clone`, detached at the tested commit, clean before and after the run. The
  checker ran directly from the clone. "Base" is the checker at origin/main 551897420.
  Interpreters: 3.9.6 (`/usr/bin/python3`) and 3.11.14.
- 1: re-tested — read SKILL.md:48-56 at this commit: "Keep that whole sentence on the first line,
  within the project's configured line length, or PEP 8's 72 characters as a reference when the
  project configures none. Shorten a longer sentence rather than wrap it onto a second line."
- 2: carried over — no fresh writer was dispatched. The rule text and language references the
  writers read are byte-identical (tree hash above), and the merged trunk changes are outside
  that folder.
- 3: re-tested — read the rule, Self-check step 2 and swift.md, whose "File opening" keeps a `#!`
  line first. Then ran 24 probe files; base and HEAD agree, on both versions:
  - not reported (exit 0): empty .py/.ts/.sh/.swift; blank-only .py/.ts; shebang-only
    .py/.sh/.swift; docstring .py; `/** */` and `//` .ts; shebang + `#` .sh; `//`, `///`, `/* */`
    and shebang + `//` .swift; tool line then opening in `Package.swift`, a Jest .ts and a
    `#compdef` .zsh
  - reported (exit 1): `#` comment without docstring .py; no comment .ts/.swift; shebang + no
    comment .sh
  - real tools: `swift package dump-package` (Swift 6.4.4) reads 5.9.0 with the tools-version line
    first, and exits 1 with the opening above it; a `#!` Swift script runs; `compinit` registers
    `_tidectl` with `#compdef` first, and does not with the opening above it. Jest was not run
    again; its result in section 3 is from 64d09248e.
- 4: re-tested — 21 probe files, HEAD the same on both versions, no traceback from the command:
  - NUL after or inside a triple-quoted or `'...'` docstring: not reported. NUL without a
    docstring, or as first byte: reported. Base crashes with ValueError on all six on 3.9.6.
  - `'Purpose.'`, `"Purpose."`, `r'Purpose.'`, an escaped quote, shebang + coding line, BOM and a
    trailing comment, each before a syntax error: not reported (base: reported).
  - `''`, `"".join(x)`, `x = 1`, an unclosed `'`, `'P' + x` and `b'P'`, each before a syntax
    error: reported, as on base. `"""Purpose."""` before a syntax error: not reported, as on base.
  - no docstring + attribute chain 100000 long: reported; base crashes with RecursionError on 3.11.
  - Tests, run with `env -u FORCE_COLOR -u CLAUDE_CODE_SESSION_ID uv run --isolated`: both
    coding-style files 50 passed on 3.11 (`requirements-package-tests.lock`); the edges file 22
    passed on 3.9.6 (pytest and pyyaml, no lock).
  - The package suite was not run here; finalize-review executes it and refuses the attestation
    when it fails.
- 5: re-tested — compared the full `check_file` results (line and reason) of base and HEAD:

  | input | count | differences base -> HEAD |
  |---|---|---|
  | tracked .py/.ts/.tsx/.sh and extensionless `#!` files | 743 (110 with findings) | 0 |
  | .py: syntax error appended | 696 | 0 |
  | .py: every `"""` after the first removed | 696 | 0 |
  | .py: BOM + syntax error; CRLF + syntax error | 696 each | 0 |
  | .py: NUL appended | 696 | 3.11: 0. 3.9: 696 base crashes gone |
  | .py: random truncation; random deletion | 696 each | 0 |

  HEAD never crashed, and its finding counts are the same on 3.9 and 3.11. The file counts differ
  from section 5 because the tracked files changed. The generated openings, the 500-line
  docstrings and the timings in section 5 were not repeated.
- The scripts and probe files were temporary and are not committed.
