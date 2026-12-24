# loom-workflow

[Loom](https://github.com/kouko/loom-plugins/blob/main/README.md)

skill の詳細は、同じ言語の翻訳がある場合はその版、それ以外は英語版にリンクします。

Read this in: [English](README.md) | **日本語** | [繁體中文](README.zh-TW.md)

> Claude Code と Codex 向けの、Loom の station を取り巻く workflow ツール群：任意の段階的なプロジェクト計画、git memory、repository memory、critique、recap、handoff、1 回のプロジェクト振り返りと複数 session の skill 振り返り、必要な内容を保つ明快な文章、役に立つ chat の図表と推論ページ、second opinion。

**Version**：5.44.0 ・ **Repository**：[kouko/loom-plugins](https://github.com/kouko/loom-plugins) ・ **License**：MIT

## 名前の移行

| 5.9.0 より前 | 5.9.0 以降 | 対象 |
|---|---|---|
| `retro` | `project-retro` | 1 回のプロジェクト開発 session。 |
| `distill-sessions` | `skill-retro` | 選択した過去または現在の session に現れる、読み取り可能な対象 skill の反復的な問題。 |

旧名は呼び出せません。新名を使うには、インストール済み plugin を 5.9.0 に更新してください。両方とも提案のみを出し、変更は別の実装フローで行います。

## 概要

Loom は 1 つの変更を station に沿って運びます：`loom-design` が intent と spec
をまとめ、`loom-code` が plan・build・review・ship を行います。`loom-workflow`
はその station の周りで使うツールを収めています。ツール自体は station
ではありません。それぞれ決まったタイミングで使うか、必要な時に呼び出すもので、
どのツールも名前で直接呼び出せます。

ほとんどのツールは `loom-workflow` 単体のインストールで動きます。
明示的に依頼された外部の code・plan・decision review の実行にも
`loom-code:external-review` が必要です。

## 収録基準（Admission rule）

skill がここに属するのは、station をまたいで作業を調整するか、session
をまたいで状態を運ぶ場合です。複数の plugin から使われているだけでは条件を満たしません。
このルールは新規の収録のみを
gate し、plugin にすでにある utility skill はそのまま残ります。

`project-retro` はユーザーが明示的に承認した例外です。依頼に応じて 1 回の開発 session を
読み取り専用で振り返り、プロジェクトの開発環境の改善点を示します。Loom の station
にも品質 gate にもなりません。

## どのタイミングでどのツールを使うか

必要に応じてツールを選びます。表の各行は、順番に実行する手順ではありません。

| 助けが必要な場面 | ツール | 行うこと |
|---|---|---|
| session をまたぐ段階的な計画が必要 | `roadmap` | 通常の計画文書を作成・再開・更新する。 |
| 提案を実行する前に検討したい | `critique` | 必要な作業か、もっと単純にできるかを判断する。 |
| 会話の途中で現在地を見失った | `recap-state` | 現状を説明し、ユーザーの確認を待つ。 |
| 次に何をする価値があるか相談したい、または Loom の変更の外で作業を完了と伝えようとしている | `whats-next` | 現在の根拠から第一候補と必要な代替案を勧める。完了を伝える前に、成果物の種類ごとの最低限の確認を行う。 |
| 過去の教訓が必要、または新しい教訓を残したい | `loom-memory` | 必要時に参照し、branch を閉じる前に依頼または agent の判断で記録する。station からの固定呼び出しはない。 |
| 外部スキルを比較したい、または手法が足りない | `skill-on-demand` | 必要な手法を取り入れて作業を続ける。 |
| dbt model を書く・編集・レビューする | `dbt-model-style` | 書式と構造を整える。計算ロジックは対象外。 |
| commit・PR 作成・merge を行う | `git-memory` | どの station でも毎回の commit 前、PR 作成時、merge 前に記憶を分類する。 |
| session を終える、または別の session で再開する | `handoff` | 状態を保存し、再開前に保存された状態を検証する。 |
| session から改善点を見つけたい | `project-retro`, `skill-retro` | 1 回の session のプロジェクト改善、または選択した記録の反復的な skill 問題を調べる。提案のみで変更しない。 |
| 別の実行者にレビューを依頼したい | `second-opinion` | 費用とマシン外への送信について承認を得て、別の意見を求める。 |
| 明快な文章や役に立つ図表で説明したい | `loom-visualization`, `loom-interactive-diagram` | 簡潔で必要な内容を保つ chat の返答、表や図、または編集可能な図を作る。 |
| 明示的に目標を作成したい | `goal-create` | session の目標を起草する。名前で呼んだ時のみ動く。 |
| どのツールか分からない | `using-loom-workflow` | 適切なツールへ振り分ける。各ツールは直接呼び出すこともできる。 |

### プロジェクト計画

[roadmap](skills/roadmap/README.md) は任意のルート ROADMAP.md、または指定済みの
既存計画文書を扱います。目標、完了条件、現状、次の行動、未知の点と根拠へのリンクを
残します。助言や作業再開だけで文書を強制作成しません。計画は実装・バックグラウンド実行・
公開・マージの許可ではありません。**旧 map**（`roadmap` が置き換える前の decision map）
は読み取り可能な履歴として残し、変換・書き換え・終了操作を行いません。

## Skills

17 skills：16 個のツールと任意のルーター 1 個。

| Skill | 役割 |
|---|---|
| [`using-loom-workflow`](skills/using-loom-workflow/README.md) | 任意のルーター：広い・曖昧な依頼に合うツールを選び、その手順を読み込む。各ツールは引き続き直接呼び出せる。 |
| [`roadmap`](skills/roadmap/README.md) | 通常の計画文書を作成・再開・更新する。 |
| [`critique`](skills/critique/README.ja.md) | 作る前に提案を裁く：`mode: proposal` は list や plan を KEEP / DEFER / DROP に振り分け、`mode: complexity` は 1 つの具体的変更を deletion-first で量る。 |
| [`recap-state`](skills/recap-state/README.ja.md) | 作業が今どこにあるかを session 内で recap し、確認のために一度止まる。組み込みの `/recap`（away-summary）とは別物。 |
| [`whats-next`](skills/whats-next/README.ja.md) | 根拠のある次の行動を 1 つ勧め、必要な代替案を示す。現在の作業の承認範囲を保つ。Loom の変更の外で作業を完了と伝える前に、最低限の確認を行う。 |
| [`loom-memory`](skills/loom-memory/README.md) | commit された memory store 内の、リポジトリの永続的な教訓を参照・記録・照合・廃止する。 |
| [`skill-on-demand`](skills/skill-on-demand/README.md) | 依頼または既存の能力で足りない具体的な作業に対し、タスクと分野から外部スキルを検索・比較・選読します。通常の作業はローカルで進めます。所定の公開語と固定版の文書を使い、オフライン、手動のみ、参照元の制限を守ります。動的読み取りは明示依頼時のみです。Python 3 リーダーは一時コピーを削除し、外部コードの実行やインストールは行いません。専門的な実行と検収は選んだスキルまたは元の作業が担当します。 |
| [`dbt-model-style`](skills/dbt-model-style/README.md) | dbt model を書く・編集する・review する時に、dbt + Redshift の style と structure（CTE の役割、zero-logic な final CTE、命名、comment）を適用する。計算ロジックは対象外。 |
| [`git-memory`](skills/git-memory/README.md) | 毎回の `git commit`・`gh pr create`・`gh pr merge` の前に Decision・Learning・Gotcha の memory を分類する。過去の Git 上の決定の理由も呼び出せる。 |
| [`handoff`](skills/handoff/README.ja.md) | session 状態を `.claude/handoffs/` の HANDOFF ファイルに保存し、あるいは新しい session でそこから再開する。 |
| [`skill-retro`](skills/skill-retro/README.ja.md) | 選択した過去または現在の Claude Code と Codex の session のスナップショットを、読み取り可能な対象 skill の原文や関連 plugin 統合と照合し、出典付きの提案を示す。取得後のイベントを除外し、原文のローカルインストールは不要。異なる 2 session で提案に昇格し、1 session は保留。変更は適用しない。 |
| [`project-retro`](skills/project-retro/README.md) | 依頼に応じて現在または指定された 1 回の開発 session を読み取り専用で振り返り、出典をたどれるプロジェクト改善案を示す。skill の問題は候補として分け、ファイルは変更しない。 |
| [`second-opinion`](skills/second-opinion/README.ja.md) | 明示的に依頼された code・plan・decision の外部 review を `loom-code:external-review` に渡し、元の review 基準を保つ。別の model tier・effort・ベンダーから自由形式の second opinion も取れる。費用の発生やマシン外への送信には承認が必要。 |
| [`loom-visualization`](skills/loom-visualization/README.md) | coding chat で、必要な文脈と検証範囲を保ちながら明快で簡潔な文章を書く。比較・フロー・判断・状態遷移・推論の連鎖に役立つ table・ASCII 図・Mermaid を使い、推論ページ mode では既存の推論を自己完結型ページに描く。共通の plain-language reference と会話場面の表、ソフトウェア・デザイン・ビジネスの表集も利用できる。Obsidian ノートや成果物の執筆規約には適用しない。 |
| [`loom-interactive-diagram`](skills/loom-interactive-diagram/README.md) | Loom の変更や単独の議論で、外部エディタで編集できる draw.io 図を作成・検証する。既存の外部図を編集する前に、プロジェクトへコピーするか確認する。 |
| [`loom-herdr`](skills/loom-herdr/README.md) | herdr の pane・agent・会話を操作する。インストール済み herdr 自身の手順を読み込み、開いている pane をまたぐ会話検索、主導する agent 間の会話、Codex sandbox の補助を加える。herdr を名指しした時のみ選ばれる。 |
| [`goal-create`](skills/goal-create/README.ja.md) | 名前で呼んだ時のみ動く。SESSION は会話の根拠や確認済み intent/spec から 4 項目の goal prompt を起草し、ホストに受理された場合に有効化し、それ以外は正直な復旧操作を示す。Loom のフロー自体は実行しない。 |

Loom の契約で数えるツールはこのうち 9 個です。`goal-create`、`dbt-model-style`、
`project-retro` は `standalone: true` と記され、Loom フローの対象外です。
独立した助言用の `whats-next`、`loom-herdr`、`loom-memory`、`skill-on-demand`、ルーターは契約に含まれませんが、
その skill ファイルは機構の総数に数えられます。

## Repository 構成

```
loom-workflow/
├── .claude-plugin/
│   └── plugin.json
├── .codex-plugin/
│   └── plugin.json
├── docs/                  ガバナンス、監査、テレメトリ、設計メモ
├── hooks/
│   ├── hooks.json         UserPromptSubmit のカードと Write/Edit 後の skill フォルダ構成チェック、host memory リマインダー
│   ├── memory-mirror-reminder PostToolUse の host memory ノートを loom-memory で分類させるリマインダー
│   └── visualization-card loom-visualization の UserPromptSubmit visualization card
├── scripts/               plugin レベルのテストと構成チェック
├── skills/
│   ├── critique/
│   ├── dbt-model-style/
│   ├── roadmap/
│   ├── git-memory/
│   ├── goal-create/
│   ├── handoff/
│   ├── loom-herdr/
│   ├── loom-memory/
│   ├── loom-visualization/
│   ├── project-retro/
│   ├── recap-state/
│   ├── second-opinion/
│   ├── skill-on-demand/
│   ├── skill-retro/
│   ├── using-loom-workflow/
│   └── whats-next/
├── tests/                 git-memory・loom-memory・loom-visualization・retro のテスト
├── CHANGELOG.md
├── README.md
├── README.ja.md           (このファイル)
└── README.zh-TW.md
```

## インストール

このリポジトリは `loom` という名前の plugin marketplace です。`loom-workflow`
は単体でインストールできます。明示的に依頼された外部 review を使う場合は
`loom-code` も追加してください。

### Claude Code

```sh
claude plugin marketplace add https://github.com/kouko/loom-plugins.git
claude plugin install loom-workflow@loom
```

### Codex

```sh
codex plugin marketplace add https://github.com/kouko/loom-plugins.git
codex plugin add loom-workflow@loom
```

Codex では loom-visualization の visualization card を plugin の UserPromptSubmit hook で、メッセージを送るたびに届ける。Codex がこの hook を走らせるのは、plugin の hook を確認して信頼した後だけ。以前のバージョンで信頼済みでも、hook のイベントが変わったため、もう一度確認して信頼する。

### Antigravity CLI

repo を clone し、`loom-code` を先にインストールする。`critique`・
`skill-retro` が loom-code を参照する。インストール前に `agy plugin list` で
Claude Code から取り込まれた同名の plugin がないか確認する。install はその取り込み済みの
コピーを置き換え、後の `agy plugin uninstall` はそれを削除する。

```bash
git clone https://github.com/kouko/loom-plugins.git
cd loom-plugins
agy plugin install ./loom-code
agy plugin install ./loom-workflow
```

使うときは、プロジェクトのディレクトリでプロジェクトを絶対パスで workspace に追加して
`agy` を起動する：`agy --add-dir "$PWD"`（対話）または
`agy --add-dir "$PWD" -p "..."`（print モード）。agy 1.2.2 は `.` のような相対パスを
受け付けない。`--add-dir` がないと print モード（`agy -p`）では agy は workspace を
持たないため、loom の kickoff defaults が読み込まれず、agent がプロジェクトの外で
作業することがある。対話モードでも指定する。

hook が走るのは `agy` CLI だけで、Antigravity のデスクトップアプリや IDE では走らない。
agy では loom-visualization の visualization card を plugin rule として届けるため、常に有効になる。

### OpenCode

OpenCode v2（2.0.18 で確認。CLI でインストールした plugin は TUI でも読み込まれる）は GitHub から plugin をインストールします。`loom-code` を先にインストールしてください：`opencode plugin add 'github:kouko/loom-plugins#main::path:loom-code'`。

```sh
opencode plugin add 'github:kouko/loom-plugins#main::path:loom-workflow'
opencode plugin list
```

その後 OpenCode を再起動します（`opencode service restart`）。再起動するまで、`opencode plugin list` には一部の plugin しか出ないことがあります。

OpenCode の TUI（2.0.18–2.0.20）には plugin をインストールする項目がありません。`plugin add` の代わりに、同じ spec を `opencode.json`（`plugin add` が OpenCode の設定フォルダ `~/.config/opencode/` に書き込むファイル）の `plugins` リストに追加することもできます。更新するには、`plugin add` や `plugin update` を再実行しても何も起きません（OpenCode 2.0.18 は `already configured` / `No plugin updates available` と答え、branch 指定はキャッシュ済みのコピーを再利用します）。plugin を削除し、commit に固定して追加し直し、OpenCode を再起動してください：`opencode plugin remove 'github:kouko/loom-plugins#main::path:<plugin>'`（追加したときの spec そのままです。plugin 名だけでは `not configured` と返ります）、続けて `opencode plugin add 'github:kouko/loom-plugins#<commit>::path:<plugin>'`。

skill は `loom-workflow:<skill>` として提供されます。loom はコマンド `/loom-workflow:using-loom-workflow` で始めます。`/loom-workflow:handoff`、`/loom-workflow:recap-state`、`/loom-workflow:roadmap`、`/loom-workflow:goal-create`、`/loom-workflow:project-retro`、`/loom-workflow:whats-next` もコマンドで、いずれも skill としても引き続き提供されます。

OpenCode では、visualization card とスキルフォルダのルールが plugin の v2 hook で動きます。

OpenCode での制限は次のとおりです。

- バックグラウンドサービスの起動直後は、plugin が `opencode plugin list` に現れるまで最大 40 秒ほどかかることがあります。
- loom-code の subagent は、plugin キャッシュにある loom のファイルを読むときに `external_directory` の許可プロンプトで止まることがあります。`opencode run --auto` も subagent のセッションには効きません。loom の plugin ディレクトリの読み取りを許可してください。
- `--auto` なしの `opencode run` は最初の許可プロンプトかモデルからの質問で止まるため、長い loom の実行は TUI から行ってください。
- OpenCode はプロジェクト外のシェルコマンドの前に確認しないため、モデルがマシンを変更することがあります（観測例：システム全体への `pip install --break-system-packages`）。コマンドを確認するか、OpenCode の許可設定を厳しくしてください。
- OpenCode のデスクトップアプリと IDE 連携は対象外です。
- plugin を使うのに Node は不要です。

### 毎ターンのリマインダーが届かない環境

Claude Code、Codex、OpenCode では、`loom-workflow` が loom-visualization の visualization card
（ユーザーの言語で返答、結論を先に、平易な言葉、必要な文脈と検証範囲、役に立つ表や図）を
UserPromptSubmit hook で、メッセージを送るたびに agent に届ける。1 ターンあたり最大 181 語
（英語）増える。次の環境には届かない：

- Codex の IDE 拡張と Codex アプリ
- Antigravity のデスクトップアプリや IDE（plugin の hook と rule は `agy` CLI でしか動かない）
- `loom-workflow` なしで `loom-code` だけをインストールした場合：カードは `loom-workflow` にしか入っていない

## 使い方

`whats-next` を名前で呼ぶか、「次は何をすべき？」と相談します。障害や新しい
根拠で方針を見直す時、または承認済みの実行可能な作業が残るのに助言だけで終える前にも
選択できます。選んだ承認済み行動は同じターンに開始し、助言のみの明示的な依頼では実行しません。承認済みの計画が有効なら、
助言のために繰り返し中断しません。Loom の変更の外で作業を完了と伝える前には、
成果物の種類ごとの最低限の確認を行い、実行した確認と、省略または簡略化した確認を
報告します。進行中の Loom の変更に含まれる作業では、そのステーション自身の検証が完了を
判断します。助言は新たな権限を与えず、実行と必要な
承認は元のフローが担当します。`recap-state` のような現状確認の停止は必須では
ありません。選択可能であることは、インストール済み host での自動起動保証ではありません。

`loom-workflow` は slash command を同梱していません。自然言語で依頼するか、skill
を名前で指定してください。`goal-create` は名前で呼んだ時だけ動きます。例：

```
「この 12 項目の plan を critique して」       → critique（proposal）
「そもそも作るべきか」/「作り込みすぎ？」       → critique（complexity）
「これから commit する」                       → git-memory
「段階的なプロジェクト計画を作る」           → roadmap
「wrap up」/「save state」                     → handoff
「今どこだっけ」/「今の進捗を振り返って」         → recap-state
「開発の進め方を振り返って改善点を探して」       → project-retro
「別のモデルのセカンドオピニオンが欲しい」      → second-opinion
「別のモデルに聞いて」                          → second-opinion
```

## 開発

リポジトリのルートで、パッケージのテストスイート全体を分離環境で実行します：

```sh
uv run --isolated --with-requirements requirements-package-tests.lock python scripts/run_package_tests.py --loom-family -q
```

## 由来

- `loom-workflow` は `monkey-skills` で開発され、このリポジトリに切り出されました。
  manifest 内の homepage と repository の URL は、今もその出自を指しています。
  `dev-workflow` を hard-cut rename で置き換えたため、custom reference は
  `loom-workflow:<skill>` を使います。
- `loom-memory` は、独立 plugin の廃止に伴いこの plugin に加わりました。
- `skill-creator-advance`・`skill-refactor`・`skill-tuning`・`skill-judge` は
  `skill-dev-toolkit` へ移転しました。元の設計理由は
  [`docs/skill-evolution-architecture.md`](docs/skill-evolution-architecture.md) にアーカイブされています。

## License

MIT。[LICENSE](https://github.com/kouko/loom-plugins/blob/main/LICENSE) 参照。`critique` の `mode: complexity` は joshuadavidthomas の
MIT-licensed な
[`reducing-entropy`](https://github.com/joshuadavidthomas/agent-skills/tree/main/skills/reducing-entropy)
に由来し、その `LICENSE` と `NOTICE` ファイルが copyright chain を保持しています。
