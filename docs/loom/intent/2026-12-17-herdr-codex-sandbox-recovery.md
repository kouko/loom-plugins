# Herdr 在 Codex 沙箱拒絕連線後自動申請重試
originator: kouko
kind: engineering
needs-design: no — 修改既有 skill 的內部操作指引，不變更使用者介面或外部資料格式
status: confirmed 2026-12-17
intent_confirmed_sha: 6bccc00863276dfae79466abf7b573a25d247b96
publication: automatic — authorized 2026-12-17 by kouko

## Problem
使用者要求讀取 Herdr 工作區時，Codex 沙箱拒絕連線後，agent 直接停止並要求修改設定。使用者必須再次要求在沙箱外執行，才能繼續原本已授權的工作；本次已確認同一唯讀指令在沙箱外成功。

## Proposed outcome
Herdr skill 能讓 agent 自動申請使用宿主提供的沙箱外執行權限，恢復原本已授權但受沙箱阻擋的工作。

## Acceptance
1. Herdr 指令遭 Codex 沙箱以 `Operation not permitted` 拒絕時，agent 會自動申請在沙箱外重試原本已授權的操作，無須使用者另行提醒。
2. 沙箱外執行仍受宿主權限審核與原操作授權範圍限制；審核拒絕、無法申請或重試失敗時，agent 會如實回報阻礙。
3. agent 不再把永久開啟沙箱網路或重新啟動 Codex 當作恢復工作的必要條件。
4. Claude Code、OpenCode、Antigravity 的類似權限風險與可用處理方式有可追溯的查核結果，清楚區分文件依據、實測與未確認部分。

## Constraints
- 使用 Codex 提供的權限申請機制，不繞過宿主審核。
- 保留 Herdr 既有的執行環境檢查與操作授權界線。

## Out of scope
- 修改使用者的 Codex 全域設定或 Herdr 程式。
- 擴大原本工作授權，或將其他錯誤一律當作沙箱權限問題。

## Open questions
- none
