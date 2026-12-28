# loom-design

[Loom](https://github.com/kouko/loom-plugins/blob/main/README.md)

技能詳細頁有同語言翻譯時連至該版本，其餘連至英文版。

> **Loom 流程的入口：兩個站把粗略的想法變成確認過的 intent，變更需要設計時
> 再變成一份 spec；五個工具支援產品原則、視覺系統、架構、設計研究與原型探索。** loom-design 只寫
> 草稿，不打分數。這裡產出的東西一律由 `loom-code:closing-review` 下 verdict，而且
> 下判斷的 agent 不是寫草稿的那一個。

**Version**: 2.42.2 — 7 個 skill + 1 個可選入口路由。版本資訊見
[CHANGELOG.md](CHANGELOG.md)。
**Languages**: [English](README.md) | [日本語](README.ja.md) | [繁體中文](README.zh-TW.md)
**Repository**: [kouko/loom-plugins](https://github.com/kouko/loom-plugins)

---

## 流程

```mermaid
flowchart TD
    intent["① 確認要解決的問題<br/>capture-intent"]
    design{"需要設計？"}
    spec["寫出設計<br/>write-spec<br/>② 僅確認產品可見行為"]
    check{"需要事前審查？"}
    review["審查設計<br/>closing-review"]
    plan["規劃工作<br/>write-plan"]

    intent --> design
    design -->|"需要"| spec
    design -->|"不需要"| plan
    spec --> check
    check -->|"需要"| review
    check -->|"不需要"| plan
    review -->|"檢查通過"| plan
```

圖中的審查與規劃由 `loom-code` 負責，其餘由 `loom-design` 負責。

- **① Intent** — `capture-intent` 只訪談到想要的結果清楚為止，寫下
  `docs/loom/intent/<change-id>.md`，用使用者的話覆述一次，然後等一個 yes。
  接著依 intent 的 `needs-design:` 行交棒：`yes` 交給 `write-spec`，`no`
  直接交給 `loom-code:write-plan`。
- **② Specification** — `write-spec` 把確認過的 intent 寫成
  `docs/loom/<change-id>/spec.md`。`kind: product` 的變更會用白話把看得見的
  行為讀回去並記下 yes；engineering 變更不在這裡停。spec 宣告
  `pre-build-review: required` 時，規劃前先交給 `loom-code:closing-review`，由一位
  fresh-context 的 `spec+adversarial` reviewer 審一次；否則直接交給
  `loom-code:write-plan`。
- **工具** — `product-principles`、`design-system` 與 `architecture-design` 是你叫它才跑，各自在
  專案根目錄寫一份常設文件。它們不是流程裡的步驟。
- **原型** — 若實際操作比較有助於釐清重要設計決策，或想用概念原型（concept prototype）判斷新點子是否值得追求，可依 description 獨立選用
  `prototype`。它不是必經步驟，也不改變現有站點間的交棒。

## Skills

| Skill | 類型 | 產物 | 角色 |
|---|---|---|---|
| [`capture-intent`](skills/capture-intent/README.md) | 站 | `docs/loom/intent/<change-id>.md` | 訪談、寫下並確認一個變更的 intent（決策點 ①）。 |
| [`write-spec`](skills/write-spec/README.md) | 站 | `docs/loom/<change-id>/spec.md` | 從確認過的 intent 寫出需求、設計決策、現狀證據與 UI flows（決策點 ②，僅 product）。 |
| [`product-principles`](skills/product-principles/README.md) | 工具 | `PRINCIPLES.md` | Ratify 產品的常設原則：至少三條有順序的 Non-negotiables，以及一行 `ratified-by: <name> <date>`。 |
| [`design-system`](skills/design-system/README.md) | 工具 | `DESIGN.md` | Ratify 有 UI 的產品的視覺系統：顏色、字級、間距、形狀與元件 token。 |
| [`architecture-design`](skills/architecture-design/README.md) | 工具 | `ARCHITECTURE.md` | 和使用者一起設計專案架構：模組邊界、技術選型、資料夾結構、CI 階段，再用守護測試撐住每條規則。 |
| [`design-research`](skills/design-research/README.md) | 工具 | 研究紀錄 | 針對會影響設計決策的證據缺口研究、比較方案，再將發現帶回原任務。 |
| [`prototype`](skills/prototype/README.md) | 工具 | 隔離的原型 | 判斷互動探索是否值得，再比較邏輯或介面方案，或做用完即丟的概念原型判斷新點子；原型不直接進入正式程式碼。 |
| [`using-loom-design`](skills/using-loom-design/README.md) | 入口路由 | — | 可選：把較廣泛的產品定義請求分派給原有六個產品定義 skill 之一；`prototype` 可獨立選用。不是前置條件；每個 skill 都能直接呼叫。 |

**常設文件。** 只要 repo 裡沒有 ratify 過的 `PRINCIPLES.md`，`kind: product`
的變更就會被 loom-code 的 checker（`standing.product-principles-reject`）
拒收；這時 `capture-intent` 會在決策點 ① 裡跑同一套原則訪談。`DESIGN.md`
在任何一站都不擋變更；`write-spec` 在它存在時讀它，當作 UI flows 的用語。
兩個工具都不會在使用者親口說 yes 之前寫上 `ratified-by:` 行。

## 會問使用者什麼

一次變更有三個預定決策點，前兩個歸 loom-design：

1. **① 這是你要的嗎？** — 在 `capture-intent`：覆述後的 intent，任何難以
   反悔的選擇都用「之後就會怎樣」的後果形式併進來 —— engineering 變更在這裡，
   product 變更在 ②（不寫 spec 時在這裡）。下游沒有任何一站會收
   非 `status: confirmed` 的 intent。
2. **② 你做 X 就會看到 Y，對嗎？** — 在 `write-spec`，只在 product 變更問；
   該 product 難以反悔的選擇也在這裡一起問；答案記成 `confirmed-behavior:`。
3. **③ 做到了嗎？** — 在流程最後的 `loom-code`，透過一份說明每條
   Acceptance 怎麼試過的報告。

在它們之外，只有這些情況才會問使用者：會改變使用者要的結果、可見行為或已確認需求的
選擇還沒決定，或新的事實會讓這類已做的選擇被更換，即使以前確認過；某個動作需要
使用者尚未給予的授權，包括削弱防護；或目前這一站的程序要求詢問。提問一律說明後果，
不談程式碼。

任務怎麼切、review 怎麼跑、怎麼驗證，都不會拿去問使用者。

## 與 loom-code 的關係

loom-design 需要 `loom-code`：

- **它帶著 loom-code 範本的自有複本。** loom-design 絕不寫 `loom-code` 的
  contract package，執行時也不讀它裡面的任何檔案：skill 填寫的範本都是本地
  複本，由一支 repo 測試確保每份複本與 loom-code 原版一致。`plugin.json`
  仍宣告 `requires-contract: ">=2.1"`，而 `loom-code:write-plan` 會在規劃前
  跑 intent 檢查。
- **它的 verdict 由 loom-code 下。** 規劃前的 spec review 與最後的 closing
  review 都在 `loom-code:closing-review` 由 fresh-context reviewer 進行；
  loom-design 只點名 checker 規則，從不執行它們。
- **它交棒給 loom-code。** 流程離開 loom-design 都在 `loom-code:write-plan`：
  `needs-design: no` 時從 `capture-intent` 離開，否則從 `write-spec` 離開。
  沒裝 loom-design 時，`write-plan` 會自己跑決策點 ①。

plugin 之間只透過帶 plugin 名的 skill 名稱（例如 `loom-design:write-spec`）
以及專案自己的 `docs/loom/` 產物相接。

## 安裝

這個 repo 是一個名為 `loom` 的 plugin marketplace。loom-design 需要
`loom-code`，請一起安裝。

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

從 repo 的 clone 安裝，先裝 `loom-code`：

```bash
git clone https://github.com/kouko/loom-plugins.git
cd loom-plugins
agy plugin install ./loom-code
agy plugin install ./loom-design
```

使用時，在專案目錄啟動 `agy` 並以絕對路徑把專案加為 workspace：
`agy --add-dir "$PWD"`（互動）或 `agy --add-dir "$PWD" -p "..."`（print 模式）；
agy 1.2.2 不接受 `.` 這類相對路徑。沒有 `--add-dir` 時，print 模式（`agy -p`）
不會掛上 workspace，loom 的 kickoff defaults 不會載入，agent 也可能在專案外動作；
互動模式也請一併指定。

loom-design 本身沒有 hook；loom-code 的 hook 只在 `agy` CLI 執行，Antigravity
桌面 app 與 IDE 裡不會執行。

### OpenCode

OpenCode v2（已在 2.0.18 驗證；從 CLI 安裝的 plugin 在 TUI 裡也會載入）從 GitHub 安裝 plugin。先安裝 `loom-code`：`opencode plugin add 'github:kouko/loom-plugins#main::path:loom-code'`。

```sh
opencode plugin add 'github:kouko/loom-plugins#main::path:loom-design'
opencode plugin list
```

接著重啟 OpenCode（`opencode service restart`）；重啟之前，`opencode plugin list` 可能只列出部分 plugin。

OpenCode 的 TUI（2.0.18–2.0.20）沒有安裝 plugin 的選項；除了 `plugin add`，也可以把同一個 spec 加進 `opencode.json`（`plugin add` 寫入 OpenCode 設定資料夾 `~/.config/opencode/` 的那個檔案）的 `plugins` 清單。更新時，重跑 `plugin add` 或 `plugin update` 都不會有作用（OpenCode 2.0.18 回應 `already configured` / `No plugin updates available`，且 branch 指定會沿用快取副本）。請先移除 plugin，再固定到某個 commit 重新加入，並重啟 OpenCode：`opencode plugin remove 'github:kouko/loom-plugins#main::path:<plugin>'`（要用加入時的完整 spec；只寫 plugin 名稱會回應 `not configured`），接著 `opencode plugin add 'github:kouko/loom-plugins#<commit>::path:<plugin>'`。

skill 以 `loom-design:<skill>` 提供。以指令 `/loom-design:using-loom-design` 開始使用 loom（它同時仍是 skill）。

OpenCode 的限制：

- 背景服務剛啟動時，plugin 最多約 40 秒才會出現在 `opencode plugin list`。
- loom-code 的 subagent 從 plugin 快取讀取 loom 自己的檔案時，可能停在 `external_directory` 權限提示；`opencode run --auto` 也不涵蓋 subagent 的 session。請允許讀取 loom 的 plugin 目錄。
- 不加 `--auto` 的 `opencode run` 會停在第一個權限提示或模型提問，長時間的 loom 執行請從 TUI 進行。
- OpenCode 在專案以外執行 shell 指令前不會詢問，模型可能改動整台機器（實測：系統層級的 `pip install --break-system-packages`）；請檢查它的指令，或收緊 OpenCode 的權限設定。
- OpenCode 桌面 app 與 IDE 整合不在涵蓋範圍。
- 使用這些 plugin 不需要 Node。

## 跑測試

```sh
python3 -m pytest loom-design/tests/
```

一次呼叫就收齊 `interface/`、`principles/`、`spec/` 三個目錄；
`tests/pytest.ini` 設 `--import-mode=importlib`，讓同名的 test 模組能並存。
三個 plugin 的完整套件測試從 repo 根目錄執行：

```sh
uv run --isolated --with-requirements requirements-package-tests.lock python scripts/run_package_tests.py --loom-family -q
```

## 來源

loom-design 原本在 `monkey-skills` repo 開發，之後抽出到這個 repo；
`plugin.json` 的 `homepage` 與 `repository` 欄位仍指向那個歷史出處。

## 授權

MIT。見 [LICENSE](https://github.com/kouko/loom-plugins/blob/main/LICENSE)。
