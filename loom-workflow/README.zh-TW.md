# loom-workflow

[Loom](https://github.com/kouko/loom-plugins/blob/main/README.md)

技能詳細頁有同語言翻譯時連至該版本，其餘連至英文版。

Read this in: [English](README.md) | [日本語](README.ja.md) | **繁體中文**

> 適用 Claude Code 與 Codex、圍繞 Loom 各站的 workflow 工具：可選的專案階段規劃、git memory、repository memory、critique、recap、handoff、單次專案回顧與跨次 skill 回顧、清楚且完整的純文字回覆、有用的 chat 圖表與推理頁，以及 second opinion。

**Version**：5.43.1 ・ **Repository**：[kouko/loom-plugins](https://github.com/kouko/loom-plugins) ・ **License**：MIT

## 名稱遷移

| 5.9.0 以前 | 5.9.0 起 | 用途 |
|---|---|---|
| `retro` | `project-retro` | 回顧一次專案開發 session。 |
| `distill-sessions` | `skill-retro` | 分析所選過去或目前 session 中可讀取目標 skill 的反覆問題。 |

舊名稱不再可呼叫。請先將已安裝 plugin 更新至 5.9.0，再使用新名稱。兩者只提出方案，實作交由獨立流程處理。

## 這是什麼

Loom 讓一個變更依序走過各站：`loom-design` 整理 intent 與 spec，`loom-code`
負責 plan、build、review、ship。`loom-workflow` 收的是圍繞這些站使用的工具。
工具本身不是站：每個工具都在特定時機接上，或在需要時呼叫，而且每個工具都能直接以名稱呼叫。

多數工具只裝 `loom-workflow` 就能運作。明確要求外部 agent 審查 code、plan 或決策時，執行需要
`loom-code:external-review`。

## 收錄準則（Admission rule）

一個 skill 屬於這裡，條件是它跨站協調工作，或跨 session 攜帶狀態；只是被好幾個
plugin 用到並不算數。這條規則只 gate
新收錄，plugin 裡既有的 utility skill 維持不動。

`project-retro` 是使用者明確核准的例外：依要求唯讀回顧一次開發 session，找出專案開發環境的改善點。
它不是 Loom 站，也不是品質閘。

## 什麼時候用哪個工具

依當下需要選工具；表格各列不是必須依序執行的步驟。

| 需要協助的時機 | 工具 | 做什麼 |
|---|---|---|
| 專案需要跨 session 的階段規劃 | `roadmap` | 建立、接續或更新普通規劃文件。 |
| 想先檢查提案是否合理 | `critique` | 判斷工作是否必要，以及能否更簡單。 |
| 對話中跟不上目前進度 | `recap-state` | 說明現在的位置，等待你確認。 |
| 想知道接下來最值得做什麼，或不在 Loom 變更裡的工作準備宣稱完成 | `whats-next` | 根據目前證據推薦首選與必要替代方案；宣稱完成前依成品類型做最低檢查。 |
| 需要過去的教訓，或有新教訓值得保留 | `loom-memory` | 按需查詢；關閉分支前，依要求或 agent 判斷記錄持久教訓。沒有站點固定呼叫它。 |
| 比較外部 Skill 或補足現有工具缺少的方法 | `skill-on-demand` | 按任務與領域查找、比較及選讀，繼續原任務。 |
| 撰寫、編輯或審查 dbt model | `dbt-model-style` | 套用模型寫法與結構規則，不處理計算邏輯。 |
| commit、建立 PR 或 merge | `git-memory` | 任何站的每次 commit 前、建立 PR 時與 merge 前分類記憶。 |
| 結束 session，或在新 session 接續 | `handoff` | 保存狀態，或驗證保存的狀態後接續。 |
| 想從 session 找出改善點 | `project-retro`、`skill-retro` | 回顧一次 session 的專案問題，或從所選快照找反覆出現的 skill 問題；只提案，不修改。 |
| 想請另一個執行者審查 | `second-opinion` | 取得第二意見；費用與外送資料需經授權。 |
| 需要清楚的文字或有用的圖表說明 | `loom-visualization`、`loom-interactive-diagram` | 寫出精簡且完整的對話回覆、顯示有用的表格或圖，或建立可編輯圖表。 |
| 明確要求建立目標 | `goal-create` | 起草 session 目標，只在指名時執行。 |
| 不確定該用哪個工具 | `using-loom-workflow` | 分派請求；各工具也能直接呼叫。 |

### 專案規劃

[roadmap](skills/roadmap/README.md) 使用可選的根目錄 ROADMAP.md，或已指定的既有
規劃文件，保存目前目標、完成條件、狀態、下一步、未知事項與證據連結。只問建議或接續
工作不會強制建立文件。規劃不授權實作、背景執行、發布或合併。**舊 map**（`roadmap` 取代前的 decision map）保留可讀歷史，
不轉換、不改寫、不結案。

## Skills

共 17 個 skills：16 個工具與 1 個可選入口。

| Skill | 角色 |
|---|---|
| [`using-loom-workflow`](skills/using-loom-workflow/README.md) | 可選入口：為廣泛或不明確的請求挑出對應工具，並讀入該工具的指示。每個工具仍可直接呼叫。 |
| [`roadmap`](skills/roadmap/README.md) | 建立、接續或更新普通規劃文件。 |
| [`critique`](skills/critique/README.zh-TW.md) | 在動手做之前裁決提案：`mode: proposal` 把清單或計畫分成 KEEP / DEFER / DROP；`mode: complexity` 用 deletion-first 量一個具體改動。 |
| [`recap-state`](skills/recap-state/README.zh-TW.md) | 在 session 內 recap 工作目前的位置，然後停下來等確認。不是內建的 `/recap`（away-summary）。 |
| [`whats-next`](skills/whats-next/README.zh-TW.md) | 推薦有依據的下一步首選與必要替代方案，保留目前工作的授權範圍；不在 Loom 變更裡的工作宣稱完成前先做最低檢查。 |
| [`loom-memory`](skills/loom-memory/README.md) | 查詢、記錄、核對或淘汰 commit 進 memory store 的持久 repository 教訓。 |
| [`skill-on-demand`](skills/skill-on-demand/README.md) | 依要求或現有能力的具體缺口，按任務與領域查找、比較及選讀外部 Skill。例行工作留在本地；預設通用詞與固定版本文件遵守離線、僅手動及來源限制。動態讀取須明確要求。Python 3 讀取器清除暫存副本，不執行或安裝第三方程式。專業執行與驗收交回所選 Skill 或原任務。 |
| [`dbt-model-style`](skills/dbt-model-style/README.md) | 撰寫、編輯或 review dbt model 時，套用 dbt + Redshift 的 style 與 structure（CTE 角色、zero-logic 的 final CTE、命名、註解）；計算邏輯不在範圍內。 |
| [`git-memory`](skills/git-memory/README.md) | 在每次 `git commit`、`gh pr create`、`gh pr merge` 之前分類 Decision、Learning、Gotcha memory；也能找回過去某個 Git 決策的理由。 |
| [`handoff`](skills/handoff/README.zh-TW.md) | 把 session 狀態存成 `.claude/handoffs/` 下的 HANDOFF 檔，或在新 session 中從它接續。 |
| [`skill-retro`](skills/skill-retro/README.zh-TW.md) | 將所選過去或目前 Claude Code 與 Codex session 快照，對照可讀取的目標 skill 原始檔或相關 plugin 整合，提出有來源的方案。排除擷取後新增事件，來源路徑不須在本機安裝。兩次不同 session 才升為提案，單次仍待累積證據；不直接套用修改。 |
| [`project-retro`](skills/project-retro/README.md) | 依要求唯讀回顧目前或指定的一次開發 session，以可追溯的原始紀錄提出專案改善建議；skill 問題另列為候選，不修改檔案。 |
| [`second-opinion`](skills/second-opinion/README.zh-TW.md) | 明確要求外部 agent 審查 code、plan 或決策時，交由 `loom-code:external-review` 執行並保留原審查標準；也能向不同 model tier、effort 或廠商取得開放式 second opinion。花錢或把資料送出本機需經同意。 |
| [`loom-visualization`](skills/loom-visualization/README.md) | 在 coding chat 寫出清楚、精簡且完整的純文字回覆，保留必要前文與驗證範圍；比較、流程、決策、狀態與推理鏈需要時使用表格、ASCII 圖或 Mermaid，推理頁 mode 把既有推理呈現成自包含頁面。共用 plain-language reference、對話情境表格與軟體、設計、商業三份表格集繼續可用。不套用於 Obsidian 筆記或持久化產物的寫作慣例。 |
| [`loom-interactive-diagram`](skills/loom-interactive-diagram/README.md) | 在 Loom 變更或獨立討論中建立、驗證可編輯的 draw.io 圖表；每次編輯既有外部圖表前，先確認是否複製進專案。 |
| [`loom-herdr`](skills/loom-herdr/README.md) | 操作 herdr 的 pane、agent 與對話：先載入已安裝 herdr 自己的指示，再加上跨開啟中 pane 的對話搜尋、由一方主導的 agent 間對話，以及 Codex sandbox 協助。只在指名 herdr 時選用。 |
| [`goal-create`](skills/goal-create/README.zh-TW.md) | 只在指名呼叫時執行。SESSION 根據對話證據或已確認的 intent/spec 起草四欄 goal prompt，在 host 接受時啟用，否則誠實提供復原操作；不操作 Loom 流程。 |

Loom 的契約計入其中九個工具。`goal-create`、`dbt-model-style` 與
`project-retro` 標記為 `standalone: true`，位於 Loom 流程之外。
獨立提供建議的 `whats-next`、`loom-herdr`、`loom-memory`、`skill-on-demand` 與入口路由不列入契約，
但其 skill 檔案仍計入機制總數。

## Repository 結構

```
loom-workflow/
├── .claude-plugin/
│   └── plugin.json
├── .codex-plugin/
│   └── plugin.json
├── docs/                  治理、稽核、遙測與設計筆記
├── hooks/
│   ├── hooks.json         UserPromptSubmit 卡片，以及 Write/Edit 後檢查 skill 資料夾結構，以及 host memory 提醒
│   ├── memory-mirror-reminder PostToolUse 提醒用 loom-memory 分類 host memory 筆記
│   └── visualization-card loom-visualization 的 UserPromptSubmit visualization card
├── scripts/               plugin 層級測試與結構檢查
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
├── tests/                 git-memory、loom-memory、loom-visualization 與 retro 的測試
├── CHANGELOG.md
├── README.md
├── README.ja.md
└── README.zh-TW.md        (本檔案)
```

## 安裝

這個 repository 是名為 `loom` 的 plugin marketplace。`loom-workflow` 可以單獨安裝；
明確要求外部 agent 審查 code、plan 或決策時，才需要再加裝 `loom-code`。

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

在 Codex 上，loom-visualization 的 visualization card 透過 plugin 的 UserPromptSubmit hook，在你每次送出訊息時送達；Codex 只在你審閱並信任該 plugin 的 hook 之後才會執行它。如果你在舊版本已信任過，因為 hook 的事件改了，需要重新審閱並信任一次。

### Antigravity CLI

從 repo 的 clone 安裝，先裝 `loom-code`：`critique`、
`skill-retro` 會參照它。安裝前先用 `agy plugin list` 確認有沒有從 Claude Code
匯入的同名 plugin：install 會取代那份匯入的副本，之後的 `agy plugin uninstall`
也會把它刪掉。

```bash
git clone https://github.com/kouko/loom-plugins.git
cd loom-plugins
agy plugin install ./loom-code
agy plugin install ./loom-workflow
```

使用時，在專案目錄啟動 `agy` 並以絕對路徑把專案加為 workspace：
`agy --add-dir "$PWD"`（互動）或 `agy --add-dir "$PWD" -p "..."`（print 模式）；
agy 1.2.2 不接受 `.` 這類相對路徑。沒有 `--add-dir` 時，print 模式（`agy -p`）
不會掛上 workspace，loom 的 kickoff defaults 不會載入，agent 也可能在專案外動作；
互動模式也請一併指定。

hook 只在 `agy` CLI 執行，Antigravity 桌面 app 與 IDE 裡不會執行。
在 agy 上，loom-visualization 的 visualization card 以 plugin rule 送達，因此永遠生效。

### OpenCode

OpenCode v2（已在 2.0.18 驗證；從 CLI 安裝的 plugin 在 TUI 裡也會載入）從 GitHub 安裝 plugin。先安裝 `loom-code`：`opencode plugin add 'github:kouko/loom-plugins#main::path:loom-code'`。

```sh
opencode plugin add 'github:kouko/loom-plugins#main::path:loom-workflow'
opencode plugin list
```

接著重啟 OpenCode（`opencode service restart`）；重啟之前，`opencode plugin list` 可能只列出部分 plugin。

OpenCode 的 TUI（2.0.18–2.0.20）沒有安裝 plugin 的選項；除了 `plugin add`，也可以把同一個 spec 加進 `opencode.json`（`plugin add` 寫入 OpenCode 設定資料夾 `~/.config/opencode/` 的那個檔案）的 `plugins` 清單。更新時，重跑 `plugin add` 或 `plugin update` 都不會有作用（OpenCode 2.0.18 回應 `already configured` / `No plugin updates available`，且 branch 指定會沿用快取副本）。請先移除 plugin，再固定到某個 commit 重新加入，並重啟 OpenCode：`opencode plugin remove 'github:kouko/loom-plugins#main::path:<plugin>'`（要用加入時的完整 spec；只寫 plugin 名稱會回應 `not configured`），接著 `opencode plugin add 'github:kouko/loom-plugins#<commit>::path:<plugin>'`。

skill 以 `loom-workflow:<skill>` 提供。以指令 `/loom-workflow:using-loom-workflow` 開始使用 loom；`/loom-workflow:handoff`、`/loom-workflow:recap-state`、`/loom-workflow:roadmap`、`/loom-workflow:goal-create`、`/loom-workflow:project-retro`、`/loom-workflow:whats-next` 也是指令，且都同時仍是 skill。

在 OpenCode 上，visualization card 與 skill 資料夾規則透過 plugin 的 v2 hook 執行。

OpenCode 的限制：

- 背景服務剛啟動時，plugin 最多約 40 秒才會出現在 `opencode plugin list`。
- loom-code 的 subagent 從 plugin 快取讀取 loom 自己的檔案時，可能停在 `external_directory` 權限提示；`opencode run --auto` 也不涵蓋 subagent 的 session。請允許讀取 loom 的 plugin 目錄。
- 不加 `--auto` 的 `opencode run` 會停在第一個權限提示或模型提問，長時間的 loom 執行請從 TUI 進行。
- OpenCode 在專案以外執行 shell 指令前不會詢問，模型可能改動整台機器（實測：系統層級的 `pip install --break-system-packages`）；請檢查它的指令，或收緊 OpenCode 的權限設定。
- OpenCode 桌面 app 與 IDE 整合不在涵蓋範圍。
- 使用這些 plugin 不需要 Node。

### 每輪提醒送不到的地方

在 Claude Code、Codex 與 OpenCode 上，`loom-workflow` 透過 UserPromptSubmit hook，在你每次送出訊息時
把 loom-visualization 的 visualization card（用使用者的語言回覆、結論先講、白話說明、
保留必要前文與驗證範圍、使用有用的表格或圖）送給 agent，每輪最多增加 181 個英文字。以下情況收不到：

- Codex IDE 擴充功能與 Codex app
- Antigravity 桌面 app 與 IDE（plugin 的 hook 與 rule 只在 `agy` CLI 執行）
- 只裝 `loom-code`、沒裝 `loom-workflow`：卡片只放在 `loom-workflow` 裡

## 使用

直接指定 `whats-next`，或問「接下來該做什麼？」。工作受阻或新證據使方向需要
重判，或仍有已授權可行工作卻準備只給建議結束時，也可以選用；選定的已授權行動
會在同一回合開始，明確只問建議時仍只給建議。已授權的計畫仍可正常推進時，不反覆插入建議。
不在 Loom 變更裡的工作準備宣稱完成之前，會依成品類型做最低檢查，並回報哪些檢查實際跑了、
哪些沒跑或降級；屬於進行中 Loom 變更的工作，則由該工作站自己的驗證決定是否完成。建議不授予
新權限，執行與必要授權仍由原流程負責。它不要求像 `recap-state` 一樣停下來
確認目前位置。可被選用不代表已安裝 host 能可靠自動觸發。

`loom-workflow` 沒有內附 slash command。用自然語言提出，或直接指名 skill；
`goal-create` 只在指名時執行。例如：

```
「critique 這份 12 項的 plan」         → critique（proposal）
「該不該做這個」/「是不是做過頭了」     → critique（complexity）
「我準備 commit」                      → git-memory
「建立跨 session 的專案階段規劃」       → roadmap
「wrap up」/「save state」             → handoff
「剛剛講到哪」/「我跟丟了」             → recap-state
「請另一個模型給第二意見」              → second-opinion
「換一個模型看看」                      → second-opinion
```

## 開發

在 repository 根目錄，於隔離環境中執行完整的 package 測試：

```sh
uv run --isolated --with-requirements requirements-package-tests.lock python scripts/run_package_tests.py --loom-family -q
```

## 來源

- `loom-workflow` 原本在 `monkey-skills` 開發，之後抽出到這個 repository；manifest
  內的 homepage 與 repository URL 仍指向該來源。它以 hard-cut rename 取代了
  `dev-workflow`，因此自訂 reference 請使用 `loom-workflow:<skill>`。
- `loom-memory` 在其獨立 plugin 退役時併入本 plugin。
- `skill-creator-advance`、`skill-refactor`、`skill-tuning`、`skill-judge` 已搬到
  `skill-dev-toolkit`；原始設計理由封存在
  [`docs/skill-evolution-architecture.md`](docs/skill-evolution-architecture.md)。

## License

MIT。見 [LICENSE](https://github.com/kouko/loom-plugins/blob/main/LICENSE)。`critique` 的 `mode: complexity` 源自 joshuadavidthomas
採 MIT 授權的
[`reducing-entropy`](https://github.com/joshuadavidthomas/agent-skills/tree/main/skills/reducing-entropy)，
其 `LICENSE` 與 `NOTICE` 檔保留完整 copyright chain。
