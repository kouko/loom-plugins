# File preview keeps code in replies as written and opens more files — acceptance test evidence

Tried on 2026-12-23, in a clean copy of the project at 40ebc0ae18021617dbf8110651e7ada4515e7eb8.
Sections 1 to 6 and UI 1 to UI 9 record the first run, at 01559d6bb266046fd8a951363d87c7cd3a737f40. The dated sections after them record later runs, each at the commit it names. Where they differ, the later one counts: what earlier sections say about long diffs, including the cut at 1,500 rows, no longer holds.

## Setup
- `<scratch>` is a temporary folder. Clean copy: `git clone --no-hardlinks`, then checkout of the commit above.
- README install steps, in an empty config folder: `claude plugin marketplace add <scratch>/clone` -> "Successfully added marketplace: loom"; `claude plugin install file-preview@loom` -> "Successfully installed plugin". `claude plugin validate` -> "Validation passed with warnings".
- Real terminal: Claude Code 2.1.355 in tmux (200x60, `tui: fullscreen`, `FORCE_HYPERLINK=1`), `--plugin-dir <scratch>/clone/claude-only/file-preview`. `HOME` and `CLAUDE_CONFIG_DIR` pointed at scratch folders, so the user's settings, plugins and account were not used.
- Replies came from a local stand-in for the model that streams fixed text, so the text Claude "wrote" is known exactly. No real model was called.
- Clicks were simulated mouse events (`ESC [<0;X;YM`); screens read with `tmux capture-pane`, link targets with `-e`.
- The complete package suite was not run here; no verdict rests on it. The project's own tests were not rerun.
- Not tried: a physical mouse, the desktop app's own screen, herdr, drag-selecting and copying text, clicking a web link (it would open the user's browser).

## 1. 回覆裡的指令、程式碼片段和程式碼區塊，內容和 Claude 寫的完全相同，包括縮排在清單裡的區塊、用四個以上反引號包住的區塊，以及還沒寫完的區塊。
- Real screen, one reply with two commands, a fenced block in a numbered list, a `~~~` block in a nested list, a four-backtick block holding a three-backtick block, and a table with a command. Drawn:
  ```text
  ● 請先執行 git diff src/a.ts HEAD,再執行 python3 src/a.ts:12 --out docs/說明.md。
    cat src/a.ts | grep v1 > src/new.ts
    ls ~/notes/a.md
    vim src/a.ts:12
    See src/a.ts:12
    │ src/a.ts │ wc -l src/a.ts │
  ```
  Only the table's plain `src/a.ts` and the closing sentence's `src/a.ts` carried links.
- Unfinished block, streamed one line a second and never closed: `cat src/a.ts:12` was drawn plain while arriving, and `cat src/a.ts:12` / `cp src/a.ts src/new.ts` plain at the end.
- Broad check: 4,000 generated replies (lists, nested lists, quotes, tables, long fences, 30% cut at a random point), 29,064 code parts. An independent parser (markdown-it) compared code content before and after the mod: version on main altered code in 3,674 replies, this version in 0. The generator holds no raw HTML.
- Fails, on the real screen: an indented block directly after an HTML comment, and text in `<pre>`:
  ```text
  <!-- note -->
  cat [src/a.ts](file:///<scratch>/live/proj/src/a.ts#L1)
  <pre>
  cat [src/a.ts](file:///<scratch>/live/proj/src/a.ts#L1)
  </pre>
  ```
  Both give the same text on main, so this is not new. A fenced block directly after a comment was drawn correctly.

## 2. 反引號裡只有一個檔案路徑（可帶行號）時，仍然可以點開預覽。
- `` `src/long.ts:120` `` (400-line file): pane opened with ` 120 const n120 = 120` as its first line.
- `` `src/a.ts:12` ``, `` `~/notes/a.md` `` and `` `src/[id].ts` ``: pane opened on each file.

