# File links in replies open a side preview — acceptance test evidence

Tried on 2026-12-05, in a clean copy of the project at fbc4c95a2.

This file replaces the second run's evidence (at 212940b4c). Fix range checked: 212940b4c..fbc4c95a2 — product commits 32636c229 (`diff.ts`: not-a-repo / missing-main / no-common-ancestor reasons), b432c8652 (`register.tsx`: per-file-and-line scroll key, range label `:10-12`, wrapped and coloured diff rows; `preview.ts`: large-file window centred on the cited line), test commits 757009ad5, b229e1137, e03fa345e; the rest are trunk merges, README and evidence housekeeping. `register.tsx` draws the link row, the pane content and the diff, so every row was re-tested in full; nothing is carried over.

## Setup

- `<S>` = `/private/tmp/claude-501/s/269534951185/scratchpad` (temporary; the worktree was removed after the run, logs and screens kept).
- Clean copy: `git worktree add --detach <S>/at4-wt fbc4c95a2` → `HEAD is now at fbc4c95a2`; `git status --short` empty.
- README install (`claude plugin marketplace add …loom-plugins.git` + `claude plugin install file-preview@loom`) pulls GitHub `main`, which does not carry this unmerged change, so the clean copy was loaded with `claude --plugin-dir <S>/at4-wt/file-preview` (Claude Code 2.1.337, README requires 2.1.336+). Debug log: `hooks module file-preview@inline loaded (worker, environment 1, tier user); events: ui.render`, `plugin.register: file-preview … admitted`.
- `claude plugin validate file-preview` → `✔ Validation passed with warnings`; no warning names a file under `hooks/` (`<S>/at4-validate.txt`).
- Only the plugin's own tests, in the clean copy: `bash file-preview/tests/test-file-preview-unit.sh` → `tests 51 / pass 51 / fail 0`; `bash file-preview/tests/local/test-file-preview-engine.sh` → `16 pass / 0 fail`. The full package suite was not run here; the command is `env -u FORCE_COLOR -u CLAUDE_CODE_SESSION_ID uv run --isolated --with-requirements requirements-package-tests.lock python scripts/run_package_tests.py --loom-family -q`, which finalize-review executes.
- Fixtures, built by `<S>/at4-mkfixture.py`:
  - `<S>/fx4` git repo: `main` (commit `init`) → branch `feat` (commit `branch change`, line 10 of `src/a.ts`); a staged change at line 100 and an unstaged change at line 180 of `src/a.ts` (`MM src/a.ts`); `src/long.ts` (40 lines of ~70 full-width characters each, line 20 changed at its tail, unstaged); `src/clean.ts` (unchanged); `docs/notes.md` (h1, h2, list, table, fenced ts block, an h2 at line 81, 84 lines); `docs/gone.md`; `docs/pic.png`; `docs/doc.pdf`; `docs/huge.txt` (20,000 lines).
  - `<S>/fx4-nomain`: only branch `trunk`, `x.ts` with an uncommitted change.
  - `<S>/fx4-orphan`: has `main`, HEAD on an orphan branch `lonely` with no history in common with `main`, file `y.ts` (new case for the new reason).
  - `<S>/fx4-nogit/plain.ts`: outside any git repository (`git rev-parse --is-inside-work-tree` → 128).
- Live session: `tmux new-session -d -s at4 -x 200 -y 50 -c <S>/fx4 "env CLAUDE_CODE_NO_FLICKER=1 claude --debug-file <S>/at4-debug.log --plugin-dir <S>/at4-wt/file-preview"`; workspace trust accepted. Fullscreen confirmed: tmux `#{alternate_on} #{mouse_any_flag} #{mouse_sgr_flag}` = `1 1 1`.
- Clicks: SGR mouse press + release via `tmux send-keys -l` (`<S>/at4-click.sh`); wheel-up = button 64, wheel-down = 65. Link and button coordinates computed from the captured screen (`<S>/at4-press.sh`, `<S>/at4-pressbtn.sh`). Each screen saved as `<S>/at4-<name>.txt` and `<S>/at4-<name>-attr.txt`.
- Prompt (Claude asked to echo verbatim, no tools; `<S>/at4-prompt.txt`): Markdown link `[筆記](docs/notes.md)`, `src/a.ts:150`, `src/a.ts#L10-L12`, `docs/notes.md:81`, backtick `` `docs/pic.png` ``, bare `docs/doc.pdf`, absolute `<S>/fx4/docs/huge.txt:15000`, `src/clean.ts:5`, `src/long.ts:20`, `docs/gone.md`, absolute `<S>/fx4-nomain/x.ts`, `<S>/fx4-orphan/y.ts`, `<S>/fx4-nogit/plain.ts`; missing `docs/missing.md`, `` `src/nope.ts:3` ``.
- Engine kit, desktop surface: `<S>/at4-mkkit.py` copies the unmodified `hooks/`, `types/`, `.claude-plugin/`, `tsconfig.json` from the clean copy (`diff -r` on `hooks/` → exit 0) and derives `tests/at4.test.tsx` from the earlier harness (fx2 → fx4, plus `long.ts` and the orphan repo, plus background-colour output). The kit cannot import `node:fs`, so its engine hooks answer with the real fixture bytes and the real `git` output, keyed by exact argv + cwd, now including `rev-parse --is-inside-work-tree` and `rev-parse --verify --quiet main`. Run: `claude plugin test file-preview` → `2 pass / 0 fail`; output `<S>/at4-kit-run.txt`. Desktop and terminal sections are identical apart from one runner header line.

