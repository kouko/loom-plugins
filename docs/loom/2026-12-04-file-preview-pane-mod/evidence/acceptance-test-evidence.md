# File links in replies open a side preview — acceptance test evidence

Tried on 2026-12-05, in a clean copy of the project at 212940b4c.

This file replaces the first run's evidence (at 2fbe2372e, committed in 30bccd0ea). Fix range checked: 30bccd0ea..212940b4c (7ad1b5c13, 0dc42db96, 212940b4c). The fix touched `refs.ts`, `preview.ts`, `diff.ts` and `register.tsx`, so every row was re-tested in full; nothing is carried over.

## Setup

- `<S>` = `/private/tmp/claude-501/s/269534951185/scratchpad` (temporary, removed after the run except logs).
- Clean copy: `git worktree add --detach <S>/at2-wt 212940b4c` → `HEAD is now at 212940b4c`.
- README install (`claude plugin marketplace add …loom-plugins.git` + `claude plugin install file-preview@loom`) pulls GitHub `main`, which does not carry this unmerged change, so the clean copy was loaded with `claude --plugin-dir <S>/at2-wt/file-preview` (Claude Code 2.1.337). The plugin loaded: debug log `hooks module file-preview@inline loaded (worker, environment 1, tier user); events: ui.render` and `plugin.register: file-preview … admitted`.
- `claude plugin validate file-preview` → `✔ Validation passed with warnings`; all 34 warnings are in `tests/*.unit.ts` / `tests/pane.test.tsx` (node types, `.ts` import paths); `hooks/` has none now (first run: 16 in `hooks/diff.ts`).
- Plugin's own tests in the clean copy: `bash file-preview/tests/test-file-preview-unit.sh` → `tests 45 / pass 45 / fail 0`; `claude plugin test file-preview` → `13 pass / 0 fail`. The full package suite was not run here (the closing-review station reports it exit 0 at this HEAD; finalize-review runs it).
- Fixtures, built by `<S>/at2-mkfixture.py`:
  - `<S>/fx2` git repo: `main` (commit `init`) → branch `feat` (commit `branch change`, line 10 of `src/a.ts`); a staged change at line 100 and an unstaged change at line 180 of `src/a.ts` (`git status --short` → `MM src/a.ts`); `src/clean.ts` (200 lines, unchanged); `docs/notes.md` (h1, h2, list, table, fenced ts block, 64 paragraph lines, an h2 at line 81); `docs/gone.md` (deleted during the session); `docs/pic.png` (1×1 PNG); `docs/doc.pdf` (PDF header + bytes 0..255); `docs/huge.txt` (20,000 lines, 1.46 MB).
  - `<S>/fx2-nomain`: git repo whose only branch is `trunk`, `x.ts` with an uncommitted change.
  - `<S>/fx2-nogit/plain.ts`: outside any git repository.
- Live session: `tmux new-session -d -s at2 -x 200 -y 50 -c <S>/fx2 "env CLAUDE_CODE_NO_FLICKER=1 claude --debug-file <S>/at2-debug.log --plugin-dir <S>/at2-wt/file-preview"`; workspace trust accepted. Fullscreen confirmed: tmux `#{alternate_on} #{mouse_any_flag} #{mouse_sgr_flag}` = `1 1 1`.
- Clicks: SGR mouse press + release (`ESC[<0;col;rowM` / `ESC[<0;col;rowm`) via `tmux send-keys -l` (`<S>/at2-click.sh`); wheel-up = button 64. Link coordinates computed from the captured screen (`<S>/at2-find.py`). Each screen after an action saved as `<S>/at2-<name>.txt` and `<S>/at2-<name>-attr.txt` (`capture-pane -e`).
- Prompt (Claude asked to echo verbatim, no tools; `<S>/at2-prompt.txt`): `Markdown link [筆記](docs/notes.md); line ref src/a.ts:150 and range src/a.ts#L10-L12; heading at docs/notes.md:81; backtick `docs/pic.png`; bare path in a sentence: please open docs/doc.pdf now; absolute <S>/fx2/docs/huge.txt:15000; clean file src/clean.ts:5; soon gone docs/gone.md; other repos <S>/fx2-nomain/x.ts and <S>/fx2-nogit/plain.ts; missing ones: docs/missing.md and `src/nope.ts:3`.`
- Engine kit, desktop surface: the unmodified `hooks/`, `types/`, `.claude-plugin/`, `tsconfig.json` copied to `<S>/at2-kit/file-preview` (`diff -r` → identical) plus my harness `tests/at2.test.tsx`, which mounts the reply, presses its links, mounts the pane and presses the view buttons on `desktop` and `terminal`. The kit cannot import `node:fs`, so its engine hooks answer with the real fixture bytes and the real `git` output captured by `<S>/at2-mkkitdata.py` (keyed by the exact argv + cwd the mod sends). Run: `claude plugin test file-preview` → `2 pass / 0 fail`; output `<S>/at2-kit-run.txt`.

