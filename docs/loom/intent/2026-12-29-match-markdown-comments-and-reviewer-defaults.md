# 檢查程式讀到的內容和設定，要和使用者看到、寫下的一致
originator: kouko
kind: engineering
needs-design: no — corrects how existing text and an existing setting are read, plus internal rules; no new command, screen or file format
status: confirmed 2026-12-29
intent_confirmed_sha: cc7b3aec7cdb912a1b4e2477becc403f9ea993ed
publication: automatic — authorized 2026-12-29 by kouko

## Problem
檢查程式和規則有幾處會讓使用者以為已經處理，實際上卻沒有：

- 句子中間、清單或表格裡出現 HTML 註解開頭符號時，檢查程式會把下面的標題當成不存在，但 Markdown 照樣顯示它。內容正確的 PR 說明因此被拒絕，計畫裡選定的外部審查被默默當成沒選。同一段判斷已修過三次。
- 專案設定的固定外部審查只要寫法差一點（`agy`、大寫、用減號接理由），就默默失效，每次變更都不會有外部審查。使用者平常說的正是 `agy`。
- 沒有任何測試會執行的改動程式，以及變更前就有的缺陷，只保證寫在驗收報告。使用者沒打開報告就不會知道。
- 實作中途追加需求時，規則沒說更新後的需求要單獨提交。漏了的話，到審查全部結束才會被擋下，可能要重跑測試和審查。
- 修正後的步驟，兩份規則寫的先後不同。

## Proposed outcome
檢查程式讀到的內容和 Markdown 顯示的一致；設定寫錯時立刻告訴使用者；重要的提醒直接出現在使用者會讀的訊息裡。

| 情況 | 結果 |
| --- | --- |
| 註解開頭符號在行首 | 和現在相同，註解裡的標題不算 |
| 註解開頭符號在句子中間、清單或表格裡，不論有沒有反引號 | 不影響後面的標題和清單項目 |
| 以 HTML 標籤開頭的行，同一行又有註解開頭符號 | 和現在相同，後面的標題不算 |
| 固定外部審查是 `suggest` 或 `ask` | 和現在相同 |
| 固定外部審查是六個公司或工具名稱之一，或 `agy` | 有效；理由用破折號或減號接都可以 |
| 固定外部審查是其他內容 | 開始規劃時就拒絕並列出可用的值；審查前計算人數時也拒絕 |
| 單次變更的紀錄寫 `agy` | 等於 `google` |
| 選了 `agy`，但審查結果不是 Google 的模型 | 拒絕結案 |
| 有沒有測試的改動程式 | 合併前的訊息逐項列出；事先同意合併時，寫在合併後的總結 |
| 有變更前就有的缺陷 | 同一則訊息列出最重要的三項，其餘寫明還有幾項在報告裡 |
| 上面兩類都沒有 | 不寫 |
| 實作中途追加需求並取得確認 | 規則要求更新後的需求單獨提交，並寫明標題格式 |
| 漏了這筆確認紀錄 | 派出 reviewer 之前的預先檢查就拒絕 |
| 修好問題後 | 兩份規則都是先重跑既有案例，再攻擊修正 |

預計的檔案清單（依 `48e312560` 的現況推估）：

| 動作 | 檔案 | 這次的內容 |
| --- | --- | --- |
| 新增 | `docs/loom/intent/2026-12-29-match-markdown-comments-and-reviewer-defaults.md`、`docs/loom/2026-12-29-match-markdown-comments-and-reviewer-defaults/` | 變更紀錄 |
| 修改 | `loom-code/scripts/loom_checker/rule_checks/publish.py` | 只有行首的註解開頭符號才開始註解，移除反引號判斷 |
| 修改 | `loom-code/scripts/loom_checker/reviewers.py`、`loom-code/scripts/loom_checker/rule_checks/standing.py` | 認得 `agy`；拒絕認不得的固定設定 |
| 修改 | `loom-code/scripts/loom_checker/command_handlers/finalize.py` | 預先檢查時就檢查確認紀錄 |
| 修改 | `loom-code/scripts/loom_checker/rules.py`、`loom-code/scripts/loom_checker/probe_attribution.py` | 更新規則說明；合併兩行匯入 |
| 修改 | `loom-code/skills/write-plan/references/` 的 `second-vendor-record.md`、`second-vendor-fixed.md` | 寫明 `agy` 等於 `google` |
| 修改 | `loom-code/skills/ship/references/result-message.md` | 合併前要列出的兩類內容 |
| 修改 | `loom-code/skills/build/SKILL.md`、`loom-code/skills/build/references/integration.md` | 追加需求的確認紀錄；修正後的步驟順序 |
| 修改 | `loom-code/tests/` 的對應測試 | 驗證上述行為；把原本當成正確的錯誤行為改掉 |
| 修改 | `loom-code` 的版號、`CHANGELOG.md`、各語言 README、根目錄 `README.md` | 升 minor 版 |
| 刪除 | 無 | — |

## Acceptance
1. 註解開頭符號出現在句子中間、清單項目或表格裡時，不論有沒有反引號，下面的標題和計畫裡選定的外部審查都讀得到；在行首時，註解裡的標題仍不算數；以 HTML 標籤開頭的行也維持現有結果。
2. 外部審查寫成 `agy` 時，在專案設定和單次變更的紀錄裡都等於 `google`；審查結果不是 Google 的模型時，無法結案。
3. 專案設定的固定外部審查是認不得的內容時，開始規劃時的檢查和審查前的人數計算都會拒絕，並列出可用的值；`suggest`、`ask` 和可用名稱不受影響，理由用破折號或減號接都有效。
4. 結果訊息的規則寫明：合併前逐項列出沒有測試的改動程式；變更前就有的缺陷最多列三項，其餘寫出數量；沒有就不寫。
5. 規則寫明：實作中途追加的需求經確認後，更新後的需求要單獨提交，並寫出標題格式。
6. 缺少這筆確認紀錄時，派出 reviewer 之前的預先檢查就會拒絕。
7. 修正後的步驟在兩份規則裡一致：先重跑既有案例，再攻擊修正。

## Constraints
- 不新增需要使用者回答的停頓點。
- 不新增使用者要安裝的套件。
- 依 `AGENTS.md` 同步版號、CHANGELOG、衍生 manifest 與 README。

## Out of scope
- 驗收報告列出的其他舊缺陷，例如選擇外部審查的那一行格式不對時沒有提示。
- 為缺少測試的程式補測試，或因此擋下變更。

## Open questions
- none