## 1. Claude 回覆中以下四種寫法提到、且實際存在的檔案，都會在該則回覆下方出現可點的連結：Markdown 連結、帶行號的路徑（`a.ts:12`、`a.ts#L12-L20`）、反引號標起來的路徑、句子中直接寫的路徑；絕對路徑與相對路徑都適用。
- How I tried it: the live prompt above, fullscreen terminal; the same reply through the kit on `desktop`.
- What came back (live, `<S>/at4-screen-reply.txt`):
  ```
  in files: docs/notes.md  src/a.ts:150  docs/notes.md:81  docs/huge.txt:15000  src/clean.ts:5  src/long.ts:20  src/a.ts:10-12  docs/pic.png  docs/doc.pdf  docs/gone.md
  <S>/fx4-nomain/x.ts  <S>/fx4-orphan/y.ts
  <S>/fx4-nogit/plain.ts
  ```
  13 OSC 8 link targets (`capture-pane -e`): `file://<S>/fx4/src/a.ts#L150`, `…/src/a.ts#L10`, `…/docs/notes.md#L81`, `…/docs/huge.txt#L15000`, `…/fx4-orphan/y.ts#L1`, …; `grep -c 'missing.md|nope.ts'` over the targets → 0. Kit `desktop`: the same 13 labels and hrefs (`at4-kit-run.txt` lines 3-16).
- Forms covered: Markdown link, `path:line`, `path#Lx-Ly` (now labelled `src/a.ts:10-12`; second run: `:10`), backtick, bare prose, absolute inside the session folder (labelled relative), absolute outside it (labelled absolute), relative.
- Verdict: works.