## 3. 還沒加入 git 的新檔案，在兩種差異畫面都會把全部內容顯示為新增。
- `src/new.ts`, 6 lines with Chinese, lines starting `--` and `++`, no final newline. Both buttons gave, on the right side:
  ```text
  1 +export const one = 1
  2 +
  3 +// 中文註解
  4 +-- dash line
  5 +++ plus line
  6 +export const last = 6
  ```
- `src/[id].ts` and the ignored `ignored.log`: every line added, in both views.
- New files of 500, 1000, 2000, 2100, 2200, 2300 and 2400 short lines: drawn from row 1. Only the top was read, so this does not show that they were drawn in full.
- 2500, 2600, 2800, 3000, 5000 and 10000 short lines ("Diff: uncommitted"): the pane is blank, with no message and no buttons. The host prints under the conversation: `file-preview: ui.render hook skipped: returned the wrong shape (a tree Pane refuses: more than 20000 nodes)`.
- New files of 1000, 1500 and 2000 lines, 78 characters a line including the newline: rows are drawn up to line 843 in all three; below that the pane is blank to the end. The pane itself says nothing; the host prints `ui.render (Pane): 104807 characters of text are drawn up to the first 99999`.
- 6 MB new file: Content says `Cannot preview: file too large or unreadable`; the diff stayed on `Loading…` (watched for over 90 seconds, process idle). Host line: `ui.press hook skipped: threw file-preview: $.state.set: the value is 6079463 …`.
- Way out: Esc, then clicking the path again, shows the content.
- The same blank pane appears for a file already in git with 3000 added lines, and the drawing code is shared, so the limits are older than this change. On main a new file said `file is not tracked by git` instead.

## 4. 以 `~/` 開頭、指向家目錄裡現有檔案的路徑，可以點開預覽。
- `~/notes/a.md` in a sentence after `：`, and alone in backticks: both opened the pane on `Home note` / `hello home`.
- `家目錄:~/notes/a.md` with a half-width colon and no space gets no link. Relative paths behave the same way, on main too.

## 5. 連結指向本機現有檔案時，路徑含空格（用角括號包住或寫成 `%20`）或以 `file://` 開頭，都可以點開預覽；有行號時停在那一行。
- First text shown in the pane after each click:
  - `[尖括號](<docs/my notes/long plan.md:121>)` -> `para at line 121`
  - `[百分號](docs/my%20notes/long%20plan.md#L161)` -> `para at line 161`
  - `[檔案網址](file:///…/docs/my%20notes/long%20plan.md#L201)` -> `para at line 201`
  - `[網址帶冒號](file:///…/src/long.ts:77)` -> `77 const n77 = 77`
- In a file barely taller than the pane, the cited line is visible but not first, because the scroll ends there.
- Link with a title, `[乙](src/a.ts "title")`: its target stays `src/a.ts`, not a preview link. Same on main.

## 6. 原有行為不變：不存在的路徑和網頁連結不會變成預覽連結，現有的路徑寫法照樣能點，已在 git 裡的檔案差異照舊。
- `src/nope.ts` and `` `src/nope.ts:3` ``: no link; clicking opened nothing. `[官網](https://example.com/src/a.ts)` and the bare address kept their web targets (read from the screen, not clicked).
- Clicked and opened: `docs/說明.md`, `src/long.ts#L200-L210` (line 200 first), `[甲](src/a.ts)`, bare `src/a.ts`.
- 32 sample replies compared with main: every prose or link form that linked on main still links. Differences are only code left alone, backtick paths repaired, and the new forms.
- Diffs on real git, old and new code: modified, staged, staged-new, unchanged and empty tracked files gave identical results in both views. On screen, `src/a.ts` showed `62 +const dirty = 1` against uncommitted, and lines 61 and 62 against main.
- The tool-row code is not touched by this change; tool rows were not clicked.

## UI 1. UI flow: command with a path
- See 1. Only the reading was checked; the text was not copied with a mouse.

