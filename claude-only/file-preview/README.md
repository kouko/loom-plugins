# file-preview

[Loom](https://github.com/kouko/loom-plugins/blob/main/README.md)

Read this in: **English** | [日本語](README.ja.md) | [繁體中文](README.zh-TW.md)

> A Claude Code mod: file paths in Claude's reply and in file tool rows are clickable, and clicking one previews the file beside the conversation.

**Version**: 0.2.4 · **Repository**: [kouko/loom-plugins](https://github.com/kouko/loom-plugins) · **License**: MIT

## What it does

- In each reply's own text, the paths of existing files become links where they are written, with no separate link row: Markdown links, paths with a line (`a.ts:12`, `a.ts#L12-L20`), paths alone in backticks and paths written in a sentence, absolute, relative or starting with `~/`. A link whose path has spaces (in angle brackets or as `%20`) or starts with `file://` opens too. A path that does not exist gets no link.
- Commands, code spans and code blocks stay exactly as Claude wrote them, so a path inside one is not clickable unless the code span holds only that path. A command written without backticks inside an HTML tag such as `<details>` or `<div>` can still have link text inserted.
- The path in a finished Read, Write, Edit, MultiEdit or NotebookEdit tool row (for example `Write(src/a.ts)`) is a link too, and opens this preview instead of Claude Code's built-in viewer.
- Clicking a link opens a preview pane beside the conversation at the widest width the host allows, scrolled to the cited line when there is one. The pane's text is in English.
- Markdown files are shown rendered (headings, lists, tables, code blocks); other text files are shown as code.
- A code file can switch to a side-by-side diff against uncommitted changes or against the current branch versus `main` (this view also includes changes not yet committed); with no change, the pane says so. A file not yet in git shows every line as added in both views. A diff too long for the pane shows its start and `File truncated`.
- In the terminal, the buttons that switch between the content and the two diffs stay at the top of the pane while you scroll, and pressing one shows that view from its top. In the desktop app, and in Claude Code versions that cannot scroll only part of a pane, the buttons scroll with the content.
- A file that is not text (an image, a PDF) shows a note instead of its bytes.

It only reads files and git information; it changes no file and sends nothing off the machine.

## Requirements

- Claude Code 2.1.337 or later.
- The fullscreen terminal renderer or the Claude Code desktop app. In the classic terminal renderer a click is not handled.
- Claude Code only: there is no Codex, OpenCode or Antigravity CLI version.

### Terminals Claude Code does not recognize (herdr)

Claude Code turns on clickable links only in terminals it recognizes. In herdr, and in any other terminal it does not recognize, a reply path is drawn as `path (url)` and clicking the path does not open the preview. Set `FORCE_HYPERLINK=1` before starting Claude Code, ideally only in that terminal, and the path becomes a plain clickable link that opens the preview. In zsh:

```zsh
if [[ ${TERM_PROGRAM:-} == herdr ]]; then
  export FORCE_HYPERLINK=1
fi
```

## Install

```sh
claude plugin marketplace add https://github.com/kouko/loom-plugins.git
claude plugin install file-preview@loom
```

## Credit

Inspired by [data-goblin/claude-code-filetree](https://github.com/data-goblin/claude-code-filetree) (MIT).
