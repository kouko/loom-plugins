# File links in replies open a side preview — acceptance test evidence

Tried on 2026-12-05, in a clean copy of the project at 6d65bbf9a.

The latest run (at 6d65bbf9a) re-tested four cases and carried the rest over; see the section "Re-run on 2026-12-05, at 6d65bbf9a" at the end. The sections below are the full run at 139b06aa0, and where they describe the >4 MiB file or the binary-diff wording, the later section supersedes them.

The full run at 139b06aa0 replaces the third run's evidence (at fbc4c95a2). Fix range checked: fbc4c95a2..139b06aa0 — product commits 14e34a63d (`hooks/diff.ts`: `-c core.fsmonitor=false`, `--no-ext-diff`, `--no-textconv`; untracked → `檔案尚未加入 git`; `Binary files … differ` → `無法比對二進位檔`), 443498d9f (`hooks/refs.ts`: Unicode path characters in line refs, CJK-glued ASCII retry, `stripWrappers`, one shared dedupe key), 139b06aa0 (`hooks/register.tsx`: stale read dropped, preview stored with its path, `讀取中…` until this path's read lands, per-segment `encodeURIComponent` hrefs); eeed06182 docs only; the rest are tests, types and evidence. `register.tsx` builds every link's href and draws every pane view, `refs.ts` decides every link, so every row was re-tested in full; nothing is carried over.

## Setup

- `<S>` = `/private/tmp/claude-501/s/269534951185/scratchpad` (temporary; the worktree was removed after the run, logs and screens kept).
- Clean copy: `git worktree add --detach <S>/at5-wt 139b06aa027255a2ad15a069a5d8bf6b867b059e` → `HEAD is now at 139b06aa0`; `git status --short` empty.
- README install pulls GitHub `main`, which does not carry this unmerged change, so the clean copy was loaded with `claude --plugin-dir <S>/at5-wt/file-preview` (Claude Code 2.1.337; README requires 2.1.336+). Debug log: `hooks module file-preview@inline loaded (worker, environment 1, tier user); events: ui.render`, `plugin.register: file-preview … admitted`.
- `claude plugin validate file-preview` → `✔ Validation passed with warnings`; every warning is a type-check note on a file under `tests/` or a manifest note (`<S>/at5-validate.txt`).
- Only the plugin's own tests, in the clean copy: `bash file-preview/tests/test-file-preview-unit.sh` → `tests 57 / pass 57 / fail 0`; `bash file-preview/tests/local/test-file-preview-engine.sh` → `18 pass / 0 fail` (`<S>/at5-engine.txt`). The full package suite was not run here; the command is `env -u FORCE_COLOR -u CLAUDE_CODE_SESSION_ID uv run --isolated --with-requirements requirements-package-tests.lock python scripts/run_package_tests.py --loom-family -q`, which finalize-review executes.
- Fixtures, built by `<S>/at5-mkfixture.py` (the at4 builder, fx4 → fx5, plus):
  - `<S>/fx5` as before (`main` → `feat` with a branch change at `src/a.ts:10`, staged change at 100, unstaged at 180, `src/long.ts` line 20 changed, `docs/notes.md`, `docs/gone.md`, `docs/pic.png`, `docs/doc.pdf`, `docs/huge.txt` 20,000 lines), and new: committed `README.md`, `docs/筆記.md` (30 lines, one paragraph), `筆記.md` (10 lines), `src/we#ird.ts`, `src/q?x.ts`; committed `docs/logo.bin` (NUL bytes) then changed; untracked `src/new.ts`; `docs/big.txt` (156,000,000 bytes); later `docs/big4.txt` (4,042,000 bytes).
  - In `fx5`'s repo config: `diff.external = <S>/at5-extdiff.sh` (appends to `<S>/at5-extdiff-ran.txt` and prints `EXTERNAL-DIFF-OUTPUT`) and `core.fsmonitor = <S>/at5-fsmonitor.sh` (appends to `<S>/at5-fsmonitor-ran.txt`). Sanity: a plain `git diff HEAD -- src/a.ts` in `fx5` printed only `EXTERNAL-DIFF-OUTPUT` and wrote both markers; markers deleted before the session.
  - `<S>/fx5-nomain` (only `trunk`, `x.ts` uncommitted change), `<S>/fx5-orphan` (HEAD on orphan `lonely`, `y.ts`), `<S>/fx5-nogit/plain.ts`.
