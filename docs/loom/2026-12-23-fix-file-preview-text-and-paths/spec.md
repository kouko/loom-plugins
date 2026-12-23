# Keep code in replies as written and preview more files — spec
intent: 2026-12-23-fix-file-preview-text-and-paths@ecef3f8b9
confirmed-behavior: 2026-12-23 @2f4923a
pre-build-review: not-required — local, read-only rendering change in one mod; no security, privacy, irreversible data, public contract or cross-system architecture

## Requirements
REQ-1 — Code stays as written
  WHEN a reply contains a command, a code span or a code block, the file-preview mod shall show its content exactly as Claude wrote it, including a block indented inside a list, a block fenced with four or more backticks, and a block that is not finished yet → Acceptance #1
REQ-2 — A path alone in backticks stays clickable
  WHEN a code span holds only the path of an existing file, with or without a line, the mod shall keep that path clickable and open the preview on it → Acceptance #2
REQ-3 — New files show as added
  WHEN the user opens either diff view on a file that git does not track yet, the mod shall show every line of the file as added → Acceptance #3
REQ-4 — Home-folder paths open
  WHEN the user clicks a path that starts with `~/` and names an existing file in the home folder, the mod shall open the preview on that file → Acceptance #4
REQ-5 — More link forms open
  WHEN the user clicks a link to an existing local file whose target holds spaces (in angle brackets or written as `%20`) or starts with `file://`, the mod shall open the preview on that file, at the cited line when the target names one → Acceptance #5
REQ-6 — Existing behaviour kept
  The mod shall keep a path to no existing file and a web link from opening the preview, keep every path form that is clickable today outside code clickable, and keep the diffs of files git tracks as they are → Acceptance #6

## Design decision
- Text inside code is never rewritten; the one exception is a code span whose whole content is one path, which becomes the label of a link with its backticks kept. agent-decided — Markdown shows link syntax inside code literally, so a partial link there can only damage the text.
- Code is recognised by Markdown's own rules for fences (indentation, fence length, `~~~`, a fence left open while the reply is still arriving) and for code spans (matching backtick runs). agent-decided — the present expression knows only unindented, three-character, closed fences.
- A new file is compared with nothing through git's no-index mode and shown by the existing side-by-side view. agent-decided — it reuses the present parser, and git's index is not touched (tried on git in a scratch repository: status unchanged).
- A file git ignores is untracked as well, so it is shown the same way. An empty new file shows "No changes", as an empty staged file does today. agent-decided — consistent with present behaviour.
- The home folder comes from the host's environment call. agent-decided — the mod API documents `$.env.get("HOME")` for expanding `~`.
- A tool row is not changed: its path is already absolute. agent-decided.
- PRINCIPLES.md non-negotiable 5 pins read-only behaviour: no file, git index or setting is written.

## Alternatives considered
- Make paths inside commands clickable — rejected: the host draws code literally, so there is no link form that keeps the text intact.
- Run `git add --intent-to-add` before the diff — rejected: it changes the user's git state.
- Read the new file and build the rows without git — rejected: a second way to build rows, with its own binary and encoding handling.
- Bring in a Markdown parser — rejected: the mod has no dependencies, and two code constructs are enough.

## Current state evidence
- Forward: claude-only/file-preview/hooks/register.tsx `on('ui.render', { component: 'AssistantMessage' }` finds references and redraws the reply through `linkifyText`
- Reverse: claude-only/file-preview/hooks/register.tsx `showDiff` is the only caller of `loadDiff`; `findFileRefs` and `linkifyText` are called only by the reply hook
- Error: claude-only/file-preview/hooks/diff.ts `file is not tracked by git`; claude-only/file-preview/hooks/refs.ts `FENCE_SPLIT_REGEX` misses indented, longer and open fences, and no rule protects code spans
- Data: claude-only/file-preview/hooks/refs.ts `FileRef` keeps the absolute path, line range and every written form; claude-only/file-preview/hooks/diff.ts `DiffRow`
- Boundary: claude-only/file-preview/hooks/preview.ts `loadPreview` and the pane's buttons, layout and messages stay as they are

## UI flows
Surface: a reply in the fullscreen terminal (the desktop app the same, by click).

| case | what the user does | what they see |
|---|---|---|
| Command with a path | reads or copies `git diff src/a.ts HEAD` | exactly that text; the path in it is not clickable |
| Code block | reads or copies a block, in a list or not, finished or still arriving | exactly what Claude wrote |
| Path alone in backticks | clicks `src/a.ts:12` | the side pane opens on that file at line 12 |
| Home-folder path | clicks `~/notes/a.md` in a sentence or alone in backticks | the side pane opens on that file |
| Link with spaces, `%20` or `file://` | clicks the link's text | the side pane opens on that file, at the cited line if there is one |
| File that does not exist, or a web link | reads it | the preview is not offered; the text is as it is today |

Surface: the diff views in the side pane.

| case | what the user does | what they see |
|---|---|---|
| New file, not in git | presses "Diff: uncommitted" or "Diff: branch vs main" | every line on the right side, marked as added |
| New file with nothing in it | presses either button | "No changes" |
| File already in git | presses either button | the same diff as today |

- Empty — no file selected → "No file selected", as today.
- In progress — a diff that is still loading → "Loading…", as today.
- Error — a new file that is not text → "Cannot compare: binary file"; a file outside any git repository → "Cannot compare: not a git repository"; a project without a `main` branch, in the branch view → "Cannot compare: no main branch found". The way out of each is the "Content" button.
- Success — the file or its diff is shown.
- Paths: clicking another path switches the pane to that file; the three buttons switch views; Esc closes the pane and the next click opens it again, all as today.