## 2. 在終端全螢幕模式下單擊其中一個連結，對話旁邊會出現該檔案的預覽；有行號時預覽停在那一行。
- How I tried it: live single clicks in the fullscreen terminal (200×50), with the same-file order that failed in the second run.
- What came back (first content row of the pane, right of the divider at column 111):
  ```
  click src/a.ts:10-12          →  10 export function f10()…    (at4-a10.txt; pane opened, ✕ at column 199)
  click src/a.ts:150 (same file) → 150 export function f150()…  (at4-a150-after-a10.txt)
  click src/a.ts:10-12           →  10 export function f10()…   (at4-a10-after-a150.txt)
  click src/a.ts:150             → 150 export function f150()…  (at4-a150-after-a10-b.txt; still 150 after 4 s, at4-a150-settled.txt)
  click src/a.ts:10-12           →  10 …                         (at4-a10-after-a150-b.txt)
  click docs/notes.md, then docs/notes.md:81 → heading 第八十行的標題 on screen (row 41 of the pane; the file ends 3 lines later so the view stops at the bottom) (at4-n81-after-notes.txt)
  click src/clean.ts:5           →   5 export function f5()…    (at4-clean5-after-n81.txt)
  click docs/notes.md:81 again   → 第八十行的標題 on screen        (at4-n81-after-clean.txt)
  on a.ts:150, wheel down 6 notches (first row 159), click a.ts:150 again → 150 (at4-a150-scrolled-away.txt, at4-a150-same-link.txt)
  ```
  The scroll key now names file and line (`Box key=cited-line:<S>/fx4/src/a.ts#L150` in the kit), so the second-run fault (landing on the previous click's line) is gone.
- Every link still carries a line (`#L1` when none was cited), so on a long code file the view buttons scroll out above the visible area (plan known limit); a wheel-up shows them.
- Verdict: works.

## 3. 在桌面版點擊同樣的連結，也會打開該檔案的預覽；兩者來自同一份 mod。
- How I tried it: the Claude Code desktop app cannot be driven from this environment — no live desktop click was performed. Engine kit with `surface: 'desktop'`, the same plugin code copied from the clean copy, real fixture content and git output.
- What came back (kit, desktop): pressing `docs/notes.md` → `ui.open {"id":"file-preview",…,"closeOnEscape":true}` and the pane draws the three buttons + `Markdown`; `src/a.ts:150` → `Code startLine=1` then `Box key=cited-line:…a.ts#L150` > `Code startLine=150`; both diff bases, coloured changed cells (`bg=diffRemoved` / `bg=diffAdded`), `沒有改動`, the three `無法比對：…` reasons, `無法預覽這個檔案類型`, `檔案已截斷`, `檔案已不存在：…` — identical to `terminal`. The kit does not paint and does not perform the scroll, so the desktop look and scroll position were not seen.
- Verdict: not verified (no live desktop click; the simulated desktop flow matches the terminal one).

## 4. Markdown 檔的預覽以排版後的樣式呈現（標題、清單、表格、程式碼區塊），不是原始文字。
- How I tried it: live click on `docs/notes.md`; kit `desktop`.
- What came back (live, `at4-notes.txt` / `-attr.txt`): `筆記標題` drawn with `ESC[0;1;3;4m` (bold, italic, underline), no `#`; `第二節` with `ESC[0;1m`, no `##`; `- 項目一`; table drawn as a box `┌──────┬──────┐ │ 欄 A │ 欄 B │ ├──…`; `const x = 1` coloured (`ESC[94m` const, `ESC[32m` 1) with no ``` fences. Kit `desktop`: `Markdown text="# 筆記標題…"` — the same element.
- Verdict: works (live terminal; desktop seen only as the same element in the kit).

## 5. 程式碼檔的預覽可切換成左右並排的差異檢視，比對基準可在兩種之間切換：（A）尚未 commit 的改動、（B）目前 branch 相對 main 的改動；沒有差異時清楚顯示「沒有改動」。
- How I tried it: live — `src/long.ts:20` → `差異：未 commit`; `src/a.ts:10-12` → wheel-up → `差異：未 commit`, `差異：branch vs main`, `內容`; `src/clean.ts:5` → both bases; kit `desktop` the same plus `x.ts`, `y.ts`.
- What came back:
  - Readability (the second-run fault): at 200 columns the pane is ~89 columns; each long line now wraps onto as many rows as it needs and the other half grows with it. `long.ts` line 20 (`at4-long-diffA.txt`):
    ```
    │20 -export const message20 = "這是一段很長的 20 +export const message20 = "這是一段很長的
    │   中文說明文字，用來測試差異檢視在窄欄位時     中文說明文字，用來測試差異檢視在窄欄位時
    │   會不會換行而不是被截掉，第 20 行" // tail    會不會換行而不是被截掉，第 20 行" // CHAN
    │   -marker-20                                   GED-TAIL-20 新的結尾
    ```
    Colour (`-attr`): the four rows of the changed line carry background `48;5;95` (left, red-brown) and `48;5;65` (right, green); unchanged rows only the pane's `48;5;235`. Changed sides are marked `-` / `+`. Wrapping is by character, so a word or number can split across rows (`return 9` / `7 }`).
  - Base A (`at4-a-diffA.txt`): hunks at 97-103 and 177-183 — staged (`100100 } // staged change`) and unstaged (`180180 } // unstaged change`); no line-10 branch change. Base B (`at4-a-diffB.txt`): line 10 (`return 10 }` / `return 1000 } // branch change`) plus the 100 and 180 hunks (merge-base vs working copy, as the spec states). The hunks follow one another with no separator; the line numbers jump.
  - `內容` returns to the code (`at4-a-back-content.txt`). Opening `x.ts` while `clean.ts` was in a diff view showed `內容` (`at4-nomain-content.txt`).
  - No difference: `clean.ts` base A → `沒有改動`, base B → `沒有改動` (`at4-clean-diffA.txt`, `-diffB.txt`); kit the same.
- Verdict: works.

## 6. 回覆中提到但不存在的路徑，不會出現連結。
- How I tried it: the live reply names `docs/missing.md` (bare) and `` `src/nope.ts:3` `` (backtick).
- What came back: neither is in the row (0 matching link targets); log `$.fs.stat (file-preview): <S>/fx4/docs/missing.md failed: ENOENT`. Kit `desktop`: the same 13 links, none for the missing paths.
- Verdict: works.

## 7. 不是文字檔的檔案（例如圖片、PDF）點開時，預覽顯示無法預覽的說明，而不是亂碼。
- How I tried it: live clicks on `docs/pic.png` and `docs/doc.pdf`; kit `desktop`.
- What came back: live pane `│無法預覽這個檔案類型` for both (`at4-pic.txt`, `at4-pdf.txt`); kit `desktop` `Text says="無法預覽這個檔案類型"` for both.
- Verdict: works.