## UI 2. UI flow: code block
- See 1, including the two forms that fail.

## UI 3. UI flow: path alone in backticks
- See 2.

## UI 4. UI flow: home-folder path
- See 4.

## UI 5. UI flow: link with spaces, `%20` or `file://`
- See 5.

## UI 6. UI flow: file that does not exist, or a web link
- See 6.

## UI 7. UI flow: new file, not in git
- See 3.

## UI 8. UI flow: new file with nothing in it
- `src/empty.ts`: `No changes` in both views.

## UI 9. UI flow: file already in git
- See 6.

## Messages in the diff views
- New file that is not text: `Cannot compare: binary file`, both views. `~/notes/a.md`, outside git: `Cannot compare: not a git repository`, both views. "Content" returned to the content each time.
- No `main` branch: `no main branch found` (script on real git, not on screen).

## Desktop surface
- Own test under `claude plugin test`, on `desktop` and `terminal`: pressing the backtick, `~/`, angle-bracket, `%20` and `file://` links set the right file and line, code text was unchanged, and both diff views showed `+one` and `+two` -> 2 pass, 0 fail. File system and git were simulated there.

## User files and git state
- Before and after opening seven files, six of them through both diff buttons (`src/a.ts` was pressed separately, after the second snapshot): `git status --porcelain --ignored`, the checksum and modified time of `.git/index`, and checksums of every project file and the home-folder note -> no difference.
- Script on a second real repository, both views on ten paths: `git status and index unchanged: true`.

## Re-run on 2026-12-23, at 01df5c659053feca5d78d7a85a9a1af82aba8182
- Fix range 01559d6bb..01df5c659 changes how every reply is read, so no line was carried over. Fresh clone; same scratch terminal setup as above; marketplace add, install and validate succeeded again.
- 1: re-tested (also UI 1, UI 2) — the reply from section 1 and the unfinished block were drawn as written again. The 4,000 generated replies: 0 with altered code (main: 3,674). On screen, code after a comment and in `<pre>` (with a blank line inside, and in a list), a multi-line comment, `<script>`, `<style>` and `<textarea>` were drawn as written. Still altered, on screen:
  ```text
  <details>
  <summary>細節</summary>
  cat [src/a.ts](file:///<scratch>/live/proj/src/a.ts#L1)
  </details>
  <div><code>cat [src/a.ts](file:///<scratch>/live/proj/src/a.ts#L1)</code></div>
  ```
  The `<details>` case gives the same text on main. The `<div>` case alone in a reply is left as written; it is altered when the same path is also a link elsewhere in the reply. A fenced block inside `<details>` is left as written.
- 2: re-tested (also UI 3) — `` `src/long.ts:120` `` opened with line 120 first; `` `src/a.ts:12` `` opened.
- 3: re-tested (also UI 7) — on screen, both views unless noted, scrolled to the very end. The three buttons and the notice were visible each time, and the host printed no message:

  | new file | wide pane (200-column terminal) | narrow pane (110-column terminal, the narrowest tried that still showed a side pane) |
  |---|---|---|
  | 1,500 short lines | all 1,500 rows, no notice (uncommitted view) | not tried |
  | 1,501 short lines | rows 1 to 1,500, `File truncated` (uncommitted view) | not tried |
  | 2,500 short lines | rows 1 to 1,500, `File truncated` | the same (uncommitted view) |
  | 1,000 lines of 78 characters | rows 1 to 671, `File truncated` | `File truncated` at the end |
  | 1,200 lines of Chinese | cut, `File truncated`; 834 rows by script | `File truncated` at the end |
  | one line of 300,000 characters | start of the line, `File truncated` | the same (uncommitted view) |
  | 6 MB, 60,000 lines | cut, `File truncated`; 573 rows by script | `File truncated` at the end (uncommitted view) |

  `src/new.ts` showed all 6 lines in both views, with no notice.
