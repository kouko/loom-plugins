# 刪除本機檢查腳本裡 5 個過時的檢查
originator: kouko
kind: engineering
needs-design: no — 只改內部測試腳本，沒有碰到宣告的介面表面
status: open

## Problem
維護者在本機執行 `loom-code/tests/local/test-git-memory-delegation.sh` 時，一定會看到 5 個失敗。失敗的檢查（3b 有兩個，3c、3d、3e 各一個）要找的是 loom-code 1.0 以前的文字，ship 的說明改寫後已經沒有這些內容。這支腳本因此永遠不會通過，真正的問題出現時也看不出來。package suite 和 CI 都不跑 `tests/local/`，所以沒有別的地方會提醒。

2026-10-20 曾確認過同一個需求但沒有實作；2026-12-26 在 main（99067bb2f）重跑，結果是 4 個通過、5 個失敗。

## Proposed outcome
這支腳本只保留仍然成立的檢查，在正常的 main 上會通過。

## Acceptance
1. 在 main 上執行這支腳本，結束碼是 0，輸出沒有任何 FAIL。
2. 仍然有效的檢查（ship 有引用 git-memory、ship 會把長期經驗交給 loom-memory、git-memory 已安裝並啟用）照常執行並回報結果。

## Constraints
- 不修改 ship 和 git-memory 的說明。

## Out of scope
- 為現在的 ship 行為新增檢查。

## Open questions
- 這是 2026-10-20 確認過的舊需求，開始前需要重新確認是否仍要做。
