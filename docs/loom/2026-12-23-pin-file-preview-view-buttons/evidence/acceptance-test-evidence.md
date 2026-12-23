# Keep the preview's view buttons in place while scrolling — acceptance test evidence

Tried on 2026-12-23, in a clean copy of the project at 69c2d8656. Nothing was run at 69c2d8656 itself: the full run was at 3912fce17, compared with main at b32121c89, and a short check of lines 1 and 2 and an added check of a narrow pane ran on a copy of 94acb970c. The plugin is identical at all three commits; see the last two sections.

## Setup

- The plugin folder of each commit was taken with `git archive` and loaded with `claude --plugin-dir <copy>`.
- Claude Code 2.1.355 (installed) and 2.1.337 (installed with npm inside the scratch folder only).
- Private tmux servers, 200 x 40 cells unless stated, `CLAUDE_CODE_NO_FLICKER=1` (fullscreen renderer), `FORCE_HYPERLINK=1`, `env -i` with a scratch HOME and config folder.
- Clicks, wheel and drags were simulated: mouse escape sequences sent to the pane. The screen was read with `tmux capture-pane -p`.
- Different from the plan: starting a local stand-in server for the model was refused by the permission system. It was not started another way. A hand-written saved conversation, opened with `--resume`, supplied the reply with the links, so no model was asked. The API address was a closed local port.
- Sample project: `src/long.ts` (600 lines), `long.md` (722 lines), both changed on the branch and again without a commit; `src/same.ts` (300 lines, unchanged), `src/short.ts` (5 lines), an untracked file, an image, a file too large to read, a file deleted for the test, and a file outside git.

## 1. 終端機版裡，檔案內容或差異比面板長時，捲到任何位置，三個切換選項都留在面板最上方，而且可以點。

- How I tried it: for `src/long.ts` and `long.md`, in each of the three views: wheel to the middle, wheel to the end, PageDown four times, End. After each, read the pane's top row. At the wheel's middle and end, pressed each of the three buttons there and compared the result with that view at its top.
- What came back, on both versions and both files: 43 checks of 43 passed. Extracts from 2.1.355, `src/long.ts`:

```
Content / wheel middle:            buttons on the top row; first shown "70 export const v0070 = 'base-0070'"; bottom row "↑ 69 more · ↓ 499 more"
Content / wheel end:               buttons on the top row; first shown "569 export const v0569 = 'base-0569'"; bottom row "↑ 568 more"
Diff: uncommitted / keys middle:   buttons on the top row; first shown "129 ..."; bottom row "↑ 128 more · ↓ 440 more"
Diff: branch vs main / keys end:   buttons on the top row; first shown "569 ..."; bottom row "↑ 568 more"
```

- Home, PageUp, PageDown and End were also tried in `src/same.ts` on 2.1.355: the buttons stayed on the top row each time.
- main, same steps: the buttons leave the screen after any scroll. A link without a line number also opened a long file with the buttons already one row above the view; with this change they are visible at once.
- Earlier runs of this walk reported 1 to 3 failures each. Causes: the check read the screen before a slow redraw had finished (four or five sessions ran at once), and it did not allow for the cut-off rows described under "Found on the way". The final run waits up to 6 seconds for the view and compares the first 28 characters of each row.

## 2. 點有行號的路徑時，面板仍然停在那一行，那一行看得到，沒有被切換選項蓋住。

- How I tried it: clicked these links in the reply, on both versions.

| link | first rows below the buttons |
|---|---|
| `src/long.ts:3` | line 3 |
| `src/long.ts:300` | line 300 |
| `src/long.ts:598` | lines 569 to 600, with 598 on screen |
| `long.md:9` | heading "Part 002", which is line 9 |
| `long.md:363` | heading "Part 061", which is line 363 |
| `long.md:720` | the end of the file, "Paragraph 115" to "item 120"; line 720 is in Part 120 |
| `src/long.ts:300`, then `src/long.ts:3` | line 3 |