## 1. Claude 回覆中以下四種寫法提到、且實際存在的檔案，都會在該則回覆下方出現可點的連結：Markdown 連結、帶行號的路徑（`a.ts:12`、`a.ts#L12-L20`）、反引號標起來的路徑、句子中直接寫的路徑；絕對路徑與相對路徑都適用。
- How I tried it: the live prompt above, fullscreen terminal; the same reply through the kit on `desktop`.
- What came back (live screen, `<S>/at2-screen-reply.txt`):
  ```
  in files: docs/notes.md  src/a.ts:150  docs/notes.md:81  docs/huge.txt:15000  src/clean.ts:5  src/a.ts:10  docs/pic.png  docs/doc.pdf  docs/gone.md
  <S>/fx2-nomain/x.ts  <S>/fx2-nogit/plain.ts
  ```
  Link targets (`capture-pane -e`, OSC 8): `file://<S>/fx2/src/a.ts#L150`, `…/src/a.ts#L10`, `…/docs/notes.md#L81`, `…/docs/huge.txt#L15000`, `…/fx2-nomain/x.ts#L1`, … (11 links). Kit `desktop`: the same 11 labels and hrefs (`at2-kit-run.txt` lines 3-14).
- Forms covered: Markdown link (`notes.md`), `path:line` (`a.ts:150`, `notes.md:81`, `clean.ts:5`), `path#Lx-Ly` (`a.ts:10`), backtick (`pic.png`), bare prose (`doc.pdf`, `gone.md`), absolute inside the session folder (`huge.txt:15000` → labelled relative), absolute outside it (`x.ts`, `plain.ts` → labelled absolute), relative (the rest).
- Observations: labels are now relative to the session folder (first run: always absolute). The range `#L10-L12` is still labelled `:10`. Plan Risk 5 limits (`報告（final）.md` bare, `請看筆記.md` without separator) not re-tried.
- Verdict: works.

## 2. 在終端全螢幕模式下單擊其中一個連結，對話旁邊會出現該檔案的預覽；有行號時預覽停在那一行。
- How I tried it: live single clicks in the fullscreen terminal (200×50), in several orders.
- What came back:
  - First click, `src/a.ts:150`: a pane opened to the right of the conversation (divider `│` at column 111, close mark `✕` at column 199); its first content row is `150 export function f150(): number { return 150 }` (`<S>/at2-click-a150.txt`). Log: `ui.open file-preview file-preview (asked, 200 columns): placed`, `ui.press … settled in 34.3ms`. No rejection.
  - Other file with a line, from another file: `clean.ts:5` after `notes.md:81` → first row `5 export function f5()…` (`at2-click-clean5.txt`); `a.ts:150` after `notes.md` → first row `150 …` (`at2-a150-after-notes.txt`); `notes.md:81` after `clean.ts:5` → heading `第八十行的標題` visible (the file ends 3 lines later, so the view is clamped at the bottom; `at2-n81-after-clean.txt`).
  - **Another line of the file already shown lands on the previous click's line** (reproduced 3 times):
    ```
    click src/a.ts:10   → first row  10 export function f10()…   (at2-a10.txt)
    click src/a.ts:150  → first row  10 export function f10()…   (at2-a150-after-a10.txt)
    click src/a.ts:10   → first row 150 export function f150()…  (at2-a10-after-a150.txt)
    click src/a.ts:150  → first row  10 export function f10()…   (at2-a150-after-a10-b.txt)
    click docs/notes.md, then docs/notes.md:81 → pane stays at the top (筆記標題); line 81 not on screen (at2-n81-after-notes.txt)
    ```
    Log for the last a.ts pair: `ui.scroll Pane file-preview (plugin) by 0 to 150` then `by -140 to 10` — the scroll goes to where the cited block was in the drawing before the new line was drawn. `register.tsx` `openPreview` stores the new preview and calls `$.ui.scroll` right after; when the file is the same, the scroll target key `cited-line` still sits at the old line in the drawn pane.
  - Every link carries a line (`#L1` when none was cited), so a scrolled code view hides the view buttons above the visible area (plan known limit); wheel-up shows them.
- Verdict: partly.

