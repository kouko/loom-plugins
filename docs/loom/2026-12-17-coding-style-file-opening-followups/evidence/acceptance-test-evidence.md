# coding-style file-opening follow-ups — acceptance test evidence

Tried on 2026-12-17, in a clean copy of the project at f0eed94a860baa383232afe749b053fd4165a25f.

Setup: `git worktree add --detach <scratch>/at-clean f0eed94a860baa383232afe749b053fd4165a25f`
(fresh checkout, no uncommitted files). The skill needs no install step: it is a
folder of rules plus a standalone checker run as
`python3 loom-code/skills/coding-style/scripts/checker_minimal.py <file>`. The
checker ran in the clean copy on Python 3.9.6 (`/usr/bin/python3`, macOS system)
and Python 3.11.14 (the version CI pins in `.github/workflows/loom-code-ci.yml:113`).
The base checker for comparisons is `git show e74ddfd2e:loom-code/skills/coding-style/scripts/checker_minimal.py`.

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
- How I tried it: read SKILL.md:48-51 and :129-131, references/{python,typescript,shell,swift}.md
  "File opening" sections, and `_has_opening` (checker_minimal.py:219-237); then ran the
  HEAD checker (3.11) on probe files.
- What came back:
  - Rule now says "native leading comment (a module docstring in Python)" and applies to a
    file "that holds content beyond blank lines and a shebang"; Self-check step 2 says the
    checker reports such files only.
  - swift.md:5-7: "A `#!` line, when present, stays first and the opening follows it."
  - Probes (rc 0 = not reported, rc 1 = missing opening reported):
    empty .py/.ts/.sh/.swift 0; blank-only .ts 0; shebang-only .sh 0; shebang + blank
    .swift 0; shebang + `//` comment .swift 0; `//`, `///`, `/* */` .swift 0; no comment
    .swift 1; `//` and `/* */` .ts 0; no comment .ts 1; `#` comment only (no docstring) .py 1;
    shebang + no comment .sh 1; shebang + `#` comment .sh 0.
  - Note (nit): the checker accepts a `/* */` block in Swift and a plain `/* */` (not `/**`)
    in TypeScript, while swift.md names only `//`/`///` and typescript.md names `/** ... */`
    or `//`. SKILL.md's "native leading comment" covers both, and the checker never reports
    a file the rule accepts; the references are narrower, not contradictory. Unchanged from base.
- Evidence: probe outputs above; `loom-code/tests/test_coding_style_contract.py` and
  `test_coding_style_file_opening_edges.py` (empty-file and shebang-only cases) pass.

## 4. 在專案支援的最低 Python 版本上，含 NUL 字元的 Python 檔案不會讓檢查程式當掉；解析失敗但以單引號 docstring 開頭的檔案不會被回報缺少說明。
- How I tried it: wrote probe files with `printf`, ran base and HEAD checker on each, under
  Python 3.9.6 and 3.11.14. Then ran the criterion's tests:
  `env -u FORCE_COLOR -u CLAUDE_CODE_SESSION_ID uv run --no-project --python 3.11 --with pytest --with pyyaml python -m pytest -q loom-code/tests/test_coding_style_file_opening_edges.py loom-code/tests/test_coding_style_contract.py`
  and the edges file alone on `--python /usr/bin/python3` (3.9.6).
- What came back (HEAD; base in brackets where different):

  | file | 3.9.6 | 3.11.14 |
  |---|---|---|
  | `"""Purpose."""` + NUL byte | not reported [base: crash, ValueError: source code string cannot contain null bytes] | not reported |
  | no docstring + NUL byte | reported [base: crash, same ValueError] | reported |
  | `'Purpose.'` then a syntax error | not reported [base: reported] | not reported [base: reported] |
  | `"Purpose."` then a syntax error | not reported [base: reported] | not reported [base: reported] |
  | shebang + coding line + `'Purpose.'` + syntax error | not reported [base: reported] | not reported [base: reported] |
  | `'''Purpose.'''` + syntax error | not reported | not reported |
  | `''` + syntax error | reported | reported |
  | `"".join(x)` + syntax error | reported | reported |
  | `x = 1` + syntax error | reported | reported |
  | 100000-deep parentheses, no docstring | reported, no crash | reported, no crash |
  | `"Purpose."` + 100000-deep brackets | not reported, no crash | not reported, no crash |

  Tests: 3.11 — 45 passed (first run without PyYAML: 1 failure in the dbt header validator
  test, `PyYAML not found`, a missing dependency in my runner unrelated to this change;
  re-run with `--with pyyaml` passed). 3.9.6 — edges file 17 passed.
- Evidence: the table above; named tests in `loom-code/tests/test_coding_style_file_opening_edges.py`.
  The package suite itself is run by the closing check (finalize-review), which blocks on failure; not run here.

## 5. 檢查程式原有的檢查（記錄改了什麼、重複程式碼、缺少開頭說明）對其他輸入的結果不變。
- How I tried it: listed every tracked `*.py *.ts *.tsx *.mts *.cts *.sh *.bash *.zsh *.swift`
  file plus extensionless tracked files starting with `#!` (751 files). A helper imported
  each checker module and wrote one JSON line `[path, findings]` per file; base and HEAD
  outputs were diffed, under 3.9.6 and 3.11.14. Second pass: an unparseable copy of each
  of the 698 tracked `.py` files (original + `\ndef broken(:\n`) to force the changed
  parse-failure path, same comparison.
- What came back:
  - Tracked files: py3.9 and py3.11 — 108 files with findings under both base and HEAD,
    0 crashes, `diff` empty (identical findings, line numbers and reasons for all 751).
  - Unparseable copies: py3.9 and py3.11 — 82 "missing file-opening" under both base and
    HEAD, 0 crashes, `diff` empty.
  - So there is no difference to explain on real files: the only behaviour changes are the
    ones row 4 targets (NUL crash, single/double-quoted one-line docstring on parse failure),
    and no tracked file hits them.
- Evidence: scratch helper `a5_run.py`, scripts `a5.sh`, `a5_broken.sh`; outputs
  `a5_{base,head}_{39,311}.jsonl`, `a5b_{base,head}_{39,311}.jsonl` (scratch, not committed);
  counts quoted above.
