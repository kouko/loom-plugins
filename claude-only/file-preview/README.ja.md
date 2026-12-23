# file-preview

[Loom](https://github.com/kouko/loom-plugins/blob/main/README.md)

Read this in: [English](README.md) | **日本語** | [繁體中文](README.zh-TW.md)

> Claude Code の mod：Claude の返答やファイル系ツールの行に出てくるファイルパスがクリックでき、クリックすると会話の横でそのファイルをプレビューできます。

**Version**：0.2.5 ・ **Repository**：[kouko/loom-plugins](https://github.com/kouko/loom-plugins) ・ **License**：MIT

## できること

- 返答の本文中に書かれた実在のファイルのパスが、その場でリンクになります（返答の下に別のリンク行は出ません）。対象は Markdown リンク、行番号付きのパス（`a.ts:12`、`a.ts#L12-L20`）、パスだけをバッククォートで囲んだもの、文中にそのまま書かれたパスで、絶対パス、相対パス、`~/` で始まるパスに対応します。パスに空白を含むリンク（山括弧で囲むか `%20` と書いたもの）や `file://` で始まるリンクも開けます。存在しないパスにはリンクが付きません。
- コマンド、コードスパン、コードブロックは Claude が書いたとおりに表示します。そのため中のパスはクリックできません。ただし、コードスパンの中身がパスだけの場合はクリックできます。`<details>` や `<div>` などの HTML タグの中にバッククォートなしで書かれたコマンドには、リンクの文字が入ることがあります。
- 完了した Read、Write、Edit、MultiEdit、NotebookEdit ツールの行（例：`Write(src/a.ts)`）のパスもリンクになり、Claude Code 内蔵のビューアではなくこのプレビューを開きます。
- リンクをクリックすると会話の横に、ホストが許す最大の幅でプレビューが開き、行番号があればその行まで移動します。プレビュー内の表示は英語です。
- Markdown ファイルは整形して表示します（見出し、リスト、表、コードブロック）。その他のテキストファイルはコードとして表示します。
- コードファイルは左右並びの差分表示に切り替えられ、比較の基準を「未 commit の変更」と「現在の branch と `main` の差」（未 commit の変更も含みます）から選べます。変更がなければその旨を表示します。まだ git に入っていないファイルは、どちらの差分でも全行を追加として表示します。ペインに収まらない長い差分は、先頭部分と `File truncated` を表示します。
- ターミナルでは、内容と 2 種類の差分を切り替えるボタンがスクロール中もペインの一番上に表示されたままになり、ボタンを押すとその表示の先頭から始まります。デスクトップアプリと、ペインの一部だけをスクロールする機能がない Claude Code のバージョンでは、ボタンは内容と一緒にスクロールします。
- テキストでないファイル（画像、PDF など）は中身の代わりに説明を表示します。

ファイルと git の情報を読むだけで、ファイルを変更せず、内容を外部に送りません。

## 必要なもの

- Claude Code 2.1.337 以降。
- ターミナルのフルスクリーン表示、または Claude Code デスクトップアプリ。通常のターミナル表示ではクリックは処理されません。
- Claude Code 専用です。Codex、OpenCode、Antigravity CLI 版はありません。

### Claude Code が認識しないターミナル（herdr）

Claude Code がクリックできるリンクを有効にするのは、認識しているターミナルだけです。herdr などそれ以外のターミナルでは、返答中のパスが `path (url)` の形で表示され、パスをクリックしてもプレビューは開きません。Claude Code を起動する前に `FORCE_HYPERLINK=1` を設定してください（そのターミナルだけに限るのがおすすめです）。パスが通常のクリック可能なリンクになり、プレビューが開きます。zsh の例：

```zsh
if [[ ${TERM_PROGRAM:-} == herdr ]]; then
  export FORCE_HYPERLINK=1
fi
```

## インストール

```sh
claude plugin marketplace add https://github.com/kouko/loom-plugins.git
claude plugin install file-preview@loom
```

## クレジット

[data-goblin/claude-code-filetree](https://github.com/data-goblin/claude-code-filetree)（MIT）を参考にしています。