## 3. 在桌面版點擊同樣的連結，也會打開該檔案的預覽；兩者來自同一份 mod。
- How I tried it: the Claude Code desktop app cannot be driven from this environment — no live desktop click was performed. Engine kit with `surface: 'desktop'` (`at2.test.tsx`), same plugin folder, real fixture content and git output.
- What came back (kit, desktop): pressing `docs/notes.md` → `ui.open {"id":"file-preview",…,"closeOnEscape":true}` and the pane draws the three buttons + `Markdown`; `src/a.ts:150` → `Code startLine=1` then `Box key=cited-line` > `Code startLine=150`; diff bases, `沒有改動`, `無法比對：…`, `無法預覽這個檔案類型`, `檔案已截斷`, `檔案已不存在：…` exactly as on `terminal` (`at2-kit-run.txt`). The kit does not paint and does not perform `$.ui.scroll`, so the desktop look and scroll position were not seen.
- Verdict: not verified (no live desktop click; the simulated desktop flow matches the terminal one).

## 4. Markdown 檔的預覽以排版後的樣式呈現（標題、清單、表格、程式碼區塊），不是原始文字。
- How I tried it: live click on `docs/notes.md`; kit `desktop`.
- What came back (live, `at2-click-notes.txt` / `-attr.txt`):
  ```
  │內容  差異：未 commit  差異：branch vs main
  │筆記標題              ← ESC[0;1;3;4m (bold, italic, underline), no "#"
  │第二節                ← ESC[0;1m (bold), no "##"
  │- 項目一
  │┌──────┬──────┐
  ││ 欄 A │ 欄 B │       ← table drawn as a box, no "|---|"
  │└──────┴──────┘
  │const x = 1           ← fenced block without the ``` fences
  ```
  Kit `desktop`: `Markdown text="# 筆記標題…"` — the same element.
- Verdict: works (live terminal; desktop seen only as the same element in the kit).

## 5. 程式碼檔的預覽可切換成左右並排的差異檢視，比對基準可在兩種之間切換：（A）尚未 commit 的改動、（B）目前 branch 相對 main 的改動；沒有差異時清楚顯示「沒有改動」。
- How I tried it: live — opened `src/a.ts:10`, wheel-up to reveal the buttons, pressed `差異：未 commit`, `差異：branch vs main`, `內容`; then `clean.ts`, `x.ts` (no `main`), `plain.ts` (no git). Kit `desktop` the same.
- What came back:
  - Buttons present in every view (live and kit). `內容` returns to the code (`at2-back-content.txt`). Opening another file while in a diff view resets to `內容` (`at2-switch-file.txt`).
  - Base A (live `at2-diffA.txt`, kit lines 27-31): hunks at lines 97-103 and 177-183 — both the staged change (line 100) and the unstaged change (line 180). Kit: left `return 100 }` / right `return 100100 } // staged change`; left `return 180 }` / right `return 180180 } // unstaged change`.
  - Base B (live `at2-diffB.txt`, kit lines 32-38): hunk at line 10 (`return 10 }` / `return 1000 } // branch change`) plus the line 100 and 180 hunks — `git diff <merge-base> -- file` compares main's merge-base with the working copy, as the spec's design decision states.
  - **At the pane's real width the change itself is not visible.** Live at 200 columns the pane is ~89 columns, each half ~44; the rows read
    ```
    │ 100 export function f100(): number { return… 100 export function f100(): number { retur…
    │ 180 export function f180(): number { return… 180 export function f180(): number { retur…
    ```
    The differing tail is cut off, and the changed rows have the same text colour as the unchanged context rows (`-attr`: both `ESC[38;5;231m`; no red/green, no `-`/`+` mark — the `+`/`-` prefix is only added to add-only / remove-only rows, and a changed line is a `replace` row). Short lines (`x.ts`: `export const x = 1` / `export const x = 2 // uncommitted`) fit and are readable, but are also not coloured.
  - No difference: `clean.ts` base A → `沒有改動`; base B → `沒有改動` (live `at2-clean-diffA.txt`, `at2-clean-diffB.txt`; kit lines 41-44).
- Verdict: partly.

## 6. 回覆中提到但不存在的路徑，不會出現連結。
- How I tried it: the same live reply names `docs/missing.md` (bare) and `` `src/nope.ts:3` `` (backtick); then I deleted `docs/gone.md` after the reply.
- What came back: neither missing path is in the row (`grep -c 'missing.md|nope.ts'` over the link targets → 0); log `$.fs.stat (file-preview): <S>/fx2/docs/missing.md failed: ENOENT`. After `gone.md` was deleted and the reply redrew (pane closed), its link left the row (`at2-reopen-check.txt`). Kit `desktop`: the same 11 links, none for the missing paths.
- Verdict: works.

