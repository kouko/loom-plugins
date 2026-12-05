# File links in replies open a side preview — acceptance test evidence

Tried on 2026-12-05, in a clean copy of the project at 2fbe2372e.

## Setup

- Clean copy: `git worktree add --detach <scratchpad>/at-wt 2fbe2372e` (detached, outside the repo tree).
- README install (`claude plugin marketplace add …loom-plugins.git` + `claude plugin install file-preview@loom`) installs from GitHub `main`, which does not carry this unmerged change, so the clean copy was loaded the way the brief names instead: `claude --plugin-dir <at-wt>/file-preview` (Claude Code 2.1.337).
- `claude plugin validate file-preview` → `✔ Validation passed with warnings`; 16 TypeScript strict-mode warnings in `hooks/diff.ts` (e.g. `line 80, column 66: error TS2345 … 'string | undefined'`). Plan Risk 1 says `tsc -p file-preview` must pass; the warnings do not block loading.
- `claude plugin test file-preview` (shipped tests) → 4 pass, 0 fail. `bash file-preview/tests/test-file-preview-unit.sh` → `tests 40 / pass 40 / fail 0`.
- Fixture repo `<scratchpad>/fixture` (script `<scratchpad>/mkfixture.py`): branch `main` (commit `init`) → branch `feat` (commit `branch change`, line 10 of `src/a.ts`), plus an uncommitted change at line 180 of `src/a.ts`; `src/clean.ts` (200 lines, no changes); `docs/notes.md` (h1, h2, list, table, fenced ts block); `docs/pic.png` (1×1 PNG); `docs/doc.pdf` (PDF header + bytes 0..255); `docs/huge.txt` (20,000 lines, 1.46 MB); `<scratchpad>/nogit/plain.ts` (outside any git repo).
- Live session: `tmux new-session -d -s at -x 200 -y 50 -c <fixture> "env CLAUDE_CODE_NO_FLICKER=1 claude --debug-file <scratchpad>/debug.log --plugin-dir <at-wt>/file-preview"`. Fullscreen confirmed: tmux `#{alternate_on}`=1, `#{mouse_any_flag}`=1, `#{mouse_sgr_flag}`=1. Debug log: `hooks module file-preview@inline loaded (worker …); events: ui.render`, `plugin.register: file-preview … admitted`.
- Prompt sent (Claude asked to echo it verbatim, no tools): `Markdown link [筆記](docs/notes.md); line ref src/a.ts:150 and range src/a.ts#L10-L12; backtick `docs/pic.png`; bare path in a sentence: please open docs/doc.pdf now; absolute <fixture>/docs/huge.txt:15000; clean file src/clean.ts:5; missing ones: docs/missing.md and `src/nope.ts:3`.`
- Clicks: SGR mouse press/release written to the pane with `tmux send-keys -l "ESC[<0;<col>;<row>M"` then `"ESC[<0;<col>;<row>m"`. Mouse input reaching Claude Code was confirmed by a drag over the reply, which drew the selection highlight (`ESC[48;5;66m`).
- Engine kit harness (outside the repo): an unmodified copy of the plugin at `<scratchpad>/kit/file-preview` (`diff -r` against the clean copy: identical) plus two test files of mine, `tests/at.test.tsx` (full flow: mount reply → press link → mount pane, on `terminal` and `desktop`) and `tests/render.test.tsx` (pane drawing from state seeded with the mod's own `loadPreview` / `loadDiff` over real fixture content and real `git` output captured by `<scratchpad>/mkkitdata.py`). Run with `claude plugin test file-preview`; output in `<scratchpad>/kit-run.txt`.
- `<scratchpad>` = `/private/tmp/claude-501/s/269534951185/scratchpad` (temporary).

## 1. Claude 回覆中以下四種寫法提到、且實際存在的檔案，都會在該則回覆下方出現可點的連結：Markdown 連結、帶行號的路徑（`a.ts:12`、`a.ts#L12-L20`）、反引號標起來的路徑、句子中直接寫的路徑；絕對路徑與相對路徑都適用。
- How I tried it: the live prompt above, in the fullscreen terminal.
- What came back (screen capture, after the reply):
  ```
  in files: <fixture>/docs/notes.md  <fixture>/src/a.ts:150
  <fixture>/docs/huge.txt:15000  <fixture>/src/clean.ts:5
  <fixture>/src/a.ts:10  <fixture>/docs/pic.png
  <fixture>/docs/doc.pdf
  ```
  With attributes (`capture-pane -e`) each label is an OSC 8 hyperlink, e.g. `ESC]8;id=dge46e;file://<fixture>/docs/notes.md#L1`, `…/src/a.ts#L150`.
- Forms covered: Markdown link (`notes.md`), `path:line` (`a.ts:150`, `clean.ts:5`), `path#Lx-Ly` (`a.ts:10`), backtick (`pic.png`), bare prose (`doc.pdf`), absolute (`huge.txt:15000`), relative (all others). Same seven links in the engine kit on `terminal` and `desktop` (`at.test.tsx`, "link row").
- Observations: labels are full absolute paths even when the reply wrote a relative one (row wraps over 4 lines at 200 columns); the range `#L10-L12` is labelled `:10`. Known limits from plan Risk 5 (`報告（final）.md` bare, `請看筆記.md` without separator) not re-tried.
- Verdict: works.

## 2. 在終端全螢幕模式下單擊其中一個連結，對話旁邊會出現該檔案的預覽；有行號時預覽停在那一行。
- How I tried it: live single click on `notes.md` (row 13/14, several columns) and on `a.ts:150`, fullscreen, 200×50.
- What came back: the screen did not change; no pane appeared (screen saved to `<scratchpad>/live-after-click.txt`). Debug log at the click:
  ```
  ui.press file-preview/file-preview-refs (a link) in AssistantMessage from terminal: settled in 6.6ms
  hooks worker: a promise a plugin did not await rejected: file-preview: $.ui.open (not awaited): ui.open: focus is true or left out (host check)
  ```
  The click reaches the mod; Claude Code refuses the pane open. Cause: `file-preview/hooks/register.tsx:39` calls `$.ui.open({ id: PANE, title: path, focus: false })`; the host accepts `focus` only as `true` or absent. Because the open is awaited before the file is read (`register.tsx:39-50`), nothing after it runs.
- Engine kit reproduces it on both surfaces: `at.test.tsx` → `a rejection nothing handled: file-preview: ui.open: focus is true or left out (host check)` (once per press, terminal and desktop).
- Cited line: separately, with pane state seeded as the mod would store it (`render.test.tsx`), `a.ts:150` draws `Code startLine=1` from `export function f1()…`; the mod never calls `$.ui.scroll` (validate's call list: `$.fs.read, $.fs.stat, $.process.run, $.session.cwd, $.state.get, $.state.set, $.ui.open, $.ui.resolve`). Only files over 90,000 characters are windowed: `huge.txt:15000` → `startLine=13769` + `檔案已截斷`.
- Why the package suite passed: `file-preview/tests/pane.test.tsx` test `A2 positive: press-opens-pane-scrolled-to-line` never presses (`// Note: ui.press would be here`), only checks the row exists.
- Verdict: fails.

## 3. 在桌面版點擊同樣的連結，也會打開該檔案的預覽；兩者來自同一份 mod。
- How I tried it: the Claude Code desktop app cannot be driven from this environment; no live desktop click was performed. Engine kit with `surface: 'desktop'` (`at.test.tsx`).
- What came back: the link row draws on desktop with the same seven links; pressing a link hits the same refusal `ui.open: focus is true or left out (host check)`. Same plugin folder, same `register.tsx` for both surfaces.
- Verdict: fails (engine kit, desktop surface); live desktop click not verified.

## 4. Markdown 檔的預覽以排版後的樣式呈現（標題、清單、表格、程式碼區塊），不是原始文字。
- How I tried it: live — not reachable (line 2: no pane opens). Seeded pane (`render.test.tsx`) with `loadPreview` over the real `docs/notes.md`.
- What came back, terminal and desktop: `Box > Markdown text="# 筆記標題\n\n## 第二節\n\n- 項目一 …| 欄 A | 欄 B |…```ts\nconst x = 1\n```"` — the engine's Markdown element, which formats headings/lists/tables/code; the kit does not paint, so the formatted look itself was not seen.
- Verdict: not verified (blocked by line 2).

## 5. 程式碼檔的預覽可切換成左右並排的差異檢視，比對基準可在兩種之間切換：（A）尚未 commit 的改動、（B）目前 branch 相對 main 的改動；沒有差異時清楚顯示「沒有改動」。
- How I tried it: live — not reachable (line 2). Kit: seeded pane drawings, plus the mod's `loadDiff` over real `git` output from the fixture.
- What came back:
  - Content view (default after a click) has no buttons at all: `findAll({type:'Button'})` → 0 for `notes.md` and `a.ts` content drawings. `register.tsx:161` returns `renderContent(...)` without `headerButtons`, so there is no control to reach the diff view.
  - If the diff view were reached: base A seeded → three buttons + rows side by side, e.g. left `f180(): number { return 180 }` / right `return 180180 } // uncommitted change`. Base B seeded with its own diff → left `return 10` / right `return 1000 } // branch change`.
  - Base B as the mod would actually show it: `onLinkPress` loads only `loadDiff(runFn, path, 'uncommitted')` (`register.tsx:61`) and the `差異：branch vs main` button only sets the view (`register.tsx:140-145`). Seeded that way, `差異：branch vs main` shows `return 180180 } // uncommitted change` — base A's diff under base B's label.
  - No difference: `clean.ts` base A → `沒有改動` (works when reached).
  - Outside a git repo: real git answers exit 129, stderr `warning: Not a git repository. Use --no-index …`; `diff.ts:44` checks lowercase `'not a git repository'`, so the result is `no-changes` and the pane says `沒有改動` instead of `無法比對：不是 git repository`.
  - Diff unavailable (e.g. no `main`): seeded `{kind:'unavailable', reason:'找不到 main branch'}` → pane shows `讀取中…` forever (`register.tsx:150` treats `unavailable` as loading).
- Verdict: fails.

## 6. 回覆中提到但不存在的路徑，不會出現連結。
- How I tried it: same live reply, which named `docs/missing.md` (bare) and `` `src/nope.ts:3` `` (backtick).
- What came back: neither appears in the live row (capture above); debug log shows the existence checks failing: `$.fs.stat (file-preview): <fixture>/docs/missing.md failed: ENOENT`. Same in the kit.
- Verdict: works.

## 7. 不是文字檔的檔案（例如圖片、PDF）點開時，預覽顯示無法預覽的說明，而不是亂碼。
- How I tried it: live click — not reachable (line 2). Seeded pane with `loadPreview` over the real `pic.png` and `doc.pdf` bytes (decoded as text, as `$.fs.read` returns them).
- What came back, terminal and desktop: `Text dimColor=true "無法預覽這個檔案類型"` for both.
- Verdict: not verified (blocked by line 2).

## UI flows (spec)
- Link row — success / empty / error: live, as lines 1 and 6; empty case covered by the shipped kit test `reply-without-files-no-row` (pass).
- Preview pane — Markdown / code with a line / switch view / no difference / non-text: see lines 2, 4, 5, 7.
- Diff unavailable: seeded → `讀取中…` (stuck), outside git → `沒有改動`; neither shows `無法比對：…`.
- Very large file: seeded `huge.txt:15000` → window from line 13769 + `檔案已截斷`. Files over 4 MiB: `$.fs.read` rejects them; `register.tsx:43-48` turns any read failure into empty text (reading, not run).
- File gone: seeded through the mod's own read wrapper (`register.tsx:43-48`, catch → `{ text: '' }`) → `Code text=""`, an empty pane, not `檔案已不存在：<path>`.
- Classic terminal, In progress, Paths (switch file / Esc / older replies): not tried — the pane never opens.

## Data
- The fixture's `git status --short` after the session equals the one before (`M src/a.ts`, three untracked files); no stash created. The mod only calls `$.fs.stat`, `$.fs.read`, `$.process.run` (`git diff`, `git merge-base`) per validate's call list.