- Live session: `tmux new-session -d -s at5 -x 200 -y 50 -c <S>/fx5 "env CLAUDE_CODE_NO_FLICKER=1 claude --debug-file <S>/at5-debug.log --plugin-dir <S>/at5-wt/file-preview"`; workspace trust accepted; tmux `#{alternate_on} #{mouse_any_flag} #{mouse_sgr_flag}` = `1 1 1`.
- Clicks: SGR mouse press + release via `tmux send-keys -l` (`<S>/at5-click.sh`; wheel-up 64, wheel-down 65); link/button coordinates from the captured screen (`<S>/at5-press.sh`, `<S>/at5-pressbtn.sh`, `<S>/at5-pressn.py` for an older reply's row). Quick-press and loading timing: `<S>/at5-race.py`, `<S>/at5-loading.py` (poll the screen every 0.1 s / 0.03 s). Screens saved as `<S>/at5-<name>.txt` and `-attr.txt`.
- Prompts (Claude asked to echo verbatim, no tools): `<S>/at5-prompt1.txt` (link forms), `<S>/at5-prompt2.txt` (diff and pane targets), a third reply `slow docs/big4.txt then fast src/clean.ts:5 and code src/a.ts:150.`, and prompt 2 again.
- Engine kit, desktop surface: `<S>/at5-mkkit.py` copies the unmodified `hooks/`, `types/`, `.claude-plugin/`, `tsconfig.json` from the clean copy (`diff -r` on `hooks/` → exit 0) and derives `tests/at5.test.tsx` from the at4 harness (fx4 → fx5; reply adds the wrapper, CJK, `#`/`?`, untracked and binary cases). Its engine hooks answer with real fixture bytes and real `git` output keyed by exact argv, now the `-c core.fsmonitor=false … --no-ext-diff --no-textconv` diff and the `ls-files --error-unmatch` probe; 0 `NOT CAPTURED` calls. Run: `claude plugin test file-preview` → `2 pass / 0 fail` (`<S>/at5-kit-run.txt`). Desktop and terminal sections are identical apart from the surface name (`diff` of the two 117-line sections → identical).

## 1. Claude 回覆中以下四種寫法提到、且實際存在的檔案，都會在該則回覆下方出現可點的連結：Markdown 連結、帶行號的路徑（`a.ts:12`、`a.ts#L12-L20`）、反引號標起來的路徑、句子中直接寫的路徑；絕對路徑與相對路徑都適用。
- How I tried it: prompt 1 in the live fullscreen terminal; the kit reply on `desktop`.
- What came back (live, `<S>/at5-screen-reply1.txt`):
  ```
  in files: docs/notes.md  src/a.ts:150  docs/notes.md:81  docs/筆記.md:12  src/clean.ts:5  docs/huge.txt:15000  src/a.ts:10-12  筆記.md:3  src/we#ird.ts  src/q?x.ts  docs/pic.png  src/a.ts  README.md
  src/clean.ts  docs/doc.pdf
  ```
  15 OSC 8 targets (`capture-pane -e`), among them `…/fx5/docs/%E7%AD%86%E8%A8%98.md#L12`, `…/fx5/%E7%AD%86%E8%A8%98.md#L3`, `…/src/we%23ird.ts#L1`, `…/src/q%3Fx.ts#L1`, `…/src/a.ts#L1` (from `(see src/a.ts)`), `…/README.md#L1` (from `**README.md**`), `…/src/clean.ts#L1` (from `"src/clean.ts"`), `…/src/clean.ts#L5` (from `請看src/clean.ts:5 好嗎`), `…/docs/huge.txt#L15000` (absolute).
  - Dedupe: `[筆記](docs/notes.md)` and `` `docs/notes.md` `` → one `docs/notes.md` link.
  - Second reply (`<S>/at5-screen-reply2.txt`): `src/long.ts:20  src/clean.ts:5  src/a.ts:10  docs/logo.bin  docs/gone.md  src/new.ts  docs/big.txt` plus the three absolute paths outside the session folder, labelled absolute.
  - Kit `desktop`: 20 links (the per-reply cap), the same labels and hrefs.
- Verdict: works.

## 2. 在終端全螢幕模式下單擊其中一個連結，對話旁邊會出現該檔案的預覽；有行號時預覽停在那一行。
- How I tried it: live single clicks, 200×50.
- What came back (first content row right of the divider):
  ```
  src/we#ird.ts   → 1 export const weird = "hash in name"            (at5-weird.txt; pane opened, ✕ at column 199)
  src/q?x.ts      → 1 export const qx = "question mark in name"      (at5-qx.txt)
  docs/筆記.md:12 → 第 1 行的內容 … 第 12 行的內容 on pane row 14     (at5-cjk12.txt; one 30-line paragraph, so the view starts at its first line)
  筆記.md:3       → 根目錄筆記第 1 行 … (10-line paragraph, line 3 on screen) (at5-cjk3.txt)
  README.md       → fixture readme (rendered)                         (at5-readme.txt)
  src/a.ts:150    → 150 export function f150()…                       (at5-a150.txt)
  src/clean.ts:5  → 5 export function f5()…                           (at5-clean5.txt)
  src/a.ts:10-12  → 10 export function f10()… // branch change        (at5-a10.txt)
  ```
- Two quick presses (`<S>/at5-race.py`; `docs/big4.txt` alone takes 0.61 s to show):
  ```
  big4.txt, then src/clean.ts:5 after 0.08 s → pane (empty) … 0.70 s: 5 export function f5()…   (at5-race1.txt)
  big4.txt, then src/a.ts:150 after 0.25 s  → 0.87 s: 150 export function f150()…              (at5-race-0.2.txt)
  big4.txt, then src/a.ts:150 after 0.44 s  → 1.08 s: 150 export function f150()…              (at5-race-0.4.txt)
  ```
  The pane never drew a `big4` row in any of the three runs (polled every 0.1 s for 12 s).
- Verdict: works.

## 3. 在桌面版點擊同樣的連結，也會打開該檔案的預覽；兩者來自同一份 mod。
- How I tried it: the Claude Code desktop app cannot be driven from this environment — no live desktop click was performed. Engine kit with `surface: 'desktop'`, the same plugin code copied from the clean copy, real fixture content and git output.
- What came back (kit, desktop): `docs/notes.md` → `ui.open {"id":"file-preview",…,"closeOnEscape":true}`, three buttons + `Markdown`; `src/a.ts:150` → `Box key=cited-line:…a.ts#L150` > `Code startLine=150`; `src/we#ird.ts`, `src/q?x.ts`, `docs/筆記.md:12`, `筆記.md:3` each open with their own `cited-line` key; base A/B hunks for `a.ts`, `long.ts`, `x.ts` with `bg=diffRemoved` / `bg=diffAdded`; `沒有改動`; `無法比對：檔案尚未加入 git` (new.ts), `無法比對：無法比對二進位檔` (logo.bin), the three other `無法比對：…` reasons; `無法預覽這個檔案類型`; `檔案已截斷`; `檔案已不存在：…` — identical to `terminal`. The kit does not paint and does not scroll, so the desktop look and scroll position were not seen.
- Verdict: not verified (no live desktop click; the simulated desktop flow matches the terminal one).

## 4. Markdown 檔的預覽以排版後的樣式呈現（標題、清單、表格、程式碼區塊），不是原始文字。
- How I tried it: live click on `docs/notes.md` from the first (older) reply's row.
- What came back (`at5-notes.txt` / `-attr.txt`): `筆記標題` and `第二節` with no `#`; `- 項目一` / `- 項目二`; table as a box `┌──────┬──────┐ │ 欄 A │ 欄 B │ ├──…`; `const x = 1` with no ``` fences. `docs/notes.md:81` → `第八十行的標題` on pane row 41 (the file ends 3 lines later, so the view stops at the bottom; `at5-n81.txt`). Kit `desktop`: the same `Markdown` element.
- Verdict: works (live terminal; desktop seen only as the same element in the kit).

## 5. 程式碼檔的預覽可切換成左右並排的差異檢視，比對基準可在兩種之間切換：（A）尚未 commit 的改動、（B）目前 branch 相對 main 的改動；沒有差異時清楚顯示「沒有改動」。
- How I tried it: live, in `fx5` whose repo config sets `diff.external` and `core.fsmonitor` to marker scripts; buttons pressed after wheel-up where the cited line had scrolled them away.
- What came back:
  - `src/a.ts` base A (`at5-a-diffA.txt`): hunks 97-103 and 177-183, `100 -… return 100 }` / `100 +… return 100100 } // staged change`, `180 -…` / `180 +… // unstaged change`. Base B (`at5-a-diffB.txt`): `10 -… return 10 }` / `10 +… return 1000 } // branch change` plus the 100 and 180 hunks. `EXTERNAL-DIFF-OUTPUT` appears on no screen (`grep -c` → 0 in both); `<S>/at5-extdiff-ran.txt` was never created during the whole session (checked after a.ts, after new.ts/logo.bin/clean.ts, and at the end).
  - `src/long.ts:20` base A and B (`at5-long-diffA.txt`, `-diffB.txt`): line 20 wraps over four rows each side, ending `// tail -marker-20` / `// CHAN GED-TAIL-20 新的結尾`; 4 rows with background `48;5;95` and 4 with `48;5;65`.
  - `src/new.ts` (untracked): content `1 export const fresh = 1 // never added to git`; base A and B `無法比對：檔案尚未加入 git` (`at5-new-diffA.txt`, `-diffB.txt`).
  - `docs/logo.bin` (tracked, changed, binary): content `無法預覽這個檔案類型`; base A and B `無法比對：無法比對二進位檔` (`at5-logo-diffA.txt`, `-diffB.txt`).
  - No difference: `src/clean.ts` base A and B → `沒有改動` (`at5-clean-diffA.txt`, `-diffB.txt`).
  - fsmonitor: not attributable live — the user's status line runs `git status` in `fx5`, which itself ran the fsmonitor script (28 entries before any diff was pressed). The kit's argv log shows every diff and `ls-files` call carrying `-c core.fsmonitor=false`.
