# file-preview

[Loom](https://github.com/kouko/loom-plugins/blob/main/README.md)

Read this in: **English** | [日本語](README.ja.md) | [繁體中文](README.zh-TW.md)

> A Claude Code mod: files mentioned in Claude's reply become links under it, and pressing one previews the file beside the conversation.

**Version**: 0.1.0 · **Repository**: [kouko/loom-plugins](https://github.com/kouko/loom-plugins) · **License**: MIT

## What it does

- Under each reply, a row of links lists the existing files the reply mentions: Markdown links, paths with a line (`a.ts:12`, `a.ts#L12-L20`), paths in backticks and paths written in a sentence, absolute or relative. A path that does not exist gets no link.
- Pressing a link opens a preview pane beside the conversation, scrolled to the cited line when there is one.
- Markdown files are shown rendered (headings, lists, tables, code blocks); other text files are shown as code.
- A code file can switch to a side-by-side diff against uncommitted changes or against the current branch versus `main` (this view also includes changes not yet committed); with no change, the pane says so.
- A file that is not text (an image, a PDF) shows a note instead of its bytes.

It only reads files and git information; it changes no file and sends nothing off the machine.

## Requirements

- Claude Code 2.1.336 or later.
- The fullscreen terminal renderer or the Claude Code desktop app. In the classic terminal renderer a click is not handled.
- Claude Code only: there is no Codex, OpenCode or Antigravity CLI version.

## Install

```sh
claude plugin marketplace add https://github.com/kouko/loom-plugins.git
claude plugin install file-preview@loom
```

## Credit

Inspired by [data-goblin/claude-code-filetree](https://github.com/data-goblin/claude-code-filetree) (MIT).
