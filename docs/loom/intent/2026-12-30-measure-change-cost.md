# 量測每個變更的時間、審查輪數與用量
originator: kouko
kind: engineering
needs-design: no — internal maintenance script and its tests under the root scripts folder; no plugin command, screen or declared interface surface changes
status: confirmed 2026-12-30
intent_confirmed_sha: 3150f6cdc8c7c2f7a0444d9f8d5e56baf593097d
publication: automatic — authorized 2026-12-30 by kouko

## Problem
每次調整 loom 的流程，都無法確認它有沒有變快或變省。`docs/loom/<change-id>/attestation.json` 只留最後的審查結果，沒有時間、審查輪數、subagent 數或 token。#297 以「172 次驗收中最慢的 12 次占 32% 時間」為理由修改驗收規則，但變更紀錄裡找不到算出這些數字的程式或原始資料，合併後也就無法用同一種算法比較。

## Proposed outcome
維護者在自己的電腦上執行一支程式。它只讀 Claude Code 的本機對話紀錄，列出每個變更的各階段時間、審查輪數、subagent 數、實際模型和 token，並比較某個版本前後的驗收時間，再把步驟依用量由高到低排列。

| 情況 | 結果 | 理由 |
| --- | --- | --- |
| 紀錄的分支對得到某個變更 | 算進該變更 | 分支名稱含有變更代號 |
| 對不到任何變更 | 另列「未歸屬」與數量 | 不猜測，也不隱藏 |
| 紀錄看得出當時的 loom-code 版本 | 依版本分到前或後 | 合併後，已安裝的舊版仍可能繼續使用 |
| 看不出版本 | 依開始時間分到前或後，並列出這種紀錄的數量 | 讓使用者知道哪些是推定 |
| 前或後任一邊少於 10 次 | 照列數字，標示「資料不足」，不下結論 | 樣本太少時差異沒有意義 |
| 某一行紀錄讀不懂 | 略過，並列出略過的行數 | 紀錄格式沒有公開保證 |

預計的檔案清單（依 `6a7385d` 的現況推估）：

| 動作 | 檔案 | 用途 | 這次的內容 |
| --- | --- | --- | --- |
| 新增 | `scripts/measure_change_cost.py` | 量測程式 | 讀紀錄、計算、輸出表格 |
| 新增 | `tests/test_measure_change_cost.py` | 測試 | 使用自行編寫的樣本紀錄 |
| 新增 | `docs/loom/intent/2026-12-30-measure-change-cost.md` 與 `docs/loom/2026-12-30-measure-change-cost/` | 變更紀錄 | 需求、計畫、量測結果、驗收和審查紀錄 |
| 修改 | 無 | — | — |
| 刪除 | 無 | — | — |

## Acceptance
1. 給一份對話紀錄，程式列出每個變更的各階段時間、審查輪數、subagent 數、實際模型和 token。
2. 同一則回應在紀錄裡分成多行時，token 只算一次；subagent 的用量算進派出它的變更。
3. 用同一個指令和同一份紀錄重跑，得到相同的數字。
4. 程式算出 #297 前後各自的驗收次數、總時間、中位數，以及最慢 12 次占的比例，並說明 #297 寫的 172 次與 32% 能否重現。
5. 前後任一邊少於 10 次時，輸出標示「資料不足」，不寫變快或變慢。
6. 輸出把步驟依用量由高到低排列。
7. 對不到變更、看不出版本和讀不懂的紀錄都列出數量。
8. 程式執行前後，對話紀錄的內容不變；程式的輸出和 repo 裡的檔案都不含對話內容、個人路徑，也不含其他專案的名稱。

## Constraints
- 只讀 Claude Code 的本機對話紀錄，不連網路。
- 測試只用自行編寫的樣本資料。
- 以 PR 交付，不自行合併。

## Out of scope
- 修改 loom 的流程、審查規則或審查人數。
- 讀 Codex、Antigravity CLI 或 OpenCode 的紀錄。
- 換算成金額。
- 自動定期執行。

## Open questions
- none
