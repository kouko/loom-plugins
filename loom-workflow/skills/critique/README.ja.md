# Critique

[Loom](https://github.com/kouko/loom-plugins/blob/main/README.md) / [loom-workflow](../../README.ja.md) / critique

[English](README.md) | **日本語** | [繁體中文](README.zh-TW.md)

> 作り始める前に提案を裁く、2 つのレンズを持つ 1 つの skill：
> `mode: proposal` は list を KEEP / DEFER / DROP に振り分け、
> `mode: complexity` は 1 つの変更を deletion-first で量る。

ユーザーが明示的に呼び出す **gate skill**。plan・backlog・提案された
変更が問題の大きさに見合わないと感じたとき、誰かが動き出す前に
批判的な pass を強制するために呼ぶ。

この README は GitHub でこの skill を読む人間向け。Claude が実際に
ロードする operational ファイルは [`SKILL.md`](SKILL.md)。

---

## なぜこの skill が存在するのか？

失敗モードは 2 つ、根は 1 つ：項目が居場所を勝ち取る仕組みがない。

**寛大な list。** plan を求められると Claude は 7 項目、3 つの選択肢、
実質「全部やる」を優先度で包んだ P0/P1/P2 backlog を出す。多くは
grounding が弱く（「業界標準」「将来への備え」）、必要性も曖昧
（「あると良い」）。押し返しがなければ、その肥大した提案がそのまま
plan になる。

**加算のデフォルト。** どの変更も「何を足すか」で語られ、「何を足さずに
済むか」はまれ、「この変更が何を不要にするか」はさらにまれ。結果として
codebase はエントロピーへ向かう——ファイルが増え、未知の未来のための
柔軟性が増え、誰も頼んでいない行が増える。

`mode: proposal` が前者を、`mode: complexity` が後者を捕まえる。

---

## 動作

**まず mode を選ぶ。** mode を指定すれば、その mode だけを実行する。指定が
なければ、1 つの変更は理由がいくつ付いていても `complexity`、list や plan は
`proposal`。3 つ以上の提案、両方の観点の依頼、または「そもそもやるべきか」を
問い、その理由が未証明で、誤りなら答えが変わる場合は、先に `proposal` を
実行し、生き残った提案それぞれ、またはその単一の変更に `complexity` を
当てて、それぞれに 1 つの統合した結論を出す。それ以外の list 項目は `DEFER` / `DROP` のまま残る。

### mode: proposal

各項目に 2 つの値を与える——**evidence grounding**（`GROUNDED` /
`HEURISTIC-OK` / `SPECULATIVE`）と**必要性**（`ESSENTIAL` /
`SPECULATIVE`）。triage matrix を通して `KEEP`、`KEEP-WITH-CAVEAT`、
`DEFER`、`DROP` に落ちる。再トリガー条件を言語化できない `DEFER` は
`DROP` に落ちるので、保留の山が駐車場にならない。

### mode: complexity

適用の判断から verdict までの手順は
[`references/complexity.md`](references/complexity.md) にある。

verdict は `PROCEED` / `PROCEED-WITH-CAVEAT` / `RESHAPE` / `REJECT` の
いずれか 1 つ。

---

## やらないこと

主張は証拠ではない。不確実性は述べるものであって捏造するものではない。
角を丸めるために `DROP` を `DEFER` に書き換えない。gate をユーザーに
投げ返さない。

対象外：単純な Q&A、行動を伴わない説明の箇条書き、些細な rename、
すでに書かれた diff の縮小、完了前の verification（Loom 変更の外では
`whats-next`、Loom 変更の中ではその station 自身の verification）。

---

## Attribution

`mode: complexity` は MIT ライセンスの上流プロジェクト連鎖
（`reducing-entropy`）に由来する。連鎖の全体、各リンクの寄与、ライセンス
本文は [`NOTICE`](NOTICE) と [`LICENSE`](LICENSE) にある。同梱の 4 つの
mindset は `domain-teams:code-team/standards/` の canonical 版を追随する。

## 関連スキル

- [loom-workflow:second-opinion](../second-opinion/README.ja.md)
- [loom-code:write-plan](https://github.com/kouko/loom-plugins/blob/main/loom-code/skills/write-plan/README.md)

実行時の手順: [SKILL.md](SKILL.md).
