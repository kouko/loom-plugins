# Goal Create

[Loom](https://github.com/kouko/loom-plugins/blob/main/README.md) / [loom-workflow](../../README.ja.md) / goal-create

[English](README.md) | **日本語** | [繁體中文](README.zh-TW.md)

> ゴール条件を作成する。**SESSION** はホストに受理された場合に 4 項目ゴールを
> 有効化し、それ以外は正直な復旧操作を示す。

---

## 概要 — このスキルは何をするか

このスキルは、名前を指定して呼び出された場合に、今回の実行のゴールを起草する。

- **SESSION モード** は、長時間実行エージェントの run が照合される
  4 項目ゴール条件——`Outcome`、`Constraints`、`Verification`、
  `Stop-when`——を作る（例：Claude Code の `/goal` コマンド向け）。
  項目の順序と各項目の定義は `references/goal-shape.md` の権威内容。
  草案の元になる 2 つの入力スロット、片方が空のときの拒否ルール、各項目が
  持つべき provenance タグは `references/input-floor.md` にある。
  草案を提示する前に、機械的な下限チェック `scripts/goal_lint.py` を通す
  ——構造のみを見る。文章が実際に判定可能に読めるかどうかの判断はしない。
  その後、受理された場合は native Goal を有効化し、それ以外はまだ有効でない
  ことを明示して復旧操作を示す。Codex に未完了 Goal がある場合は
  `/goal clear` 後に再実行する。Codex が `create_goal` を公開していない場合は、
  完全なプロンプトを手動利用できる形で残し、Goal は未有効と伝える。
  Claude Code が `ProposeGoal` を公開していない場合、条件を忠実に短縮できない
  場合、またはホストが拒否したかエラーを返した場合は、完全な手動 `/goal`
  コマンドを 1 つ示し、送信すると既存の Goal が置き換わることを伝える。
  ユーザーに承認を求めた後、承認・拒否・エラーのいずれかをホストが報告するまでは
  承認待ちと伝え、ユーザーが拒否したとホストが報告した場合は未有効と伝えるが、
  どちらの場合も手動コマンドは示さない。

この README は人間向けの概要。このフォルダの `SKILL.md` が実行契約——
SESSION モードと両参照ファイルが読み込まれる出典であり、このファイルはそれを
繰り返さない。

---

## 呼び出し

このスキルは自動では起動しない。セッション終了時に
`loom-workflow:handoff` が選択肢として案内する場合がある。
呼び出せるのはユーザーだけ。

---

## Files

```
goal-create/
├── README.md              <- English README
├── README.ja.md           <- 本ファイル（日本語）
├── README.zh-TW.md        <- 繁體中文 README
├── SKILL.md               <- 実行ファイル（Claude 向け）
├── references/
│   ├── goal-shape.md       <- 4 項目ゴール形状、SESSION の SSOT
│   └── input-floor.md      <- 入力スロット、拒否ルール、基準、provenance タグ
└── scripts/
    └── goal_lint.py        <- SESSION の機械的な下限チェック
```

## 関連スキル

- [loom-workflow:handoff](../handoff/README.ja.md)
- [loom-design:capture-intent](https://github.com/kouko/loom-plugins/blob/main/loom-design/skills/capture-intent/README.md)

実行時の手順: [SKILL.md](SKILL.md).
