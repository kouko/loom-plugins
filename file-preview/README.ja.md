# file-preview

[Loom](https://github.com/kouko/loom-plugins/blob/main/README.md)

Read this in: [English](README.md) | **日本語** | [繁體中文](README.zh-TW.md)

> Claude Code の mod：Claude の返答に出てくるファイルが返答の下にリンクとして並び、押すと会話の横でそのファイルをプレビューできます。

**Version**：0.1.0 ・ **Repository**：[kouko/loom-plugins](https://github.com/kouko/loom-plugins) ・ **License**：MIT

## できること

- 各返答の下に、返答が触れている実在のファイルへのリンクが 1 行で並びます。対象は Markdown リンク、行番号付きのパス（`a.ts:12`、`a.ts#L12-L20`）、バッククォートで囲んだパス、文中にそのまま書かれたパスで、絶対パスと相対パスの両方に対応します。存在しないパスにはリンクが付きません。
- リンクを押すと会話の横にプレビューが開き、行番号があればその行まで移動します。
- Markdown ファイルは整形して表示します（見出し、リスト、表、コードブロック）。その他のテキストファイルはコードとして表示します。
- コードファイルは左右並びの差分表示に切り替えられ、比較の基準を「未 commit の変更」と「現在の branch と `main` の差」（未 commit の変更も含みます）から選べます。変更がなければその旨を表示します。
- テキストでないファイル（画像、PDF など）は中身の代わりに説明を表示します。

ファイルと git の情報を読むだけで、ファイルを変更せず、内容を外部に送りません。

## 必要なもの

- Claude Code 2.1.336 以降。
- ターミナルのフルスクリーン表示、または Claude Code デスクトップアプリ。通常のターミナル表示ではクリックは処理されません。
- Claude Code 専用です。Codex、OpenCode、Antigravity CLI 版はありません。

## インストール

```sh
claude plugin marketplace add https://github.com/kouko/loom-plugins.git
claude plugin install file-preview@loom
```

## クレジット

[data-goblin/claude-code-filetree](https://github.com/data-goblin/claude-code-filetree)（MIT）を参考にしています。