## 7. 不是文字檔的檔案（例如圖片、PDF）點開時，預覽顯示無法預覽的說明，而不是亂碼。
- How I tried it: live clicks on `docs/pic.png` and `docs/doc.pdf`; kit `desktop`.
- What came back: live pane `│無法預覽這個檔案類型` for both (`at2-pic.txt`, `at2-pdf.txt`); kit `desktop` `Text says="無法預覽這個檔案類型"` for both.
- Verdict: works.

## UI flows (spec)
- Link row — success / empty / error: live, as lines 1 and 6. Empty: the second reply (`second reply mentions src/clean.ts only.`) shows `in files: src/clean.ts`; a reply naming no file was not produced live (covered by the shipped kit test `reply-without-files-no-row`, pass). — works.
- Preview pane — Markdown / code with a line / switch view / no difference / non-text: lines 2, 4, 5, 7. — partly (same-file scroll, unreadable diff rows).
- Diff unavailable: `x.ts` in the repo without `main` → base B `無法比對：找不到 main branch` (live `at2-nomain-diffB.txt`); base A shows its diff. `plain.ts` outside git → base A `無法比對：git diff 失敗`, base B `無法比對：找不到 main branch` (live `at2-nogit-diffA.txt`, `-diffB.txt`; kit the same). Never `不是 git repository`: outside a repository `git diff --no-color -U3 HEAD -- <path>` exits 1 with `error: Could not access 'HEAD'` (git falls back to comparing two paths), which `diff.ts` does not recognise; base B checks `git merge-base main HEAD` first (exit 128, `fatal: not a git repository …`) and reports every failure there as no `main`. `內容` returns to the content (`at2-nogit-back.txt`). — partly.
- Very large file: live `huge.txt:15000` → rows `14960 …` to `15000 …` then `檔案已截斷` (`at2-huge.txt`); the window is built mostly from the lines before the cited one, so it ends at line 15000. — works.
- File gone: deleted `docs/gone.md` after the reply, clicked its link → `│檔案已不存在：<S>/fx2/docs/gone.md` (`at2-gone.txt`); kit `desktop` the same. — works.
- Classic terminal: `claude --settings '{"tui":"default","env":{"CLAUDE_CODE_NO_FLICKER":"0"}}' …` (the user's settings force fullscreen) → `#{alternate_on}`=0, mouse tracking off; the link row still appears (`in files: src/clean.ts:5  docs/notes.md`); a click produced no `ui.press` and no pane (`<S>/at3-debug.log`). cmd-click not tried (no real terminal app here). — works.
- In progress (`讀取中…`): live diffs finished in 11-17 ms, the loading line was never on screen; the shipped kit test `each diff base shows its own diff, loading until it arrives` (pass) asserts it. — not verified live.
- Paths: switching file resets to `內容` (above); Esc closed the pane (`at2-after-esc.txt`, no `│` left); the `✕` mark closed it (`at2-closemark2.txt`); a later click reopened it (`at2-reopen2.txt`); a link in the older reply opened `notes.md` after a newer reply existed (`at2-older-reply2.txt`); after editing `clean.ts` line 5 on disk, clicking the old link showed `5 export function f5(): number { return 5 } // edited after reply` (`at2-reread2.txt`; the edit was then reverted). — works.

## Data
- Fixture `git status --short` after the session: `MM src/a.ts`, `?? docs/doc.pdf`, `?? docs/huge.txt`, `?? docs/pic.png` — as before (I deleted and recreated `docs/gone.md` and edited/reverted `clean.ts` myself). `git stash list` empty; `fx2-nomain` still ` M x.ts`.
- Engine calls by the mod in the live log: `$.fs.stat` 140, `$.fs.read` (logged once), `$.process.run` 22 — all `git` (`merge-base main HEAD` and `diff --no-color -U3 …`). No write call.

## Re-run on 2026-12-05, at 212940b4c
- 1: re-tested — live terminal + kit desktop; works (labels now relative).
- 2: re-tested — live terminal; the pane now opens (first run: refused); cited line reached except when the same file is clicked at another line (one click behind). partly.
- 3: re-tested — kit desktop only; the press now opens the pane and every view draws; live desktop not verified.
- 4: re-tested — live terminal + kit desktop; works.
- 5: re-tested — live terminal + kit desktop; buttons present, each base loads its own diff, staged changes counted, `沒有改動` correct; changed rows unreadable at the real pane width. partly.
- 6: re-tested — live terminal + kit desktop; works.
- 7: re-tested — live terminal + kit desktop; works.
