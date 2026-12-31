# loom-code

[Loom](https://github.com/kouko/loom-plugins/blob/main/README.md)

技能詳細頁有同語言翻譯時連至該版本，其餘連至英文版。

> **五個站把一次變更從確認過的 intent 送到等待合併的 pull request；任何東西
> 離開本機之前，決定性的 checker 會重算一次證據。** loom-code 假設你具備
> 基本軟體工程知識，而不是熟悉這個 plugin：每次變更有三個預定決策點，
> 另有少數[需要問你的情況](#什麼時候會問你)，其餘代你決定並記下理由。
> 品質的來源是機器檢查機器 —— 寫的 agent 永遠不會是審的 agent。

**版本**：3.151.0 · **Skills**：5 個站 + 1 個入口路由 + 1 個外部審查 skill + 1 個研究 skill + 1 個工程品質 skill + 1 個編碼風格 skill · [CHANGELOG.md](CHANGELOG.md)
**語言**：[English](README.md) | [日本語](README.ja.md) | [繁體中文](README.zh-TW.md)
**儲存庫**：[kouko/loom-plugins](https://github.com/kouko/loom-plugins)

---

## 一次變更怎麼走

```mermaid
flowchart TD
    intent["① 確認這次變更<br/>capture-intent"]
    design{"需要設計？"}
    spec["寫出設計<br/>write-spec<br/>② 確認可見產品行為"]
    plan["規劃工作<br/>write-plan"]
    build["實作與測試<br/>build"]
    review["審查與驗證<br/>closing-review"]
    ship["③ 開 PR 並接受變更結果<br/>ship"]

    intent --> design
    design -->|"需要"| spec
    design -->|"不需要"| plan
    spec --> plan
    plan --> build
    build --> review
    review -->|"需要修改"| build
    review -->|"檢查通過"| ship
```

圖中的技能由 `loom-code` 提供；`capture-intent` 與 `write-spec` 則由
`loom-design` 提供。沒裝 `loom-design` 時，由 `write-plan` 確認需求並在需要時
寫出最小規格。合併與維護不放進這次變更的主流程，詳見下方說明。

- **Intent** —— 裝了 `loom-design` 時由 `capture-intent` 確認 intent（①）；
  沒裝時，`write-plan` 自己覆述這次變更並問 ①。
- **規格** —— 只有 product 變更會問 ②，由寫 spec 的那一方問：
  `loom-design:write-spec`，或只裝 code 時 `write-plan` 寫的最小 spec。
- **建置與審查** —— `build` 為每個任務派一個 implementer，測試先行，最後由獨立的
  adversary 寫出對抗程式，`build` 依序執行各項對抗程式與完整套件測試，全數通過才進入審查；
  套件測試還在跑時，只有 acceptance testing 可以先開始。`closing-review`
  對這份已檢查的內容跑一次收尾審查；`NEEDS_REVISION` 把發現退回 `build`，通過的證據會產生為一份
  綁定受審功能內容的 attestation。
- **Ship** —— push 分支、開 PR、確認必要的 checks（③）。開 PR 本身不會合併：
  Ship 只在你接受結果之後，才透過 land 指令合併。你要求把這次變更
  做到合併，不論怎麼說、也不用任何設定，都等於預先接受。確認需求時回答
  「對，通過就合併」也一樣；這個同意會記在 intent 裡，換到新對話也不會再問，直到你撤回
  或需求改變為止。流程會走完剩下的每個
  步驟，再合併並清理。檢查沒通過時流程會自行修復；意思不清楚、有 Acceptance
  或規格中的介面流程沒通過，或報告指出既有資料受影響、原本能用的功能壞了、變更帶來
  危害，或有關於 Acceptance 的疑問時，會先問你；
  無法判斷報告中的疑問是否屬於這些情況時，也會先問。報告中的其他疑問會在合併後列出。
- **Maintain** —— 在進行中未合併變更之外發生、且不是使用者要求修 bug 的告警、
  CI 或回歸失敗、事故，會掛到相符的 open intent 上，沒有就新建一份，再交給
  `write-plan`。使用者要求修 bug 時從入口站開始。

## Skills

| Skill | 角色 |
|---|---|
| [`write-plan`](skills/write-plan/README.md) | 把確認過的 intent 變成 `docs/loom/<change-id>/plan.md`：分 wave 的任務，各帶檔案、負責的 Acceptance 行、測試案例與風險。沒裝 `loom-design` 時自己跑 ①。 |
| [`build`](skills/build/README.md) | 每個任務派一個 implementer，以測試先行實作 plan，最後跑 adversary 與完整 package 測試，全數通過才進入審查。 |
| [`closing-review`](skills/closing-review/README.md) | 跑收尾審查——先做 acceptance testing，再由審查者審查通過 Build 檢查的內容——並產生 `docs/loom/<change-id>/attestation.json`。 |
| [`ship`](skills/ship/README.md) | 驗證 attestation、push、開 PR、確認必要的 checks（決策點 ③）。開 PR 不等於合併；在你接受結果、要求把變更做到合併，或確認需求時已記錄同意合併之後，才透過 land 合併。 |
| [`maintain`](skills/maintain/README.md) | 重現發生在進行中未合併變更之外的事故，掛到相符的 open intent 或新建一份，再交給 `write-plan`。 |
| [`using-loom-code`](skills/using-loom-code/README.md) | 選配的入口路由，替一般 Loom 請求挑站；每個站仍可直接呼叫。 |
| [`external-review`](skills/external-review/README.md) | 用選定的外部工具，以明確的模型與 effort 執行一次審查；呼叫它的審查 skill 保留自己的標準與 verdict 檢查。 |
| [`engineering-research`](skills/engineering-research/README.md) | 查證 Loom 任務或獨立工程討論中會影響決策的證據缺口，按問題保存研究紀錄；合併後若研究符合條件，技能可能會提議保存到 Vault，每次保存前都須就目的地與內容範圍取得使用者的明確授權。 |
| [`engineering-quality`](skills/engineering-quality/README.md) | 讓實作者與獨立審查者共用工程品質標準；唯讀評估既有程式碼與測試，不修改檔案或產生收尾審查結論。 |
| [`coding-style`](skills/coding-style/README.md) | 跨語言註解與介面文件規範（含臨時/一次性程式碼）；已包含 dbt model 規則，dbt 以外的一般 SQL 尚未涵蓋。 |

## Agents

各站派出下列 agent；沒有任何 agent 審自己的產出。

| Agent | 派出者 | 角色 |
|---|---|---|
| [`implementer`](agents/implementer.md) | `build` | 一個任務：先寫會失敗的測試、一個 commit、一份狀態回報 —— 不下 verdict。 |
| [`reviewer`](agents/reviewer.md) | `closing-review` | fresh-context 的 verdict（`PASS` / `PASS_WITH_NOTES` / `NEEDS_REVISION`）與帶位置的發現；從不修改受審對象。 |
| [`acceptance-tester`](agents/acceptance-tester.md) | `closing-review` | 在乾淨環境跑這次變更、逐條走過每一行 Acceptance，寫出 `docs/loom/<change-id>/acceptance-test-report.md`。 |
| [`adversary`](agents/adversary.md) | `build` | 設法讓變更失敗 —— mutation 或 fuzz 工具，或可執行的濫用與邊界案例 —— 並為找到的每個行為缺陷保留一個測試案例，沒有成功的攻擊只寫摘要。 |

審查者人數不是 agent 自己選的：`loom_checker.py reviewer-count` 依整條分支的
差異計算 —— 範圍窄且低風險的變更一位，其他情況或無法判斷時兩位。**closing-review 使用這個已驗證的
reviewer-count 結果**。每個變更都會做 acceptance testing，
除非你要求跳過，或檢查程式判定變更範圍夠窄而可以免做；agent 不能自行決定省略。

## 什麼時候會問你

一次變更有三個預定決策點：

1. **這是你要的嗎？** —— 在任何程式碼存在之前，用白話覆述你的意圖。
2. **你打 X，會看到 Y，對嗎？** —— 可見的行為。只有 product 變更會問，
   engineering 不問。
3. **做到了嗎？** —— 你驗收結果；需要 acceptance test report 時，讀的是從未碰過這次變更的
   agent 寫的那份報告。

在它們之外，只有下列情況才會問你：

- 會改變你要的結果、可見行為或已確認需求的選擇還沒決定，或新的事實會讓這類已做的選擇被更換，
  即使你以前確認過；
- 某個動作需要你尚未給予的授權，包括削弱防護；
- 目前這一站的程序要求詢問。

提問一律說明後果，不談程式碼。其餘全部代你決定，並記下理由。

難以回頭的選擇（刪資料、公開介面、單向遷移），在 engineering 變更時於 ①、
product 變更時於 ②（不寫 spec 時於 ①）說明重大後果。只有使用者想要的結果仍無法從既有決定判斷，
或缺少明確授權時，才在該決策點提問。變更或傳送既有資料仍需明確同意；不另增預定的停頓點。

## contract package

`contract/manifest.yaml` 宣告站、工具、action，以及每一種 artifact ——
intent、spec、plan、attestation、acceptance test report、`KICKOFF-DEFAULTS.md` —— 的
charter 與欄位，還有 standing document。空白範本在 `contract/templates/`。
只有 loom-code 寫它。`loom-design` 保留它要填的範本的逐位元組相同副本（由
repo 測試保持一致）並宣告 `requires-contract`；兩個 sibling 執行時都不讀這個
package。

## checker

`plan <path> --json` 與 `intake <station> <change-id> --json` 可選擇輸出
版本 1 的準備檢查結果。**--json 更改輸出格式，但保留檢查與退出碼**。
plan 與 intake 會將 JSON 結果輸出至 stdout。
成功、規則阻擋與使用／內部錯誤會被區分，診斷及提示的順序會被保留，但不代表整體工作流已完成。
請參考各命令的 `--help`，其中會說明標準輸出、啟動限制與程序失敗限制，並列出欄位（包含 `suggested_next`）。

五個 checker 指令支援 JSON：`plan`、`intake`、`contract`、
`reviewer-count`、`delivery`。前四者僅透過尾部 `--json` 選取 JSON；
重複 selector 為用法錯誤。指令的精確 `--help`/`-h` 仍為文字輸出。兩個
read-only 模式混用 help 與最終 JSON 為用法錯誤；plan/intake 視混合形式為
一般輸入驗證。delivery 保留其獨特的 `{state, reason, next, evidence, complete}`
欄位並增設 `suggested_next` 等於 `next`；無共用 envelope 或 schema version。
一般文字保留 state/next 行並在 stderr 加上相同建議。delivery 可能保留
Help/error stderr，**在結果生成前失敗時（含無效 `--goal` 等參數錯誤），即使使用了 `--json` 也不輸出 JSON，而是在 stderr 輸出含診斷、Help 提示與建議下一步的文字，並以 exit 2 結束**。
準備模式的空 stderr 契約不適用。

plan、`intake`、`contract`、`reviewer-count` 四個 v1 模式各自輸出恰一個標準輸出
JSON 物件加換行，checker stderr 為空：
`schema_version: 1`、`command`、`status`、有序 `diagnostics` 物件
（`rule_id`、`message`）、有序字串 `notices`、`error`。
四個模式亦輸出建議性 `suggested_next`：阻擋/錯誤為**至少包含一個非空白字符的英文字串**，
通過為 null。文字拒絕/錯誤在 stderr 附加 `Suggested next step:`；原始
diagnostics 與 Help 提示保留。通過即 exit 0、空 diagnostics、null error；
阻擋即 exit 1、rule diagnostics、null error；錯誤即 exit 2、空 diagnostics、
`error: {kind: usage|internal, message}`。
reviewer-count 無 blocker 結果；缺失/髒 repo 為用法錯誤。空陣列仍為 `[]`。
請用欄位與型別而非鍵順或人言判斷。

`data` 欄位僅出現在 `contract` 與 `reviewer-count` 的 read-only JSON 結果中；
`plan` 與 `intake` 的 output 中不含 `data` 欄位。無論是使用錯誤或內部錯誤，
`contract` 與 `reviewer-count` 的 `data` 物件各欄位均為 `null`。

完成觀測時的型別資料說明如下：

| 指令 | 完成觀測的型別資料 |
|---|---|
| `contract --require <major.minor> --json` | `contract_version`、`required_version` 字串、`compatible` 布林值；最後的 `--require` 為準。提供的要求字串保留，manifest 版本去除前後空白並作為 `data.contract_version` 返回。 |
| `reviewer-count <change-id> --json` | 不變的 `change_id` 字串（**含至少一個非空白字符**）與整數 `reviewer_floor`（目前 1 或 2）；需乾淨 repo 與一個含至少一個非空白字符的 change ID。 |

closing-review 透過 checked consumer 讀取審查者人數，而非解析成功文案
或重複 validator。此 consumer 也接受 `contract`，供手動檢查相容性；沒有任何站會執行它。將 `<loom-code>` 替換為已安裝 plugin 目錄；在 commit
功能工作後的選定乾淨 repo 執行 reviewer 呼叫。

```sh
"<loom-code>/scripts/loom-python" --repair --script checked_readonly.py contract --require 2.1
"<loom-code>/scripts/loom-python" --ready --script checked_readonly.py reviewer-count <change-id>
"<loom-code>/scripts/loom-python" --ready --script checked_readonly.py --help
```

此 consumer 加入 `--json`，驗證 version/command、必要型別、不變的請求
identity 與 exit/status 一致，保留相容的額外欄位。僅 accepted passed 正整數 `data.reviewer_floor`
決定 reviewer 派遣。不相容 `2.99` 為 blocked 觀測；malformed `bad` 為有效
用法錯誤。無效輸出為空 stdout、`checked-readonly:` 診斷、exit 2。錯誤與
無效結果皆不允許續行、reviewer 預設、文字 fallback、自動重試。接受核心
觀測後，始終保留原始診斷；僅在**非空白字串**時呈現適用的 `suggested_next` 作為建議，與原始診斷一併顯示；缺失、`null`、空字串、純空白字串或非字串型別的建議一律忽略。受理的原始 JSON 可能含無用建議：核心驗證不使任意建議可信或可執行。
建議不授權、不觸發自動動作。contract 拒絕時依診斷指示的 plugin；loom-code
或消費端 plugin 可能較舊。consumer 故障保留原診斷與 exit 區別，在 stderr
加上本地產生的建議。

此 helper 以配置的 30 秒 subprocess timeout 與保留啟動 exit 86 執行
checker 一次。不寫 artifact、不裝 runtime、不改 policy/authority/host trust；
外層 launcher `--repair` **在需要時**準備 cache，`--ready` 重用之。結構檢查不證明計算
真理或整體工作完成。既有結果分類、必要欄位、remote-operation 協調保留。
所有 checker 指令都定義建議行為，含 5 直接 JSON 模式與 1 checked station
consumer。一般文字 stderr 用 `Suggested next step:`；GitHub rules 正常報告
保留 stdout。僅在寫入建議訊息時發生的 OSError 或 UnicodeError，不會改變結果，也不會重複執行動作。未知或
未同步 exit-zero 結果維持未知/未同步；成功檢查無需填充。hook payloads/
native-hook bytes、setup、CI annotations、progress、強制 cleanup cwd handoff
各保留其協定。不新增 JSON 模式、checked consumer、自動動作。解決率、
時間、token、成本的改善幅度目前尚未量化。

`scripts/loom_checker.py` 是決定性層：每條規則都從 repo 重算，不採信宣稱，
規則清單以 `--list-rules` 為準。通過時退出碼 0，規則擋下時 1，用法或內部
錯誤時 2 —— 無法判斷的 checker 永遠不會說「沒問題」。各站在 intake、
`reviewer-count` 與 `finalize-review` 時呼叫它；`finalize-review` 在已 commit 的
內容上再跑一次 package 測試與對抗程式，並產生綁定內容的 attestation。已安裝的 `PreToolUse`
hook 在 `git push` 與 `gh pr create` 之前再跑一次：重算內容 digest，並在不重跑
測試或 probe 的情況下驗證那份證據。
同一個共享 host hook 會阻止在 `main`／`master` 直接 commit、merge、push，
以及推送至這兩個分支；也會追蹤已支援的 `cd`、`git -C`、分支切換與複合指令。
有限例外允許在 `main` 執行 `git merge --ff-only origin/main`（`master` 或其他
已設定 remote 同理），可加 `--no-edit`／`--no-autostash`，來源須為一個無歧義的遠端追蹤參照，
可用短寫或完整名稱。fetch 對應只接受標準 `heads/*` 至 remote 的對應，或精確
對應同名主幹；自訂對應、功能分支、tag、revision 表達式、額外來源與其他 merge
選項仍拒絕，未知的 Git 全域情境覆寫也不適用例外。
非空的 `branch.<trunk>.mergeoptions` 直接拒絕，不另外解析選項。
若啟用 `merge.autostash` 且有已追蹤或暫存區變更，須加 `--no-autostash`；
沒有這些變更、只有未追蹤檔案時不必加。
僅就同步例外而言，前置環境變數設定與重新導向會使例外失效；先前指令只接受
已支援的 `cd`。fetch 與 merge 須拆成不同工具呼叫，讓檢查能看到新取得的
參照與 tag。其他先前指令也須分開呼叫；hook 不模擬其副作用。若新 tag 遮蔽
短寫名稱，可使用 `refs/remotes/origin/main` 等無歧義的完整參照。
hook 只允許指令通過；歷史分歧或本機工作阻擋
由 Git 拒絕，保留工作內容。功能分支操作與儲存庫本機
`loom.protectMain=false` 停用設定維持原行為。shell 包裝命令、腳本與 alias
仍不在解析範圍內；不改變 `land` 清理政策。

既有 Swift 驗證也能使用 Xcode app 或 xcodebuild 產生的完整 `.xcresult`，
共用 schema 0.4.0 結果讀取器。原生 target／測試識別可區分同名與參數化測試；
當輪 reviewer 必須檢查已提交的建置與執行證據，確認其對應受測來源。
保留的結果快照可在原始 bundle 刪除後繼續驗證；雜湊本身不能證明建置來源。
指定測試失敗、跳過、零測試、不完整或不支援的結果仍拒收，standalone 文字確認途徑保留。
CLI 結果讀取已驗證；實測環境中的 CLI 測試啟動仍不可用。
詳見[審查收尾](skills/closing-review/SKILL.md#5-finalize)。

各站透過 `scripts/loom-python --repair` 在使用者快取中備妥 checker 專用的
Python 與套件，接著重跑原本的檢查；使用者專案的測試環境不受影響。只用標準函式庫
的簡單 hook 會使用可運作的系統 Python；若無法使用，則改用已備妥的快取環境。
需要 checker 的 push hook 以 `--ready` 沿用已備妥的環境，不自行安裝；環境不可用時
會顯示修復方式。

## 與 loom-design、loom-workflow 組合

三個 plugin 可獨立安裝：loom-code 不需要 `loom-design`，也不需要
`loom-workflow`；某一站走到選配的交接而該 plugin 不在時，該交接以 N/A 加理由
回報，並在自身契約允許的範圍內繼續。

- **loom-design** 在 `write-plan` 上游加上 `capture-intent` 與 `write-spec`；
  沒裝時，`write-plan` 自己確認 intent 並寫最小 spec。
- **loom-workflow** 在各站周圍加上工具，例如 `ship` 用
  `loom-workflow:git-memory` 為 PR 本文分類 memory。

相接處只有帶 plugin 名的 skill 名（例如 `loom-design:write-spec`）
以及專案自己的 `docs/loom/` 產物 —— 不會去讀別的 plugin 的
`hooks/`、`skills/`、`scripts/`。

## 安裝

這個儲存庫是一個名為 `loom` 的 plugin marketplace。

### Claude Code

```bash
claude plugin marketplace add https://github.com/kouko/loom-plugins.git
claude plugin install loom-code@loom
```

`loom-design` 與 `loom-workflow` 安裝方式相同。

### Codex

```bash
codex plugin marketplace add https://github.com/kouko/loom-plugins.git
codex plugin add loom-code@loom
codex plugin list
```

已安裝的 `PreToolUse` hook 負責攔截 push 操作；採用的 repo 不需要保存 checker
副本、複製的 contract 或 trust ledger。

若要安全更新，請依序執行：

```bash
codex plugin marketplace upgrade loom
codex plugin add loom-code@loom
codex plugin list
```

`plugin add` 會替換已安裝版本的快取，因此可能刪除執行中 task 仍持有的版本化
hook 路徑。安裝成功後，請立刻重新啟動 Codex，再執行任何其他工具或命令。不要
先移除 plugin；那只會讓同一段路徑失效期間更早開始。

更新後，請以互動模式啟動 Codex 一次，並在 Codex 詢問時核准變更過的 loom-code
hook。核准之前 Codex 可能略過 hook，agent hook 可能不會擋下對 main 的 commit、
merge 或 push（原生 git hook 與 GitHub 規則仍然有效）。`codex exec` 可能不會顯示
這個核准提示。

### Antigravity CLI

Antigravity CLI（`agy`）從本機目錄安裝 plugin。先 clone repo，並在另外兩個
plugin 之前安裝 `loom-code`。安裝前先用 `agy plugin list` 確認有沒有從 Claude Code
匯入的同名 plugin：install 會取代那份匯入的副本，之後的 `agy plugin uninstall`
也會把它刪掉。

```bash
git clone https://github.com/kouko/loom-plugins.git
cd loom-plugins
agy plugin validate ./loom-code
agy plugin install ./loom-code
agy plugin list
```

使用時，在專案目錄啟動 `agy` 並以絕對路徑把專案加為 workspace：
`agy --add-dir "$PWD"`（互動）或 `agy --add-dir "$PWD" -p "..."`（print 模式）；
agy 1.2.2 不接受 `.` 這類相對路徑。沒有 `--add-dir` 時，print 模式（`agy -p`）
不會掛上 workspace，loom 的 kickoff defaults 不會載入，agent 也可能在專案外動作；
互動模式也請一併指定。

更新時在 clone 裡執行 `git pull`，再重跑 install（install 會取代已安裝的副本）；
移除用 `agy plugin uninstall loom-code`。hook（push 提醒、session
context 與語言提醒）只在 `agy` CLI 執行，Antigravity 桌面 app 與 IDE 裡不會執行。在 `agy`
上，loom 的角色（implementer、reviewer、adversary、acceptance-tester）以 agy 的
`self` subagent 執行，遵循 loom 的 agent 契約，使用 Gemini 模型。審查站在所有
host 上都叫 `closing-review`，舊名 `review` 已移除，沒有別名。

### OpenCode

OpenCode v2（已在 2.0.18 驗證；從 CLI 安裝的 plugin 在 TUI 裡也會載入）從 GitHub 安裝 plugin。

```sh
opencode plugin add 'github:kouko/loom-plugins#main::path:loom-code'
opencode plugin list
```

接著重啟 OpenCode（`opencode service restart`）；重啟之前，`opencode plugin list` 可能只列出部分 plugin。

OpenCode 的 TUI（2.0.18–2.0.20）沒有安裝 plugin 的選項；除了 `plugin add`，也可以把同一個 spec 加進 `opencode.json`（`plugin add` 寫入 OpenCode 設定資料夾 `~/.config/opencode/` 的那個檔案）的 `plugins` 清單。更新時，重跑 `plugin add` 或 `plugin update` 都不會有作用（OpenCode 2.0.18 回應 `already configured` / `No plugin updates available`，且 branch 指定會沿用快取副本）。請先移除 plugin，再固定到某個 commit 重新加入，並重啟 OpenCode：`opencode plugin remove 'github:kouko/loom-plugins#main::path:<plugin>'`（要用加入時的完整 spec；只寫 plugin 名稱會回應 `not configured`），接著 `opencode plugin add 'github:kouko/loom-plugins#<commit>::path:<plugin>'`。

skill 以 `loom-code:<skill>` 提供。loom 的角色以 OpenCode subagent `loom-code:<role>` 透過 `subagent` 工具執行，使用 session 的模型。以指令 `/loom-code:using-loom-code` 開始使用 loom（它同時仍是 skill）。

在 OpenCode 上，session context、push 提醒與語言提醒透過 plugin 的 v2 hook 執行。

OpenCode 的限制：

- 背景服務剛啟動時，plugin 最多約 40 秒才會出現在 `opencode plugin list`。
- loom-code 的 subagent 從 plugin 快取讀取 loom 自己的檔案時，可能停在 `external_directory` 權限提示；`opencode run --auto` 也不涵蓋 subagent 的 session。請允許讀取 loom 的 plugin 目錄。
- 不加 `--auto` 的 `opencode run` 會停在第一個權限提示或模型提問，長時間的 loom 執行請從 TUI 進行。
- OpenCode 在專案以外執行 shell 指令前不會詢問，模型可能改動整台機器（實測：系統層級的 `pip install --break-system-packages`）；請檢查它的指令，或收緊 OpenCode 的權限設定。
- OpenCode 桌面 app 與 IDE 整合不在涵蓋範圍。
- 使用這些 plugin 不需要 Node。

## 授權

MIT。loom-code 原本在 `monkey-skills` 開發，現在位於
[kouko/loom-plugins](https://github.com/kouko/loom-plugins)。
