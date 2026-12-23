# Keep the preview's view buttons in place while scrolling — spec
intent: 2026-12-23-pin-file-preview-view-buttons@836aeb830
confirmed-behavior: 2026-12-23 @1d477ae
pre-build-review: not-required — local, read-only rendering change in one mod; no security, privacy, irreversible data, public contract or cross-system architecture

## Requirements
REQ-1 — Buttons stay in place
  WHILE a file's content or diff in the terminal is longer than the pane, the file-preview mod shall keep the three view buttons on the pane's top row at every scroll position, each one clickable → Acceptance #1
REQ-2 — A cited line is still shown
  WHEN the user clicks a path with a line number, the mod shall open the pane at that line with the line visible below the buttons → Acceptance #2
REQ-3 — Other hosts keep working
  WHERE the host is the desktop app or a Claude Code version that cannot scroll a part of a pane, the mod shall open and scroll the preview as it does today → Acceptance #3

## Design decision
- The view below the buttons is put in one Box with `overflowY="scroll"`; the buttons stay outside it. agent-decided — the mod API documents this for a fixed header, and the host then moves only that Box for the wheel, the scroll keys and `$.ui.scroll`.
- The prop is set only on the terminal surface. agent-decided — the API documents it as terminal-only.
- An older host refuses the unknown prop, so the pane hook gets a `.catch` that draws the same tree without it. agent-decided — the API documents this fallback; the README's lowest version, 2.1.337, stays supported.
- Pressing a view button starts the chosen view at its top. agent-decided — today the buttons are reachable only at the top, so a view always starts there; without this, a view would open at the previous view's scroll position.
- The added Box is counted in the diff's size limit, so a diff at the limit is still drawn. agent-decided.
- PRINCIPLES.md non-negotiable 5 pins read-only behaviour: no file, git index or setting is written.

## Alternatives considered
- Handle scrolling in the mod and draw only the visible rows — rejected: it needs the mod to count the rows of rendered Markdown, which only the host knows.
- Repeat the buttons at the bottom of the pane — rejected: they are still out of reach in the middle of a long file.
- Raise the lowest supported version — rejected: the fallback costs one handler.

## Current state evidence
- Forward: claude-only/file-preview/hooks/register.tsx `Pane render hook` returns one column holding `{buttons}` and `{body}`, which the host scrolls as a whole
- Reverse: claude-only/file-preview/hooks/register.tsx `openPreview` asks `$.ui.scroll` for the element named by `citedKey`
- Error: claude-only/file-preview/hooks/register.tsx `on('ui.render', { component: 'Pane'` has no `.catch`, so a refused tree leaves the pane without the preview
- Data: claude-only/file-preview/hooks/diff.ts `PANE` holds the nodes and characters the pane's own frame uses
- Boundary: claude-only/file-preview/hooks/preview.ts and refs.ts stay as they are; the buttons' text, style and number do not change

## UI flows
Surface: the preview pane in the terminal.

| case | what the user does | what they see |
|---|---|---|
| Long content or diff | scrolls with the wheel or the keys | the three buttons stay on the top row; only the part below moves |
| Scrolled down | clicks a view button | that view, from its top |
| Path with a line number | clicks `src/a.ts:120` in a reply | the pane at line 120, below the buttons |
| More content than fits | reads the pane | a row at the bottom, drawn by Claude Code, says how much is left |
| Content shorter than the pane | reads the pane | the same as today |

Surface: the preview pane in the desktop app, or in a Claude Code version without this support.

| case | what the user does | what they see |
|---|---|---|
| Any file | opens and scrolls it | the same as today: the buttons scroll with the content |

- Empty — no file selected → "No file selected", as today.
- In progress — a file or diff that is still loading → the buttons and "Loading…", as today.
- Error — a file that cannot be shown or compared → the buttons and the same message as today; the way out is another button or path.
- Success — the file or its diff is shown under the buttons.
- Paths: clicking another path switches the pane to that file; Esc closes the pane and the next click opens it again, all as today.
