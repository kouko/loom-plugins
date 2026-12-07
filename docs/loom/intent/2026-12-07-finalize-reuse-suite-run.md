# 最終檢核沿用同內容已通過的整套測試結果
originator: kouko
kind: engineering
needs-design: no — 內部驗證流程的執行次數調整，不新增或改變使用者操作的指令與輸出格式
status: confirmed 2026-12-07
intent_confirmed_sha: 5abe09d1f40cd23e4b16a9f92c01a1c1d2956d4c
publication: automatic — authorized 2026-12-07 by kouko

## Problem
Build 結束時已跑過一次整套測試，最終檢核（finalize-review）在功能內容完全相同時仍無條件再跑一次。以 iCHEF-dbt-pipeline 為例，整套測試一次約 8 分鐘（2026-12-07 #691：06:07 跑 501 秒，06:18 最終檢核對同一內容再跑 465 秒），每個 PR 的收尾因此多出約 8 分鐘，使用 loom 的維護者每次發 PR 都要多等這段時間。

## Proposed outcome
當最終檢核要驗證的功能內容與測試指令，和一次由 loom 自身工具實際執行並通過的整套測試完全相同時，沿用那次結果，不再重跑；任何一項不同或沒有這樣的紀錄時，照現在的方式重跑。沿用的結果仍是 loom 工具親自執行所得，不採信 agent 自行回報的測試結果。

## Acceptance
1. 功能內容與測試指令都未改變、且先前一次由 loom 工具執行的整套測試已通過時，最終檢核不再執行整套測試，產生的檢核紀錄寫明沿用了哪一次執行（對應的內容與指令）。
2. 功能內容或測試指令有任何改變、先前那次失敗、或找不到這樣的執行紀錄時，最終檢核照現行方式完整執行整套測試。
3. agent 自行回報的測試結果、被改動或手寫的執行紀錄，都不能讓最終檢核跳過整套測試。
4. 既有的檢核紀錄、PR 上的驗證狀態揭露、發佈與合併前的檢查行為維持相容。
5. 在乾淨環境實際走一次「Build 跑測試 → 最終檢核」流程，可核對證據顯示同一內容的整套測試只執行一次；內容改動後再走一次，證據顯示會重跑。

## Constraints
- 「寫的人不能自己驗」維持不變：可被沿用的只有 loom 工具親自執行的結果。
- 防護對象是 agent 自行回報與被改動或手寫的紀錄；刻意讀取本機金鑰後偽造不在防護範圍，與現行檢核紀錄同一信任等級（kouko 選 A，2026-12-07）。
- 範圍限整套測試（package suite）；遵循本 repo 版號、CHANGELOG 與 attestation 時序規則。

## Out of scope
- 對抗程式（adversarial programs）的重跑規則。
- 審查者人數、審查模型、小意見處理規則。
- 讓 iCHEF 自己的測試變快（例如平行執行），屬於 iCHEF repo 的改動。
- 已安裝 plugin 的更新與既有專案資料遷移。

## Open questions
- none