```
│Content  Diff: uncommitted  Diff: branch vs main
│ 300 export const v0300 = 'dirty-0300'
│ 301 export const v0301 = 'base-0301'
```

## 3. 桌面版的預覽，以及不支援固定顯示的舊版 Claude Code，仍然可以照原本的方式打開和捲動預覽。

- Older version: simulated. Both 2.1.355 and 2.1.337 accept the scrolling prop, so neither uses the fallback. In a scratch copy of the plugin, `overflowY="scroll"` was replaced by a prop no host knows. On both versions the pane opened, and wheel, keys, links with a line and view changes worked, with the buttons scrolling with the content and no bottom row. In the pane, the steps compared with main showed the same result; wheel positions differ by a few rows because the wheel speed varies.
- One difference from main, in the conversation: Claude Code printed this warning in 4 of 7 simulated-refusal sessions (2 of 4 on 2.1.355, 2 of 3 on 2.1.337), and it stayed on screen. It never appeared with the unmodified change. A real host without the prop would presumably name `overflowY` instead.

```
∷ file-preview: ui.render hook skipped: returned the wrong shape (a tree Pane refuses: Box prop
  "notAPropOfAnyHost" is not allowed)
```
- Desktop: no window was opened, so nothing was seen. Test run in the scratch copy with `claude plugin test` on 2.1.355: `desktop-no-scroller` passed (the desktop tree has no `overflowY` and still has the cited element), and `refused-prop-draws-plain-tree` passed. No listed test failed. These tests check the element tree, not a drawn window.
- Verdict "partly": the desktop half has never been seen, and no real host that refuses the prop was available.

## UI 1. Long content or diff
See 1.

## UI 2. Scrolled down, then a view button
See 1. Also from line 300, pressed `Diff: branch vs main` with a slowed git: "Loading…", then the diff from line 1.

## UI 3. Path with a line number
See 2. With `src/long.ts` scrolled down, clicking `src/same.ts` showed it from line 1; with that scrolled down, clicking `long.md` showed "Long guide" at the top. Both versions.

## UI 4. More content than fits
- Bottom row: `↓ 568 more` at the top, `↑ 299 more · ↓ 269 more` in the middle, `↑ 568 more` at the end.
- main has no such row, so a long view shows one row less of the file than main at its top (32 lines against 33) and two less when scrolled (32 against 34).
- Files of 32 and 33 lines fit and show no row; 34 lines shows `↓ 2 more`.

## UI 5. Content shorter than the pane
`src/short.ts` drew the same as main and did not move with the wheel.

## UI 6. Desktop app or a version without this support
See 3.

## UI 7. Empty — no file selected
Not verified. The pane opens only from a link press, which sets the file first, so a user has no way to reach this message.

## UI 8. In progress
With a git that sleeps 2 seconds (simulated): the buttons and "Loading…". The loading state of a file's content was too short to capture.

## UI 9. Error
The buttons stayed on the top row with each message:

```
Cannot preview this file type                  (src/logo.png, ./pic.png; 2.1.355 only)
Cannot preview: file too large or unreadable   (18 MB file)
File no longer exists: <path>                  (deleted after the reply)
Cannot compare: not a git repository           (file outside git)
No changes                                     (unchanged file)
```

Pressing `Content` after "Cannot compare" showed the file. A bare `pic.png` in the reply is not drawn as a link, on main as well; the image step of the first scripts pressed that plain text, so nothing happened there.

## UI 10. Success
See 1 and 2.

## UI 11. Another path, Esc, open again
Clicking another path switched the file. Esc closed the pane; clicking `src/long.ts:300` opened it again at line 300. Both versions.

## Narrow panes, compared with main
- Windows of 80 and 100 columns: Claude Code draws the pane as a box above the prompt. The buttons stayed on its top row while scrolling; `Diff: uncommitted` was pressed there and worked. On main they scroll away.
- Pane of 48 columns: all three labels fit.
- Pane under 48 columns (reached by dragging the divider; 45, 40 and 30 tried): the third label wraps, and its other lines are drawn over the empty space of the rows below. On main the same happens only at the top and scrolls away. With this change it stays while scrolling. At 40 and 30 columns the third button was pressed at the top of the diff and worked. In the screens read, only blank cells were used. A later check at 40 columns with long code lines is in the last section.