- Verdict: works.

## 6. 回覆中提到但不存在的路徑，不會出現連結。
- How I tried it: prompt 1 names `docs/missing.md` (bare) and `` `src/nope.ts:3` `` (backtick).
- What came back: neither in the row; log `$.fs.stat (file-preview): <S>/fx5/docs/missing.md failed: ENOENT` and ``…/fx5/`src/nope.ts:3` failed: ENOENT``. Kit `desktop`: no link for either.
- Verdict: works.

## 7. 不是文字檔的檔案（例如圖片、PDF）點開時，預覽顯示無法預覽的說明，而不是亂碼。
- How I tried it: live clicks on `docs/pic.png` and `docs/doc.pdf` in the older reply's row; kit `desktop`.
- What came back: `│無法預覽這個檔案類型` for both (`at5-pic.txt`, `at5-pdf.txt`); kit the same.
- Verdict: works.

## UI flows (spec)
- Link row — success / error as lines 1 and 6. Empty: a fresh session on the same clean copy, reply `this reply (names) no "file" at all, see notes.` → no `in files:` row (`grep -c` → 0; log `<S>/at5e-debug.log`). — works.
- Preview pane — Markdown / code with a line / switch view / no difference / non-text: lines 2, 4, 5, 7. — works.
- Diff unavailable (live; kit the same): `x.ts` base A `1 -export const x = 1` / `1 +export const x = 2 // uncommitted`, base B `無法比對：找不到 main branch`; `y.ts` base A `沒有改動`, base B `無法比對：無法找到 main 與目前 HEAD 的共同祖先`; `plain.ts` base A and B `無法比對：不是 git repository` (`at5-nomain-diff*.txt`, `at5-orphan-diff*.txt`, `at5-nogit-diff*.txt`). — works.
- Very large file:
  - `huge.txt:15000` (1,460,000 bytes) → first row `15000 line 015000 …`; wheel to the ends: window `14384` … `15615`, then `檔案已截斷` (`at5-huge.txt`). — as specified.
  - `docs/big.txt` (156,000,000 bytes) → `│檔案已不存在：<S>/fx5/docs/big.txt` (`at5-big-alone.txt`); log `$.fs.read (file-preview): <S>/fx5/docs/big.txt refused: the file is over the 4194304-byte limit`. The file exists. `docs/big4.txt` (4,042,000 bytes) opens normally. The host refuses reads over 4 MiB and `loadPreview` reports any failed read as `missing` (`file-preview/hooks/preview.ts`, unchanged in this fix range apart from a comment, so present at fbc4c95a2 as well). — partly.
