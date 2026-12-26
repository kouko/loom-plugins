# 確認訊息和 ship 結果說明都列出完整流程與檔案清單
originator: kouko
kind: engineering
needs-design: no — 只調整 skill 的說明文字，沒有新增使用者介面、指令或檔案格式
evidence: [loom-code/skills/ship/references/land.md, loom-code/skills/ship/references/close-out.md, loom-code/skills/ship/references/draft.md, loom-code/skills/write-plan/references/confirm-intent.md, loom-design/skills/capture-intent/SKILL.md, loom-design/skills/capture-intent/references/confirmation-ready-template.md]
status: confirmed 2026-12-26
intent_confirmed_sha: c6b5dcd2c1c13531384809372e7f31a55234a71d
publication: automatic — authorized 2026-12-26 by kouko

## Problem
使用者不看 diff，靠兩則訊息做決定：開始前的確認訊息，和完成後詢問能否合併的結果說明。兩則訊息目前都缺少必要內容：

- **結果說明沒有固定格式。** `ship` 只要求「說明結果、附上驗收報告」。2026-12-26 的 PR #279 就以六條驗收結果的表格為主，沒有修改前後對照，也沒有完整流程說明。
- **確認訊息可能漏掉流程。** 現行規則允許在前後對照表已呈現流程時省略流程說明。本次變更的第一則確認訊息就漏掉流程，由使用者指出。
- **兩則訊息都沒有檔案清單。** 使用者看不到預計或實際新增、修改、刪除哪些檔案，也看不到每個檔案的用途和改動內容。確認訊息的現行規則還要求盡量不寫檔案。

沒安裝 `loom-design` 時，確認訊息由 `write-plan` 依另一份規則產生，也有同樣的缺口。

## Proposed outcome
使用者在開始前確認的內容和完成後看到的結果，順序和形式一致，可以直接對照當初要的和實際得到的。

開始前的確認訊息做兩項調整，安裝和沒安裝 `loom-design` 時都適用：
- **怎麼運作：** 行為只要有判斷或迴圈，就說明從開始到結束的完整邏輯流程，每個分支都寫出條件和結果；前後對照表不能取代。沒有分支才省略。
- **預計的檔案清單：** 依新增、修改、刪除列出檔案，每個檔案說明用途和這次要改的內容。清單依儲存庫現況推估，並標明是預計；還無法判斷的部分直接寫明。需求檔保存同一份清單。實作後檔案不同不需要重新確認，除非使用者得到的結果也改變。

完成後請使用者接受結果的訊息依序包含：
1. 結論：目前狀態和 PR 連結。
2. 目的：兩三句，說明原本的問題和這次的改變。
3. 修改前後對照：寫實際完成的行為；和當初確認的內容不同的地方要標明。若是全新的東西，只寫修改後，並說明以前沒有。
4. 怎麼運作：規則和確認訊息相同。兩層以上的判斷或有迴圈時用文字流程圖，只有一層判斷時用表格。
5. 實際的檔案清單：依新增、修改、刪除列出這個分支動到的所有檔案，每個檔案說明用途和實際改動，內容依 git 的差異。和預計清單不同的檔案要標明原因。由程式同步產生或只改版號的檔案可以合併成一列，但要寫出所有檔名。
6. 完成條件的結果：逐條列出結果，未完全成立的排在前面。
7. 合併前要知道的事：限制、對既有資料的影響、沒有修改的審查意見、報告中的待決問題。沒有內容就省略。
8. 回答「可以」代表什麼：會合併，並清理分支。

使用者事先要求做到合併時，不會再被問一次；完成後的報告用同樣的第 2 到第 7 項說明結果。

```mermaid
flowchart TD
  A[確認訊息：流程、預計檔案] --> B{使用者的回答}
  B -->|要修改| A
  B -->|對| C[實作、審查、CI 檢查]
  C --> D{已要求合併，且沒有待決事項？}
  D -->|否| E[結果訊息：流程、實際檔案]
  E --> F{使用者的回答}
  F -->|要修改| C
  F -->|可以| G[合併，清理分支，回報]
  D -->|是| G
```

PR 內文保留現有九個標題，因為標題由檢查程式和 GitHub 上的必要檢查驗證。「Behaviour change」段落使用同一份前後對照和完整流程，流程圖用 Mermaid；「Implementation」段落使用同一份實際檔案清單；「Context」和「Intended outcome」以同一段目的說明為準。