## UI flows (spec)
- Link row — success / empty / error: success and error as lines 1 and 6. Empty, now tried live: a reply `this reply names no file at all.` has no `in files:` row under it (`at4-no-file-reply.txt` rows 30-40); the reply `second reply mentions src/clean.ts only.` shows `in files: src/clean.ts`. — works.
- Preview pane — Markdown / code with a line / switch view / no difference / non-text: lines 2, 4, 5, 7. — works.
- Diff unavailable (live, kit the same):
  - `x.ts`, repo without `main`: base A shows its diff (`1 -export const x = 1` / `1 +export const x = 2 // uncommitted`); base B `無法比對：找不到 main branch` (`at4-nomain-diffA.txt`, `-diffB.txt`).
  - `y.ts`, HEAD with no history in common with `main`: base A `沒有改動`; base B `無法比對：無法找到 main 與目前 HEAD 的共同祖先` (`at4-orphan-diffB.txt`).
  - `plain.ts`, outside git: base A and base B both `無法比對：不是 git repository` (`at4-nogit-diffA.txt`, `-diffB.txt`; second run said `git diff 失敗` / `找不到 main branch`). `內容` returns to `1 export const plain = 1` (`at4-nogit-back.txt`).
  - Note: my first click on `plain.ts` missed (my finder searched only four rows below the row header and the link sits on the fifth); a direct click at its row opened it. Harness slip, not a product result.
  — works.
- Very large file: live `huge.txt:15000` → first row `15000 …`; wheel to the ends: the window runs from `14384` to `15615`, then `檔案已截斷` (`at4-huge-top.txt`, `at4-huge-bottom.txt`) — centred on the cited line (second run: ended at 15000). — works.
- File gone: moved `docs/gone.md` away after the reply, clicked its link → `│檔案已不存在：<S>/fx4/docs/gone.md` (`at4-gone.txt`); restored afterwards. Kit `desktop` the same. — works.
- Classic terminal: `claude --settings '{"tui":"default","env":{"CLAUDE_CODE_NO_FLICKER":"0"}}' …` → tmux `0 0 0` (no alternate screen, no mouse tracking); the row appears (`in files: src/clean.ts:5  docs/notes.md`, `<S>/at4c-reply.txt`); a click at it produced no `✕`, and `<S>/at4c-debug.log` has 0 `ui.press` / `ui.open` lines. cmd-click not tried (no real terminal app here). — works.
- In progress (`讀取中…`): live diffs finished at once and the line was never on screen; the plugin's own engine test `each diff base shows its own diff, loading until it arrives` (in the 16 passing local engine tests) asserts `讀取中…` for both bases. — not verified live.
- Paths: Esc closed the pane (`at4-after-esc.txt`, no divider); a later click reopened it at `clean.ts` line 5 (`at4-reopen.txt`); the `✕` at column 199 closed it (`at4-closemark.txt`, no `✕`); after editing `clean.ts` line 5 on disk and getting a newer reply, the older reply's `src/clean.ts:5` link showed `5 export function f5(): number { return 5 } // edited after reply` (`at4-older-reread.txt`; edit reverted); the newer reply's link opened `clean.ts` (`at4-newer-link.txt`). Switching file resets to `內容` (line 5 above). — works.

## Data
- Fixture state after the session: `fx4` `MM src/a.ts`, ` M src/long.ts`, `?? docs/doc.pdf`, `?? docs/huge.txt`, `?? docs/pic.png` — as built (I moved/restored `docs/gone.md` and edited/reverted `clean.ts` myself); `fx4-nomain` ` M x.ts`; `fx4-orphan` clean; `git stash list` empty in all three.
- Engine calls by the mod in the live log: `$.fs.stat` 216, `$.fs.read` 1 logged, `$.process.run` 30 (all `git`). The log does not print argv; the mod's source names only `rev-parse --is-inside-work-tree`, `rev-parse --verify --quiet main`, `merge-base main HEAD` and `diff --no-color -U3 …` (`file-preview/hooks/diff.ts:29,35,39,48-49`), and the kit's argv log shows exactly those. No write, unlink, mkdir or rename call by the mod.

## Re-run on 2026-12-05, at fbc4c95a2
- 1: re-tested — live terminal + kit desktop; 13 links, range now labelled `:10-12`; works.
- 2: re-tested — live terminal; same-file second click (code and Markdown) and same-link re-click now land on the cited line; works.
- 3: re-tested — kit desktop only, current code; every view draws as on terminal; live desktop not verified.
- 4: re-tested — live terminal + kit desktop; works.
- 5: re-tested — live terminal + kit desktop; long lines wrap, changed rows coloured and marked, both bases correct, `沒有改動` correct; works.
- 6: re-tested — live terminal + kit desktop; works.
- 7: re-tested — live terminal + kit desktop; works.
- UI flows: all re-tested live (plus kit); diff-unavailable now gives the true reason in all three cases; large-file window centred; empty link row now seen live; in-progress still not seen live.