- 3, verdict: partly. The line asks for the whole content as added, and a long file shows only its start. The notice makes the cut plain, but does not show the rest.
- 4: re-tested (also UI 4) — `~/notes/a.md` opened again, in a sentence and in backticks.
- 5: re-tested (also UI 5) — the four links stopped at lines 121, 161, 201 and 77 again. A link with a title still does not open; same on main.
- 6: re-tested (also UI 6, UI 9) — missing paths opened nothing and web targets were kept. Modified, staged, staged-new and branch diffs: the rows to draw are the same as on main, not truncated. On screen `src/a.ts` gave the same two diffs as in section 6. A tracked file with 3,000 added lines: rows 1 to 1,500 and `File truncated`, both views (uncommitted view also in the narrow pane).
- 6, a path after a closing `-->` or `</pre>` on the same line: no link now, text as written. On main link syntax is added there too (script). On screen, the version before the fix drew `<!-- x --> [src/a.ts](file:///…)` as plain text with no link target, so nothing clickable was lost.
- UI 8: re-tested — `No changes` in both views.
- Very narrow: terminals of 80, 60, 44, 36 and 30 columns, where the pane is a box over the conversation. The Chinese file (all five) and the 78-character file (60, 36, 30) kept their last rows and `File truncated`. The code comments say a very narrow pane may lose them; that was not seen here.
- Desktop surface: the same own test, `desktop` and `terminal` -> 2 pass, 0 fail (simulated).
- User files and git state: `git status`, index checksum and modified time, and checksums of 35 files were identical before and after all the wide and 110-column diff views above.
- The project's own tests and the complete package suite were not run here.

## Re-run on 2026-12-23, at e31e26e4b56d0e0230e7da6cae82aea7a0a9df1f
- The commits after 01df5c659053feca5d78d7a85a9a1af82aba8182 change only `tests/diff.unit.ts`, `tests/refs.unit.ts`, a comment in `tests/test-file-preview-unit.sh`, two removed evidence probes and the plan. `git diff --name-only` over `claude-only/file-preview` without `tests/`, and over the intent and spec: empty.
- 1 to 6 and UI 1 to UI 9: carried over — the full screen run was at 01df5c659053feca5d78d7a85a9a1af82aba8182; it still holds because no product file changed since, and the short check below gave the same results.
- Short check in a fresh clone at this commit, on the same scratch terminal setup:
  - marketplace add and install succeeded.
  - `tests/test-file-preview-unit.sh`: 97 tests, 97 pass, 0 fail. The complete package suite was not run here.
  - The reply from section 1 was drawn as written.
  - `` `src/long.ts:120` ``, a `%20` link and a `file://` link opened at lines 120, 161 and 201; `~/notes/a.md` opened.
  - Both diff views: `src/new.ts` showed all 6 lines; the 2,500-line new file showed rows 1 to 1,500 and `File truncated`. No host message.
  - Git status, index checksum and modified time, and checksums of 35 files: identical before and after.