- File gone: moved `docs/gone.md` away, clicked its link → `│檔案已不存在：<S>/fx5/docs/gone.md` (`at5-gone.txt`); restored. Kit the same. — works.
- Classic terminal: `claude --settings '{"tui":"default","env":{"CLAUDE_CODE_NO_FLICKER":"0"}}' …` → tmux `0 0 0`; reply row `in files: docs/筆記.md:12  src/we#ird.ts  src/clean.ts`; a click on it: no `✕`, `<S>/at5c-debug.log` has 0 `ui.press` / `ui.open` lines. cmd-click not tried (no real terminal app here). — works.
- In progress: `<S>/at5-loading.py` on `docs/big4.txt` → `0.57s ✕ / 內容 差異：未 commit 差異：branch vs main / 讀取中…`, `0.61s` first content rows. The spec row is about a slow diff; live diffs finished at once and `讀取中…` was never seen for a diff. The plugin's engine test `each diff base shows its own diff, loading until it arrives` (in the 18 passing) asserts it. — not verified live for a diff.
- Paths: Esc closed the pane (no `✕` after Esc); a click on `src/clean.ts:5` reopened it (`at5-reopen.txt`); the `✕` at column 199, row 1 closed it (`at5-closemark.txt`); with the pane open on `new.ts` base B, pressing `docs/logo.bin` showed its content view (`at5-logo-content.txt`), i.e. reset to `內容`; after editing `clean.ts` line 5 on disk, the oldest reply's `src/clean.ts:5` showed `5 export function f5(): number { return 5 } // edited after reply` (`at5-reread.txt`; reverted). — works.

