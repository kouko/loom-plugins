# 開 PR 前後的身分檢查只維護一處
originator: kouko
kind: engineering
needs-design: no — 只整理內部程式並補測試，指令、輸出和行為都不變
status: confirmed 2026-12-23
intent_confirmed_sha: d44ddaa61849a7515da9b6695f79ad50fa3b926d
publication: automatic — authorized 2026-12-23 by kouko

## Problem
開 PR 的程式（`loom-code/scripts/loom_checker/command_handlers/publish.py`）在推送、建立或更新 PR 的前後，都要確認本機 commit、origin 設定和遠端分支沒有被改動。這段檢查在同一個函式裡複製了很多次：比對 commit 6 次、origin 7 次、遠端分支 5 次。

維護者要改檢查規則或錯誤訊息時，必須逐處修改，容易漏掉其中一個階段。另外，更新既有 PR 之後 origin 被改掉的情況，程式有檢查，但沒有測試；這個檢查不見時不會有人發現。

## Proposed outcome
維護者只需要在一處修改這項檢查；開 PR 的行為和現在完全相同，而且每個寫入 PR 之後的階段都有測試保護。

## Acceptance
1. 開 PR 的函式不再各自重複寫「本機 commit、origin、遠端分支是否改變」的比對；這些比對的規則在 `publish.py` 裡各只有一處定義。
2. 開 PR 時，檢查的時機和順序、對外執行的指令、錯誤訊息和結束代碼都和修改前相同。
3. 更新既有 PR 之後，如果 origin 被改掉，指令會拒絕並說明原因；拿掉這項檢查時，會有測試失敗。
4. 既有的開 PR 測試不修改預期結果，全部通過。
5. `publish.py` 的總行數比修改前少。
6. 完整測試通過。

## Constraints
- 使用者決定：不可和 `simplify-adversarial-testing` 正在進行的修改重複；除了發版檔案，不碰它修改的檔案。

## Out of scope
- 只觀察交付狀態、不寫入的程式（`observe_delivery`）
- 審查證明的驗證（`attestation.py`）
- 發版流程和版號測試的簡化
- `probes.py`、對抗測試的說明和測試

## Open questions
- none