## Re-run on 2026-12-23, at 40ebc0ae18021617dbf8110651e7ada4515e7eb8
- Fix range e31e26e4b56d0e0230e7da6cae82aea7a0a9df1f..40ebc0ae18021617dbf8110651e7ada4515e7eb8: a long diff is now cut while the pane is drawn, at the host's limits for the pane's width. In `refs.ts` only a comment changed, and in `register.tsx` only the diff code.
- 1, 2, 4, 5, UI 1 to UI 6: carried over — the code that reads replies and opens files did not change. Checked briefly anyway: the reply from section 1 was drawn as written; 4,000 generated replies, 0 with altered code; a missing path opened nothing; the backtick, `~/`, `file://` and plain links opened.
- 6 and UI 9: re-tested — 64 tracked files with an uncommitted change were scrolled to their end on the real screen, with main and with this commit; main is 4c28e78c765443e9e41e1728472567a2b4e0cf4e. "In full" means the last row is there with its whole text.

  | change (each line ends in ` |`) | main, longest in full | one row more, on main | now, same length | now, one row more |
  |---|---|---|---|---|
  | short lines added | 1933, wide and narrow | last row missing, no notice | in full | rows to 1932, `File truncated` |
  | short lines changed | 1507, wide and narrow | last row cut, no notice | in full | rows to 1506, `File truncated` |
  | every fourth line changed | 1540, wide and narrow | last row cut, no notice | in full | start, `File truncated` |
  | 78-character lines added | 850 wide, 829 narrow | last row cut, no notice | in full | rows to 850 / 829, `File truncated` |
  | Chinese lines added | 1228 wide, 1186 narrow | last row missing or cut, no notice | in full | rows to 1228 / 1186, `File truncated` |
  | 78-character lines changed | 498 wide, 484 narrow | last row cut, no notice | in full | 499 wide: rows to 498; 485 narrow: rows to 484; `File truncated` |

  Wide is a 200-column terminal, narrow a 110-column one. 40 files served to find and check these edges; 19 of them, right at an edge, were run at the width or widths where that edge lies.
- The 24 other tracked files (1,401 to 2,601 short rows added, 601 to 1,201 rows of 78 characters added, 1,000 to 2,400 short rows changed, 300 to 900 rows of 78 characters changed), wide and narrow: every one main draws in full is now in full. Every longer one shows its start, the three buttons and `File truncated`, including those that left main's pane blank.
- "Diff: branch vs main": 8 of those files wide and 6 narrow: in full up to the limit, otherwise start and `File truncated`.
- 1,500 removed lines: in full. 2,600 removed lines: rows to 1969 and `File truncated`.
- `src/a.ts` gave the same two ordinary diffs as in section 6. Small modified, staged, staged-new, unchanged and empty tracked files: identical to main (script, both views).
- One very long line in a tracked file, after a short added first line: with 50,000 characters, unchanged and so shown on both sides, the pane shows the first line and `File truncated` but nothing of the long line. Main draws the left side whole and part of the right, with no notice. With 300,000 characters main's narrow pane is blank.
- 3 and UI 7: re-tested — new files, scrolled to the end:

  | new file | wide, both views | narrow, uncommitted view |
  |---|---|---|
  | 6 lines | in full | in full |
  | 2,000 short lines | in full | not tried |
  | 2,100 short lines (uncommitted view only) | rows to 2007, `File truncated` | not tried |
  | 10,000 short lines | rows to 2007, `File truncated` | the same |
  | 1,000 lines of 78 characters | rows to 842, `File truncated` | start, `File truncated` |
  | 1,200 Chinese lines | start, `File truncated` | the same |
  | 6 MB, 60,000 lines | start, `File truncated` | the same |
  | one line of 50,000 characters (uncommitted view only) | in full, to its last characters | in full |
  | one line of 300,000 characters (end read in the uncommitted view only) | about the first 97,500 characters, `File truncated` | about the first 95,300, `File truncated` |

- 3, verdict: partly. A new file past the pane's limit still does not show its whole content; the notice says so.
- UI 8: re-tested — `No changes` in both views. A new file that is not text: `Cannot compare: binary file`.
- Very narrow terminals, where the pane is a box over the conversation: at 36 and 30 columns the Chinese file, the 78-character file and the 300,000-character line ended with `File truncated`, and the 50,000-character line was in full. At 26 columns the diff buttons do not fit on the screen, so no diff was opened there.
- No host error message appeared in any of the runs of this commit where the screen was searched for one.
- Desktop surface: own test, `desktop` and `terminal` -> 2 pass, 0 fail (simulated).
- User files and git state: `git status`, index checksum and modified time, and checksums of about 100 files were identical before and after the diff views.
- Marketplace add and install from a fresh clone succeeded. The complete package suite was not run here.
