# 縮短 closing-review 入口並保留審查保護條件
originator: kouko
kind: engineering
needs-design: no — 僅整理既有內部審查程序的條件式讀取，不改變介面、審查政策或使用者決策點
status: confirmed 2026-12-12
intent_confirmed_sha: f48210be6f3da91889b865da665e9adbd680c30f
publication: automatic — authorized 2026-12-12 by kouko

## Problem
closing-review 的入口包含不需要外部審查者或原生 Xcode 結果時仍會讀入的完整程序。優先名單中的 critique、loom-memory、write-spec 已有合併成果，而 closing-review 的條件式內容尚未完成拆分驗證。

## Proposed outcome
closing-review 的入口更短，agent 按實際審查情境取得完整指示，維持既有同意、獨立審查、結果驗證與完成條件。入口、整包與實際讀取量分開呈現。

## Acceptance
1. 入口短於固定原版，並以一致方式重算入口、整包及代表路徑實際讀取量；搬移不被宣稱為整包、token、費用或速度節省。
2. 不含外部審查與原生結果的一般審查能取得完整所需指示，無須載入這兩類情境的完整專屬程序。
3. 選用外部審查或帶有原生結果的情境仍在所治理動作之前取得完整指示；原有同意、資料外傳界線、獨立性、結果驗證與失敗處理不退步。
4. 原版與候選代表任務的審查、驗收與完成條件保持不變；獨立副本的引用、既有檢查與獨立行為驗證通過，失敗及未驗證範圍明確保留。

## Constraints
- 僅整理 closing-review 與直接相關驗證、證據及 loom-code 發布資料。
- 維持原有選用條件、授權界線、審查人數、獨立性、內容綁定、有限重試與缺失恢復規則；不新增能力或使用者確認點。
- 保留原版規則及比較證據；不得以靜態文字檢查替代實際行為驗證。
- 維持單層資源目錄與可攜相對引用；不修改已安裝 plugin 或使用者資料。
- 本次同意不授權外部廠商執行審查、真實資料外傳或合併；涉及外傳的邊界驗證使用隔離測試資料與本機觀察。

## Out of scope
- critique、loom-memory、write-spec 的再次整理。
- 改變 Loom 流程、審查政策、外部審查工具或原生測試能力。
- 安裝更新、自動合併或使用真實私人資料測試。

## Open questions
- none
