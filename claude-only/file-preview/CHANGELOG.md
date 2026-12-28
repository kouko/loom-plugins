# Changelog

All notable changes to the file-preview plugin will be documented in this file.
Format follows [Keep a Changelog](https://keepachangelog.com/).
Versioning follows [Semantic Versioning](https://semver.org/).

## [0.2.6] — 2026-12-28 — The diff test no longer depends on your git settings

- Repository-only: the test that runs real git now ignores your git settings and `GIT_*` variables. Before, an inherited `GIT_DIR` could send its commits into another of your repositories. The preview itself is unchanged.

## [0.2.5] — 2026-12-23 — Remove duplicate adversarial tests

- Adversarial tests that duplicated another test were removed. The preview itself is unchanged.

## [0.2.4] — 2026-12-23 — view buttons stay at the top while scrolling in the terminal

- In the terminal, the three view buttons (`Content`, `Diff: uncommitted`, `Diff: branch vs main`) now stay at the top of the preview pane while you scroll; before, they scrolled away with the content.
- In the terminal, pressing a view button shows that view from its top.
- In the desktop app, and in Claude Code versions that cannot scroll only part of a pane, the buttons still scroll with the content.

## [0.2.3] — 2026-12-23 — keep code as written, open more path forms, show new files in the diff

- Commands, code spans and code blocks in a reply now stay exactly as Claude wrote them; before, a file path inside one could be replaced by link text. A path inside code is no longer clickable, unless the code span holds only that path.
- Paths that start with `~/` now open the preview, and so do links whose path has spaces (in angle brackets or as `%20`) or starts with `file://`.
- A file not yet in git now shows every line as added in both diff views, instead of a message that it cannot be compared.
- A long diff no longer leaves the pane blank, stops without notice or stays on "Loading…". A diff too long for the pane shows its start and `File truncated`.
- A command written without backticks inside an HTML tag such as `<details>` or `<div>` can still have link text inserted.
- Links with a title, such as `[notes](notes.md "Notes")`, still do not open the preview.

## [0.2.2] — 2026-12-22 — offered to Claude Code only

- No change to the preview itself. The plugin moved to `claude-only/file-preview/`, so installing the whole repository in Antigravity CLI no longer installs it.
- Codex now has its own `loom` plugin list, which leaves `file-preview` out.
- Claude Code users update as before; no reinstall is needed.

## [0.2.1] — 2026-12-07 — document the herdr link setting

- Docs only, no code change: the READMEs now explain that in herdr, which Claude Code does not recognize as supporting clickable links, a reply path shows as `path (url)` and a plain click does not open the preview.
- herdr users set `FORCE_HYPERLINK=1` before starting Claude Code, only in herdr.

## [0.2.0] — 2026-12-05 — click file paths in the reply text and in tool rows

- File paths written in a reply's own text are now links in place; the separate `in files:` link row under each reply is gone.
- The path in a finished Read, Write, Edit, MultiEdit or NotebookEdit row opens the mod's preview pane instead of Claude Code's built-in viewer; the result block under the row is kept.
- The preview pane opens at the widest dock the host allows, and every pane message is in English.
- Needs Claude Code 2.1.337 or later.

## [0.1.0] — 2026-12-04 — new Claude Code mod: preview files a reply mentions in a side pane

- New standalone plugin `file-preview`, a Claude Code mod (Claude Code 2.1.336 or later), published from the `loom` marketplace.
- Files a reply mentions become links under it; pressing one previews the file beside the conversation: Markdown rendered, code with a side-by-side git diff against uncommitted changes or the branch versus main.
- Works in the fullscreen terminal and the desktop app. Codex, OpenCode and Antigravity CLI are not supported.
