# Changelog

All notable changes to the file-preview plugin will be documented in this file.
Format follows [Keep a Changelog](https://keepachangelog.com/).
Versioning follows [Semantic Versioning](https://semver.org/).

## [0.1.0] — 2026-12-04 — new Claude Code mod: preview files a reply mentions in a side pane

- New standalone plugin `file-preview`, a Claude Code mod (Claude Code 2.1.336 or later), published from the `loom` marketplace.
- Files a reply mentions become links under it; pressing one previews the file beside the conversation: Markdown rendered, code with a side-by-side git diff against uncommitted changes or the branch versus main.
- Works in the fullscreen terminal and the desktop app. Codex, OpenCode and Antigravity CLI are not supported.