預計的檔案清單（依 `a09c78739` 的現況推估）：

| 動作 | 檔案 | 用途 | 這次的內容 |
|---|---|---|---|
| 新增 | `loom-code/skills/ship/references/result-message.md` | 結果說明的格式 | 八個部分的順序，以及流程和檔案清單的寫法 |
| 修改 | `loom-code/skills/ship/SKILL.md` | `ship` 的入口 | 指向新增的格式檔 |
| 修改 | `loom-code/skills/ship/references/land.md` | 詢問能否合併的程序 | 改為依新格式說明結果 |
| 修改 | `loom-code/skills/ship/references/close-out.md` | 事先要求做到合併時的程序 | 完成報告加入新格式的第 2 到第 7 項 |
| 修改 | `loom-code/skills/ship/references/draft.md` | PR 內文的寫法 | 使用同一份前後對照、流程和檔案清單 |
| 修改 | `loom-code/skills/write-plan/references/confirm-intent.md` | 沒安裝 `loom-design` 時的確認訊息規則 | 加入完整流程和預計檔案清單 |
| 修改 | `loom-design/skills/capture-intent/references/confirmation-ready-template.md` | 確認訊息的格式 | 強化流程規則，加入預計檔案清單，移除盡量不寫檔案的規則 |
| 修改 | `loom-design/skills/capture-intent/SKILL.md` | `capture-intent` 的入口 | 允許需求檔保存預計檔案清單 |
| 修改 | `loom-code/tests/` 和 `loom-design/tests/` 中檢查這些規則的測試；檔名在計畫階段確定 | 防止規則被改掉 | 檢查新格式、流程和檔案清單的規則 |
| 修改 | 兩個 plugin 的 `.claude-plugin/plugin.json`、`.codex-plugin/plugin.json`、`plugin.json`、`package.json`、`CHANGELOG.md`、`README.md`、`README.ja.md`、`README.zh-TW.md`，以及根目錄 `README.md` | 版號和更新紀錄 | `loom-code` 3.130.0、`loom-design` 2.40.0 |
| 新增 | `docs/loom/` 下這次變更的需求、計畫、驗收和審查紀錄 | 開發紀錄 | 由流程產生 |
| 刪除 | 無 | | |

## Acceptance
1. 確認訊息和 `ship` 的結果說明中，行為有判斷或迴圈時，都說明從開始到結束的完整流程，每個分支都有條件和結果，不會只用前後對照表代替。
2. 確認訊息和需求檔列出預計新增、修改、刪除的檔案，以及每個檔案的用途和這次的內容，並標明是預計。
3. 第 1、2 條對確認訊息的要求，在安裝和沒安裝 `loom-design` 時都成立。
4. `ship` 請使用者接受結果時，訊息依序包含結論、目的、修改前後對照、怎麼運作、實際的檔案清單、完成條件的結果、合併前要知道的事，以及回答「可以」代表什麼；沒有內容的部分會省略。
5. `ship` 的檔案清單涵蓋分支動到的所有檔案，沒有遺漏或多列；和預計清單不同的檔案會標明原因。
6. 實際完成的行為和當初確認的內容不同時，結果說明會標明差異。
7. 使用者事先要求做到合併時，不會多問一次，完成報告包含同樣的目的、前後對照、完整流程、檔案清單、結果和注意事項。
8. PR 內文的九個標題不變，現有檢查照常通過；行為改變和實作段落使用和結果說明相同的對照、流程和檔案清單。
9. 請沒看過這次討論的 agent 依新規則試寫至少三則確認訊息和三則結果說明，兩種訊息都至少有一則包含多層判斷；每則都符合上述規則，而且內容和儲存庫紀錄一致。
10. 完整 package 測試通過，有改動的 plugin 版號、CHANGELOG 和 README 一致。

## Constraints
- 三個決策點和合併的授權規則不變。
- 三個 plugin 可以分開安裝，`ship` 和 `write-plan` 不能依賴 `loom-design` 的檔案。
- 驗收報告的格式不變。

## Out of scope
- 更改、增加或刪除 PR 內文的標題。
- 更改驗收報告的格式。
- 新增檢查檔案清單是否正確的程式。

## Open questions
- none
