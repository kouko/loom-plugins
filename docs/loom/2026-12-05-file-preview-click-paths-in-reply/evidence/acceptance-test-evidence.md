# File preview opens from paths in replies and tool rows — acceptance test evidence

Tried on 2026-12-05, in a clean copy of the project at d1577a1d8.

## Setup
- Clean copy: `git worktree add --detach <scratch>/at HEAD` (HEAD d1577a1d8).
- `claude plugin validate file-preview` -> "Validation passed with warnings".
- `env -u FORCE_COLOR bash file-preview/tests/test-file-preview-unit.sh` -> tests 70, pass 70, fail 0
  (criterion-level tests only; the full package suite is left to finalize-review:
  `python3 scripts/run_package_tests.py --loom-family`).
- Live session: scratch git repo (`notes.md` with heading/list/table, `src/app.py` 60 lines +
  one uncommitted line, `data.txt` containing a NUL byte, `big.log` 30 MB, `blob.bin`),
  `tmux new-session -x 200 -y 50 "claude --plugin-dir <copy of file-preview>"` (Claude Code
  v2.1.337, dock layout shown). Clicks were sent as SGR mouse sequences
  (`tmux send-keys -l $'\e[<0;X;YM\e[<0;X;Ym'`), screens read with `tmux capture-pane -p [-e]`.
- Prompt 1 reply lines: `[notes](notes.md)`, `src/app.py:5`, `` `notes.md` ``,
  `see src/app.py and also missing/nope.py and blob.bin`.
- OSC 8 links in the captured screen: `file://.../notes.md#L1`, `.../src/app.py#L5`,
  `.../src/app.py#L1`; none for `missing/nope.py` or `blob.bin`.

## 1. 單擊回覆內文裡的檔案路徑（四種寫法）打開 file-preview 預覽，有行號時停在那一行
- Markdown link (5,10): pane opened, row 2 `Content  Diff: uncommitted  Diff: branch vs main`, body rendered notes.md.
- `src/app.py:5` (6,11): pane body starts `5 line 5` (scrolled to line 5).
- backtick `notes.md` (7,12): pane with the three buttons, `Title`.
- bare `src/app.py` (12,13): pane opened at `1 line 1` (buttons scrolled just above; wheel-up shows them).
- Simulated click, not a physical mouse in the user's terminal.

## 2. 單擊工具執行紀錄（讀檔、寫檔、編輯檔案）裡的檔案路徑
- Prompt 2: Write out.md, Edit it. Rows drawn `Write(out.md)` / `Edit(out.md)`, each with a file:// link.
- Click Write row (9,18): pane with three buttons, body `Hello`.
- Click Edit row (7,23) while pane showed big.log: pane switched to out.md `Hello`.
- Read: the host collapsed the Read call into `Read 1 file` with no path printed; nothing to click.
  The hook passes expanded rows to the engine (`register.tsx:166`), so an expanded Read row keeps the built-in behaviour.

## 3. 點 Markdown 檔，預覽是排版後的樣子
- notes.md pane: `Title` (no `#`), `- item one`, table drawn with box borders `┌─────┬─────┐ │ a │ b │`.
- Lists show `- ` bullets as the engine's Markdown draws them.

## 4. 回覆內文與工具執行紀錄的字面不變；沒有網址、沒有 `in files:` 列
- `grep -c 'in files'` on captured screens -> 0.
- Reply lines read `1. notes`, `2. src/app.py:5`, `3. notes.md`, `4. see src/app.py and also ...`; no URL text after any label in tmux.
- Visual difference: the reply's leading dot is not drawn on redrawn replies and rows (known limit).
- herdr / FORCE_HYPERLINK=1 not tried.

## 5. 按鈕與提示文字都是英文
- Buttons seen: `Content`, `Diff: uncommitted`, `Diff: branch vs main`; notices seen: `Cannot preview this file type`,
  `Cannot preview: file too large or unreadable`.
- CJK grep over `register.tsx`, `preview.ts`, `diff.ts` string literals: none; diff reasons in `diff.ts:31-74` are English.

## 6. 原有行為不退步
- `missing/nope.py`: no link emitted; click (36,13) opened nothing.
- `data.txt` (NUL byte) click (9,27): `Cannot preview this file type`.
- `big.log` (30 MB) click (21,27): `Cannot preview: file too large or unreadable`.
- `Diff: uncommitted` on src/app.py: side-by-side, row `61 +changed`; `Diff: branch vs main`: rendered rows, no error.
- Note: `blob.bin` is not linked at all (unknown extension, `refs.ts:21-48`) — same rule as before, not tried further.

## 7. 預覽面板寬度是允許的最寬（終端寬度 45%）；拖拉過的寬度優先
- Terminal 200 columns; pane divider at column 143 (0-based) -> pane about 56 columns = 28%.
- Measurement probe in the scratch copy only (not the change): `PANE_COLUMNS` 10000 -> 90 -> 30, `/reload-plugins`
  ("file-preview: reloaded"), reopen: divider stayed at 143 each time. The requested width had no visible effect here.
- No width was dragged in this session; whether the host keeps an earlier stored width for this account is unknown.
- Drag-to-resize not tried.

## Re-run on 2026-12-05, at c8f2f214d
- Fix range d1577a1d8..c8f2f214d touches only intent, spec and the earlier report/evidence; no plugin file changed.
- Setup check in a fresh clean copy at c8f2f214d: `claude plugin validate file-preview` -> passed with warnings; unit script -> pass 70, fail 0.
- 2: re-tested under the new wording. Write and Edit rows: carried from the first run's clicks on the same code (both opened the 3-button pane).
  Standalone Read row: live session (`claude --plugin-dir <clean copy>` in tmux, 200x50), prompt "Call the Read tool once on src/app.py with offset 3 and limit 2" -> normal view shows only `Read 1 file`, no path.
  ctrl+o detailed transcript shows `⏺ Read(/.../proj/src/app.py · lines 3-4)` with a file:// link, drawn by the engine (dot and "· lines" suffix present; the hook passes expanded rows, `register.tsx:166`).
  Click on that path (20,9) -> no pane opened, screen unchanged. Engine test kit not tried for a mounted Read row.
  Result: no standalone Read row with a path could be produced in the normal view.
- 1, 3, 4, 5, 6: carried over — no plugin code changed in the fix range.
- 7: carried over — no code change; user chose to leave it ("先不管了"), stays not verified.

## Re-run on 2026-12-05, at 8140a4454
- Branch rebased onto origin/main 88cbeed23; `git diff c8f2f214d 8140a4454 -- file-preview/` is empty (plugin code and tests byte-identical).
- Clean copy at 8140a4454: `claude plugin validate file-preview` -> passed with warnings; unit script -> pass 70, fail 0;
  `claude plugin test file-preview` (engine kit, `file-preview/tests/local/pane.test.tsx`) -> 27 pass, 0 fail.
- 1-7: carried over — live-click results from d1577a1d8/c8f2f214d kept because the file-preview/ diff is empty; verdicts unchanged (2 partly, 7 not verified, rest works).
