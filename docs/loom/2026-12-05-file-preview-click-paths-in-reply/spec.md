# Click file paths in replies and tool rows to open the file-preview pane — spec
intent: 2026-12-05-file-preview-click-paths-in-reply@b072cd61e
confirmed-behavior: 2026-12-05 @f4bc2cf
pre-build-review: not-required — mod-local rendering change; no security, privacy, irreversible data, public contract or cross-system architecture; click routing was proven by a live probe on Claude Code 2.1.337

## Requirements
REQ-1 — Paths in reply text open the mod pane
  WHEN the user single-clicks, in the fullscreen terminal, a file path written in an assistant reply's own text (a Markdown link, a path with a line such as `a.ts:12` or `a.ts#L12-L20`, a backtick path, or a bare path in a sentence), the file-preview mod shall open its own preview pane on that file with its three view buttons, scrolled to the cited line when one is given, and Claude Code's built-in viewer shall not open; this is what the user asked for: "對話裡面的檔案路徑可以點擊顯示預覽" → Acceptance #1
REQ-2 — Paths in tool rows open the mod pane
  WHEN the user single-clicks, in the fullscreen terminal, the file path shown in a tool row that displays it (writing or editing a file, or a read shown as its own row; a read folded into a count line such as `Read 1 file` shows no path and stays as drawn), the file-preview mod shall open its own preview pane on that file and Claude Code's built-in viewer shall not open (accepted proposal B: "讓工具列的路徑也打開 mod 的預覽") → Acceptance #2
REQ-3 — Markdown is rendered
  WHEN the pane shows a Markdown file in its content view, the mod shall draw it rendered (headings, lists and tables formatted), not as raw `#` and `-` characters → Acceptance #3
REQ-4 — Text stays as written
  The mod shall draw reply text and tool rows with the same visible characters as without the mod, adding no URL or other text after a path, and shall no longer draw the `in files:` row under replies → Acceptance #4
REQ-5 — English pane text
  The mod shall show every pane button label and status message in English ("mod 上方的介面用英文 不要用中文") → Acceptance #5
REQ-6 — Existing behaviour kept
  IF a written path names no existing file THEN the mod shall leave it unclickable, and WHEN a clicked file is non-text, too large, or gone, the pane shall show the matching English message, and the two diff bases (uncommitted, branch versus main) shall keep working → Acceptance #6
REQ-7 — Pane opens at the widest dock
  WHEN the mod opens its pane in the fullscreen terminal, it shall request the widest dock Claude Code allows (45% of the terminal's columns), while a width the user dragged within that ceiling still wins (accepted proposal: "預覽打開時，要直接開到最寬嗎？" → "要") → Acceptance #7

## Design decision
- Reply text: replace the separate link row with a redraw of the `AssistantMessage` as one `Markdown` element carrying `key`, `onLinkPress` and `pressableLinks`, with each detected path turned into a link whose label is the path exactly as written. agent-decided — the live probe on 2.1.337 showed a plain click on such a link reaches the mod and the built-in viewer stays closed; this is also how claude-mdview and SimpleClaude make in-text paths clickable.
- Tool rows: for the file tools (Read, Write, Edit and their multi-file variants), render the engine's own row via `next(e)` only when no path can be linked; otherwise redraw the header line with the path as a pressable link and keep the engine's result block below it. agent-decided — the probe proved a pressable link in a replaced `ToolUse` row reaches the mod; keeping the result block preserves what the row showed.
- Link href: keep `file://<encoded path>#L<n>`. agent-decided — the probe showed `file:` and a fake `https://*.invalid` href both reach the mod when pressable; `file:` keeps ctrl/cmd-click opening the real file.
- URL shown after the label: on a terminal Claude Code does not detect as OSC 8 capable, a link is drawn as "label (url)". This session runs inside herdr, where that happens. Build first tries making the host detect hyperlink support (e.g. `FORCE_HYPERLINK=1` honoured by the host's hyperlink detection); if the URL still shows, REQ-4 cannot hold in that terminal and the choice goes back to the user before shipping. agent-decided — evidence: LinkProps doc "an OSC 8 span on the terminal (else its text then the URL in dim)"; TERM_PROGRAM=herdr in this session.
- Replies and rows with no detected existing path are passed through unchanged (`return next(e)` result). agent-decided — no visual change where nothing is clickable.
- Pane width: pass `columns` to `$.ui.open` large enough to hit the 45% ceiling (the host clamps; a dragged width wins). agent-decided per the user's yes.
- English text: replace every Chinese pane string (view buttons, loading, missing, unreadable, binary, truncated, diff messages). agent-decided wording.
- Desktop: keep the same redraw on the desktop surface; mobile and VS Code pass through. agent-decided — unchanged surface scope from the 2026-12-04 intent.

## Alternatives considered
- Keep the separate `in files:` row and fix its click routing — rejected: the user wants the paths in the text itself to be clickable.
- Intercept the built-in viewer's open — rejected: no documented hook, and the intent puts changing the built-in viewer out of scope.
- Fake `https://file-preview.invalid` hrefs — rejected for now: equally routed in the probe, but loses ctrl/cmd-click opening the real file; fallback if `file:` routing changes.
- A `/preview` slash command — rejected: does not make paths clickable.

## Current state evidence
- Forward: file-preview/hooks/register.tsx:124 — `ui.render` on `AssistantMessage` draws the engine reply then the `in files:` Markdown row.
- Reverse: file-preview/hooks/register.tsx:166 — the row's `onLinkPress` calls `openPreview` (register.tsx:63), which opens the pane at register.tsx:75.
- Error: on 2.1.337 a click on the row opens Claude Code's built-in viewer (session screenshots); no `ToolUse` hook exists, so tool-row paths open the built-in viewer.
- Data: file-preview/hooks/refs.ts:98 `findFileRefs` returns path, line and end per detected reference; preview.ts:51 `loadPreview` returns the `Preview` union.
- Boundary: hooks/diff.ts and the pane body (register.tsx:172 onward) keep their behaviour; only strings change there.

## UI flows
Surface: a reply or tool row in the fullscreen terminal (desktop the same, by click).

| case | what the user does | what they see |
|---|---|---|
| Path in reply text | clicks `docs/a.md` in a sentence | the side pane opens on that file with "Content", "Diff: uncommitted", "Diff: branch vs main"; Markdown rendered |
| Path with a line | clicks `src/a.ts:12` | the pane opens scrolled so line 12 is at the top |
| Path in a tool row | clicks the path in `Write(src/a.ts)` | the pane opens on that file |
| Path that does not exist | looks at `nope.ts` | it is not clickable; text unchanged |
| Reply with no paths | reads it | the reply looks exactly as before; nothing added below it |

- Empty — pane opened with no file selected → "No file selected".
- In progress — clicked a large file → "Loading…" until it appears.
- Error — file deleted after the reply → "File no longer exists: <path>"; click another path to recover. Over the read limit → "Cannot preview: file too large or unreadable". Non-text → "Cannot preview this file type". Diff base cannot be compared → an English message naming why (e.g. not a git repository); switch back to Content.
- Success — the file shown, rendered Markdown or numbered code; diff side by side.
- Paths: clicking another path while the pane is open → the pane switches to that file; Esc → pane closes, the next click reopens it; ctrl/cmd-click → opens the file as the terminal does, not the pane.