```
pane 40 columns, scrolled, this change      pane 30 columns, scrolled, this change
│Content  Diff: uncommitted  Diff: branch   │Content  Diff: uncommitted  Di
│                            vs main        │Paragraph 004 dirty text.   ff
│Part 008                                   │                            :
                                            │- item 004                  br
```

## Found on the way, not caused by this change
Going straight from `Diff: branch vs main` to `Diff: uncommitted`, rows whose text is longer than in the previous view are cut with "…", for example `-export const v0005 = 'branch-0…`. They stay cut after scrolling. Going through `Content` draws them whole. main does the same on 2.1.355 and 2.1.337.

## Data
- The SHA-1 of the sample project's git index, HEAD and listed files was the same before and after the runs that followed the first ones. A later check found the index changed, most likely by my own `git status` in that folder just after the earlier check. To separate the two, I made one file's timestamp stale and showed content and both diffs again: the index was unchanged.
- Nothing was written in the project repository; its HEAD and status are the same.

## Left behind
Every tmux server I started was closed. Their dead socket files, `/private/tmp/tmux-501/pin-tester-*`, remain: a guard asks the user to approve deleting them.

## Re-run on 2026-12-23, at 94acb970c
- Why: the branch was rebased onto main 2ca097473. `git rev-parse <commit>:claude-only/file-preview` gives the same tree, fa459ff1d19a6f50e69db1860873ffb74b3aae15, at 3912fce17 and at 94acb970c, so all 21 files of the plugin are identical.
- Not compared again: main's own behaviour at 2ca097473.
- 1: carried over, with a short check run again. A fresh `git archive` copy of 94acb970c, on 2.1.355 and 2.1.337: `src/long.ts` wheeled to the end, the three buttons on the top row and line 600 the last line shown; `Diff: uncommitted` pressed there showed the diff from line 1. Not run again: `long.md`, the scroll keys, the middle position, the other buttons.
- 2: carried over, with a short check run again. Same copy, both versions: `src/long.ts:300` showed line 300 directly below the buttons. Not run again: the other links.
- 3 and UI 1 to UI 11: carried over, not run again, because the plugin is identical.

```
content, wheel to the end           | buttons on top row: True | 569 ... 600 | "↑ 568 more"
pressed Diff: uncommitted there     | buttons on top row: True | 1 ... 32    | "↓ 568 more"
link src/long.ts:300                | buttons on top row: True | 300 ... 331 | "↑ 299 more · ↓ 269 more"
```

## Re-run on 2026-12-23, at 69c2d8656
- Why: the branch was rebased again, after #247 (loom-workflow only). `git rev-parse HEAD:claude-only/file-preview` still gives fa459ff1d19a6f50e69db1860873ffb74b3aae15.
- 1 to 3 and UI 1 to UI 11: carried over, because the plugin is identical. Nothing was run again because of this sync.

## Added check on 2026-12-23: all three buttons in a scrolled 40-column pane
- Why: the earlier narrow checks did not press every button from a scrolled view of long code lines.
- How: the 94acb970c copy (same plugin tree as 69c2d8656), 2.1.355 and 2.1.337. `src/wide.ts`, 200 lines of about 145 characters, was added to the sample project: committed on the branch, then every third line changed. The divider was dragged to a pane of 40 columns. From each of the three views, scrolled down with the wheel, each of the three buttons was pressed on the top row (simulated).
- What came back: 9 of 9 presses on each version showed the chosen view from line 1. In the scrolled screens the code filled the rows and was drawn whole; the wrapped "vs main" was not visible there.

```
│Content  Diff: uncommitted  Diff: branch
│  37 export const w0037 = 'abcdefghijbc…
│  38 export const w0038 = 'abcdefghijbc…
```
