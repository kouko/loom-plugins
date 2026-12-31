# 修正三份內容錯誤的 skill 參考說明
originator: kouko
kind: engineering
needs-design: no — 只修正 agent 讀的說明與其測試，不新增使用者輸入或讀取的介面
status: confirmed 2026-12-31
intent_confirmed_sha: e63aadcbf238a2561ca23c280e0c5790f1079557
publication: automatic, then merge — authorized 2026-12-31 by kouko

## Problem
幾份 skill 參考說明的內容有錯，照著做的 agent 會得到錯誤結果，而使用者看不出來：
- 找套件的指南裡，兩個安全檢查指令無法運作，錯誤訊息又被隱藏，有已知漏洞的套件可能看起來像沒有問題。讀取星號專案的指令也用了不存在的欄位，執行就失敗。
- 在 Antigravity 裡使用 loom 時，需求確認的說明會問使用者要不要請其他廠商審查；寫計畫與審查兩站卻說這個環境不能執行。使用者回答「要」之後，審查時會被擋下。使用者 2026-10-08 確認過要支援這個功能（PR 88），後兩站的說法是 12 月整理檔案時帶回的舊文字（PR 221、224）。
- 視覺設計的查資料說明引用已退役的做法，前面要求自己查文獻，後面又說這一站不上網，還聲稱後面的站會讀它的標記，實際上沒有任何站提到這些標記。

## Proposed outcome
這些說明的內容正確，各站一致。

套件安全檢查，針對打算採用的版本查詢：

| 查詢結果 | agent 的處理 |
|---|---|
| 查到已知漏洞 | 照現有規則排除，除非專案明確接受風險並記下理由 |
| 查詢成功，沒有漏洞 | 記為沒有查到已知漏洞 |
| 工具沒安裝、連線失敗或指令出錯 | 記為「未檢查」並寫出原因，不當成沒有漏洞 |

在 Antigravity 裡使用 loom、需要其他廠商審查時（user-decided 2026-12-31：保留功能，刪掉過時的說法）：

| 情況 | 行為 |
|---|---|
| 有可用的其他廠商工具 | 與 Claude Code、Codex 相同：照設定詢問、提示或使用指定工具；使用者同意後實際嘗試執行 |
| 沒有可用的工具 | 與 Claude Code、Codex 相同：說明沒有工具可用，不詢問 |
| 執行失敗 | 回報原因，不會悄悄略過，也不算審查通過 |

視覺設計遇到使用者與產品原則都沒有回答的問題時：

| 問題種類 | 處理方式 |
|---|---|
| 這個專案自己的事 | 查專案文件，或詢問使用者 |
| 需要外部依據，例如漲跌用什麼顏色 | 視覺設計這一站不自己上網，也不猜；交給既有的設計研究 skill 查證 |
| 查證後仍無法決定 | 在設計文件中列為未決問題，並告訴使用者 |

移除沒有任何站使用的標記與已退役做法的引文。

預計修改的檔案：
- loom-code/skills/engineering-research/references/discovery-guide.md
- loom-code/skills/write-plan/references/second-vendor.md
- loom-code/skills/closing-review/references/external-dispatch.md
- loom-design/skills/design-system/references/knowledge-triage.md
- loom-design/skills/design-system/SKILL.md（只在指向查資料說明的那段需要配合時）
- loom-design/tests/interface/test_knowledge_triage.py，以及涵蓋其他說明的測試
- loom-code 與 loom-design 的版本檔、CHANGELOG、各三份 README 與根目錄 README
- 本次變更自己的紀錄（intent、plan、審查與驗收）

## Acceptance
1. 照指南的安全檢查步驟，查一個已知有漏洞的套件版本會列出漏洞，查一個沒有已知漏洞的版本會得到「沒有查到」。
2. 照同一步驟，在工具沒安裝或連線失敗時，結果記為「未檢查」並附原因，不會記為沒有漏洞。
3. 指南中讀取星號專案內容的指令，對一個公開專案執行會成功並列出檔案。
4. 需求確認、寫計畫與審查三站的說明，都不再說在 Antigravity 裡不能請其他廠商審查；在 Antigravity 且設定為每次詢問時，有可用工具就會詢問，使用者同意後會實際嘗試，失敗時回報原因且不算通過。在 Claude Code 與 Codex 上的行為不變。
5. 依視覺設計的說明，遇到「漲跌用什麼顏色」這類使用者沒有回答的問題時，agent 不自行決定，也不在這一站上網，而是交給設計研究 skill。
6. 視覺設計的查資料說明不再提到已退役的做法，也不再聲稱其他站會讀取實際上沒有站使用的標記。

## Constraints
- 其他站的行為不變，不新增關卡、欄位或 skill。
- write-plan 只刪除過時的 Antigravity 說法，其他內容由另一項工作處理。

## Out of scope
- build、closing-review、ship 重複規則的整併
- 把規則改寫成表格的對照試驗
- 在真的 Antigravity 上完整驗證其他廠商審查；目前只有模擬測試
- 指南中其他沒有發現錯誤的步驟

## Open questions
- none