## Data
- Fixture state after the session: `fx5` ` M docs/logo.bin`, `MM src/a.ts`, ` M src/long.ts`, `?? docs/big4.txt docs/doc.pdf docs/huge.txt docs/pic.png src/new.ts` — as built (I removed `docs/big.txt` myself after the run, moved/restored `docs/gone.md`, edited/reverted `clean.ts`); `fx5-nomain` ` M x.ts`; `fx5-orphan` clean; `git stash list` empty in all three.
- Engine calls by the mod in `<S>/at5-debug.log`: `$.fs.stat` 876 lines, `$.fs.read` 2 logged, `$.process.run` 92 lines (start + exit per `git` run), `ui.open` 30; no `fs.write` / `unlink` / `mkdir` / `rename`. Argv the mod sends (kit log): `rev-parse --is-inside-work-tree`, `rev-parse --verify --quiet main`, `merge-base main HEAD`, `-c core.fsmonitor=false diff --no-color --no-ext-diff --no-textconv -U3 <base> -- <file>`, `-c core.fsmonitor=false ls-files --error-unmatch -- <file>`. The external diff script never ran.

## Re-run on 2026-12-05, at 139b06aa0
- 1: re-tested — live terminal + kit desktop; wrappers, CJK line refs, CJK-glued ref, `#`/`?` names all linked; Markdown-link + backtick of one file → one link; works.
- 2: re-tested — live terminal; every new link form opens; quick second press shows only the second file in three runs; works.
- 3: re-tested — kit desktop only, current code incl. new cases; live desktop not verified.
- 4: re-tested — live terminal + kit desktop; works.
- 5: re-tested — live terminal with `diff.external` set + kit desktop; correct hunks, external tool never ran, untracked and binary messages; works.
- 6: re-tested — live terminal + kit desktop; works.
- 7: re-tested — live terminal + kit desktop; works.
- UI flows: all re-tested live (plus kit). New finding: a text file over 4 MiB says `檔案已不存在` (very-large-file row → partly). `讀取中…` now seen live for a slow file read, still not for a diff.

