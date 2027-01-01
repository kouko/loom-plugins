# loom-design

[Loom](https://github.com/kouko/loom-plugins/blob/main/README.md)

skill の詳細は、同じ言語の翻訳がある場合はその版、それ以外は英語版にリンクします。

> **Loom フローの入口：2 つのステーションが漠然としたアイデアを確認済みの
> intent に変え、設計が要る変更ならさらに spec に変える。5 つのツールが
> プロダクトの原則、ビジュアルシステム、アーキテクチャ、設計調査、プロトタイプ探索を支援する。** loom-design は下書きを
> 書くだけで、採点はしない。ここで作ったものへの verdict はすべて
> `loom-code:closing-review` が、下書きを書いていない agent の手で下す。

**Version**: 2.50.0 — 7 skills + 任意のルーター 1 個。リリースは
[CHANGELOG.md](CHANGELOG.md) を参照。
**Languages**: [English](README.md) | [日本語](README.ja.md) | [繁體中文](README.zh-TW.md)
**Repository**: [kouko/loom-plugins](https://github.com/kouko/loom-plugins)

---

## フロー

```mermaid
flowchart TD
    intent["① 解決する問題を確認<br/>capture-intent"]
    design{"設計が必要？"}
    spec["設計をまとめる<br/>write-spec<br/>② プロダクトの振る舞いのみ確認"]
    check{"事前レビューが必要？"}
    review["設計をレビュー<br/>closing-review"]
    plan["作業を計画<br/>write-plan"]

    intent --> design
    design -->|"必要"| spec
    design -->|"不要"| plan
    spec --> check
    check -->|"必要"| review
    check -->|"不要"| plan
    review -->|"検証に合格"| plan
```

図のレビューと計画は `loom-code` が担当し、それ以外は `loom-design` が担当します。

- **① Intent** — `capture-intent` は求める結果がはっきりするまでだけ
  ヒアリングし、`docs/loom/intent/<change-id>.md` を書き、ユーザーの言葉で
  言い直して yes を待つ。引き渡し先は intent の `needs-design:` 行で決まる：
  `yes` なら `write-spec` へ、`no` なら `loom-code:write-plan` へ直接。
- **② Specification** — `write-spec` は確認済みの intent を
  `docs/loom/<change-id>/spec.md` にする。`kind: product` の変更では目に
  見える振る舞いを平易な言葉で読み返し、yes を記録する。engineering の
  変更はここで止まらない。spec が `pre-build-review: required` を宣言した
  ときは、計画の前に `loom-code:closing-review` で fresh-context の
  `spec+adversarial` reviewer 1 人の review を受ける。そうでなければ
  `loom-code:write-plan` へ直接進む。
- **ツール** — `product-principles`・`design-system`・`architecture-design` は頼まれたときに
  動き、それぞれプロジェクトのルートに常設ドキュメントを 1 つ書く。フローの段階
  ではない。
- **プロトタイプ** — `prototype` は、重要な設計判断に操作による比較が役立つとき、または新しいアイデアが追求に値するかをコンセプトプロトタイプで判断するとき、
  description から独立して選択できる。必須の段階ではなく、既存ステーション間の引き渡しは変わらない。

## Skills

| Skill | 種類 | 生成物 | 役割 |
|---|---|---|---|
| [`capture-intent`](skills/capture-intent/README.md) | ステーション | `docs/loom/intent/<change-id>.md` | 変更の intent をヒアリングし、書き、確認する（決定ポイント ①）。 |
| [`write-spec`](skills/write-spec/README.md) | ステーション | `docs/loom/<change-id>/spec.md` | 確認済みの intent から要件、設計上の決定、現状の証拠、UI flows を書く（決定ポイント ②、product のみ）。 |
| [`product-principles`](skills/product-principles/README.md) | ツール | `PRINCIPLES.md` | プロダクトの常設の原則を ratify する：順序付きの Non-negotiables 3 件以上と `ratified-by: <name> <date>` の行。 |
| [`design-system`](skills/design-system/README.md) | ツール | `DESIGN.md` | UI を持つプロダクトのビジュアルシステムを ratify する：色・タイポグラフィ・余白・形状・コンポーネントの token。 |
| [`architecture-design`](skills/architecture-design/README.md) | ツール | `ARCHITECTURE.md` | ユーザーと一緒にプロジェクトのアーキテクチャを設計する：モジュール境界・技術選定・フォルダ構成・CI ステージ。その後、各ルールをガードテストで裏付ける。 |
| [`design-research`](skills/design-research/README.md) | ツール | 調査記録 | 設計判断に影響する証拠の不足を調べ、選択肢を比較し、結果を元のタスクに戻す。 |
| [`prototype`](skills/prototype/README.md) | ツール | 隔離されたプロトタイプ | 操作による探索が有用か判断し、ロジックや UI の選択肢を比較する。新しいアイデアを使い捨てのコンセプトプロトタイプで判断することもできる。プロトタイプを本番コードへ持ち込まない。 |
| [`using-loom-design`](skills/using-loom-design/README.md) | ルーター | — | 任意：プロダクト定義に関する幅広い依頼を既存のプロダクト定義用 6 skills のどれかに振り分ける。`prototype` は独立して選択できる。前提条件ではなく、各 skill は直接呼び出せる。 |

**常設ドキュメント。** リポジトリに ratify 済みの `PRINCIPLES.md` が無い
間は、`kind: product` の変更を loom-code の checker
（`standing.product-principles-reject`）が受け付けない。そのときは
`capture-intent` が決定ポイント ① の中で同じ原則のヒアリングを行う。
`DESIGN.md` はどのステーションでも変更を止めない。`write-spec` は
`DESIGN.md` があれば UI flows の語彙として読む。どちらのツールも、
ユーザー自身の yes なしに `ratified-by:` の行を書かない。

## ユーザーに尋ねること

1 つの変更には予定された決定ポイントが 3 つある。最初の 2 つが loom-design の担当：

1. **① これがやりたいことですか？** — `capture-intent` で。言い直した
   intent に、取り消しにくい選択をその結果の形で織り込む —
   engineering の変更ならここで、product の変更なら ② で（spec を書かないならここで）。
   `status: confirmed` でない intent は下流のどこも受け取らない。
2. **② X をすると Y が見える、で合っていますか？** — `write-spec` で、
   product の変更のときだけ。その product の取り消しにくい選択もここで
   尋ねる。`confirmed-behavior:` として記録される。
3. **③ うまくいきましたか？** — フローの最後、`loom-code` で。各
   Acceptance 行をどう試したかを示すレポートを通して。

これら以外でユーザーに尋ねるのは、次の場合だけ。望む結果、目に見える振る舞い、
または確認済みの要件を変える選択がまだ決まっていないか、新しい事実によって
そうした選択を（以前に確認したものでも）置き換えることになる場合。ユーザーが
まだ与えていない許可が必要な場合（安全対策を弱める場合を含む）。現在の
ステーションの手順が尋ねるよう定めている場合。質問ではコードではなく、結果として
何が起こるかを説明する。

タスクの分け方、review の仕組み、検証の方法がユーザーに尋ねられることはない。

## loom-code との関係

loom-design には `loom-code` が必要：

- **loom-code のテンプレートを自前のコピーで持つ。** loom-design は
  `loom-code` の contract package を書かず、実行時にその中のファイルも
  読まない。skill が埋めるテンプレートはローカルのコピーで、リポジトリの
  テストが各コピーと loom-code の原本の一致を保つ。`plugin.json` は引き続き
  `requires-contract: ">=2.1"` を宣言し、`loom-code:write-plan` が計画前に
  intent チェックを実行する。
- **verdict は loom-code が下す。** 計画前の spec review も最後の
  closing review も `loom-code:closing-review` で fresh-context の reviewer が行う。
  loom-design は checker のルール名を挙げるだけで、実行はしない。
- **loom-code に引き渡す。** loom-design を抜ける先は `loom-code:write-plan`
  で、`needs-design: no` のときは `capture-intent` から、それ以外は
  `write-spec` から入る。loom-design が入っていなければ、`write-plan` が
  決定ポイント ① を自分で行う。

plugin 同士は `loom-design:write-spec` のような plugin 名付き skill 名と、
プロジェクト自身の `docs/loom/` の artifact だけで繋がる。

## インストール

このリポジトリは `loom` という名前の plugin marketplace。loom-design には
`loom-code` が必要なので、一緒にインストールする。

### Claude Code

```sh
claude plugin marketplace add https://github.com/kouko/loom-plugins.git
claude plugin install loom-code@loom
claude plugin install loom-design@loom
```

### Codex

```sh
codex plugin marketplace add https://github.com/kouko/loom-plugins.git
codex plugin add loom-code@loom
codex plugin add loom-design@loom
```

### Antigravity CLI

repo を clone し、`loom-code` を先にインストールする。

```bash
git clone https://github.com/kouko/loom-plugins.git
cd loom-plugins
agy plugin install ./loom-code
agy plugin install ./loom-design
```

使うときは、プロジェクトのディレクトリでプロジェクトを絶対パスで workspace に追加して
`agy` を起動する：`agy --add-dir "$PWD"`（対話）または
`agy --add-dir "$PWD" -p "..."`（print モード）。agy 1.2.2 は `.` のような相対パスを
受け付けない。`--add-dir` がないと print モード（`agy -p`）では agy は workspace を
持たないため、loom の kickoff defaults が読み込まれず、agent がプロジェクトの外で
作業することがある。対話モードでも指定する。

loom-design 自体は hook を持たない。loom-code の hook が走るのは `agy` CLI だけで、
Antigravity のデスクトップアプリや IDE では走らない。

### OpenCode

OpenCode v2（2.0.18 で確認。CLI でインストールした plugin は TUI でも読み込まれる）は GitHub から plugin をインストールする。`loom-code` を先にインストールする：`opencode plugin add 'github:kouko/loom-plugins#main::path:loom-code'`。

```sh
opencode plugin add 'github:kouko/loom-plugins#main::path:loom-design'
opencode plugin list
```

その後 OpenCode を再起動する（`opencode service restart`）。再起動するまで、`opencode plugin list` には一部の plugin しか出ないことがある。

OpenCode の TUI（2.0.18–2.0.20）には plugin をインストールする項目はない。`plugin add` の代わりに、同じ spec を `opencode.json`（`plugin add` が OpenCode の設定フォルダ `~/.config/opencode/` に書き込むファイル）の `plugins` リストに追加してもよい。更新するには、`plugin add` や `plugin update` を再実行しても何も起きない（OpenCode 2.0.18 は `already configured` / `No plugin updates available` と答え、branch 指定はキャッシュ済みのコピーを再利用する）。plugin を削除し、commit に固定して追加し直し、OpenCode を再起動する：`opencode plugin remove 'github:kouko/loom-plugins#main::path:<plugin>'`（追加したときの spec そのまま。plugin 名だけでは `not configured` と返る）、続けて `opencode plugin add 'github:kouko/loom-plugins#<commit>::path:<plugin>'`。

skill は `loom-design:<skill>` として提供される。loom はコマンド `/loom-design:using-loom-design` で始める（skill としても引き続き提供される）。

OpenCode での制限：

- バックグラウンドサービスの起動直後は、plugin が `opencode plugin list` に現れるまで最大 40 秒ほどかかることがある。
- loom-code の subagent は、plugin キャッシュにある loom のファイルを読むときに `external_directory` の許可プロンプトで止まることがある。`opencode run --auto` も subagent のセッションには効かない。loom の plugin ディレクトリの読み取りを許可する。
- `--auto` なしの `opencode run` は最初の許可プロンプトかモデルからの質問で止まるため、長い loom の実行は TUI から行う。
- OpenCode はプロジェクト外のシェルコマンドの前に確認しないため、モデルがマシンを変更することがある（観測例：システム全体への `pip install --break-system-packages`）。コマンドを確認するか、OpenCode の許可設定を厳しくする。
- OpenCode のデスクトップアプリと IDE 連携は対象外。
- plugin を使うのに Node は不要。

## テスト

```sh
python3 -m pytest loom-design/tests/
```

1 回の実行で `interface/`・`principles/`・`spec/` の各ディレクトリを
収集する。`tests/pytest.ini` が `--import-mode=importlib` を設定し、
同名の test モジュールが並存できるようにしている。3 つの plugin すべての
パッケージテストは、リポジトリのルートから実行する：

```sh
uv run --isolated --with-requirements requirements-package-tests.lock python scripts/run_package_tests.py --loom-family -q
```

## 由来

loom-design は `monkey-skills` リポジトリで開発され、このリポジトリに
切り出された。`plugin.json` の `homepage` と `repository` は今もその
歴史的な出自を指している。

## ライセンス

MIT。[LICENSE](https://github.com/kouko/loom-plugins/blob/main/LICENSE) を参照。