## Re-run on 2026-12-05, at 6d65bbf9a
Fix range checked: 139b06aa0..6d65bbf9a — `hooks/preview.ts` (a failed read now asks an `exists` callback: still a file → new kind `unreadable`, else `missing`), `hooks/register.tsx` (passes `$.fs.stat`-based `exists`; draws `unreadable` as `無法預覽：檔案太大或無法讀取`), `hooks/diff.ts` (binary reason text `無法比對二進位檔` → `二進位檔`), `types/index.d.ts`, tests. Nothing else in the product changed: link extraction, hrefs, successful reads, rendering, scroll, the diff argv and all other diff results are untouched.

- Setup: `git worktree add --detach <S>/at6-wt 6d65bbf9a5efa6a710cbe78c13cb14afb2aab2a0` → `HEAD is now at 6d65bbf9a`, `git status --short` empty. Plugin's own tests in the clean copy: unit `pass 59 / fail 0`, local engine `19 pass / 0 fail`. Recreated `<S>/fx5/docs/big.txt` at 6,240,000 bytes (60,000 lines). Live session as before: `env CLAUDE_CODE_NO_FLICKER=1 claude --debug-file <S>/at6-debug.log --plugin-dir <S>/at6-wt/file-preview`, tmux `1 1 1`, `file-preview … admitted`. Reply: `big docs/big.txt; gone docs/gone.md; binary `docs/logo.bin`; huge <S>/fx5/docs/huge.txt:15000.` → row `in files: docs/huge.txt:15000  docs/logo.bin  docs/big.txt  docs/gone.md`. Afterwards the worktree and tmux session were removed and `big.txt` deleted.
- UI very large file: re-tested — `docs/big.txt` → `│無法預覽：檔案太大或無法讀取` (`<S>/at5-r6-big.txt`); log `$.fs.read (file-preview): <S>/fx5/docs/big.txt refused: the file is over the 4194304-byte limit`. `huge.txt:15000` → first row `15000 line 015000 …` (`<S>/at5-r6-huge.txt`); wheel up → `14384 …`; wheel down → `15615 …` then `檔案已截斷`. Works.
- UI file gone: re-tested — moved `docs/gone.md` away after the reply, clicked its link → `│檔案已不存在：<S>/fx5/docs/gone.md` (`<S>/at5-r6-gone.txt`); moved back, `ls` confirms it. Works.
- 5: carried over — only the binary reason string changed; checked live: `docs/logo.bin` content `無法預覽這個檔案類型`, base A and base B `│無法比對：二進位檔` (`<S>/at5-r6-logo-diffA.txt`, `-diffB.txt`). Every other diff result uses code the fix did not touch.
- 1, 6, link row: carried over — `refs.ts` and the link-row code are unchanged in the fix range.
- 2, 4, pane paths, classic terminal, in progress: carried over — successful reads, scrolling, Markdown rendering, open/close and press handling are unchanged; the new branch runs only when `$.fs.read` throws.
- 3: carried over — same code on both surfaces; the kit was not re-run; live desktop still not verified.
- 7: carried over — the `binary` detection path (a read that succeeds and contains NUL) is unchanged; seen again live on `logo.bin`.
- Diff unavailable: carried over — those reason strings and branches are unchanged.
- Known limit (report correction at 30eff615b; no product file changed since 6d65bbf9a, `git diff --stat 6d65bbf9a..HEAD -- file-preview` empty): `findFileRefs` from HEAD's `file-preview/hooks/refs.ts`, run under `node --experimental-strip-types` (`<S>/cjkchk/check.ts`) with `/w/筆記.md` and `/w/src/a.ts` reported as existing and cwd `/w`: `"請看筆記.md" -> []`, `"請看筆記.md:3" -> []`, `"請看 筆記.md" -> [{"path":"/w/筆記.md"}]`, `"請看 筆記.md:3" -> [{… "line":3}]`, `"請看src/a.ts:12" -> [{"path":"/w/src/a.ts","line":12,"end":12}]`. A CJK file name glued to preceding CJK text gets no link; the report's Acceptance 1 row and the known-unsupported line say so.
