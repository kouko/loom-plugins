# 本機用官方指令跑整套測試時，假執行環境的測試不再失敗
originator: kouko
kind: engineering
needs-design: no — 只修測試的假執行環境，不改任何使用者或 agent 會操作的指令與輸出
status: confirmed 2026-12-07
intent_confirmed_sha: e5338a9291a291d84f19ad778276ab0e81fd9df6
publication: automatic — authorized 2026-12-07 by kouko

## Problem
在維護者的 Mac 上（uv 0.13.7），用 `docs/loom/KICKOFF-DEFAULTS.md` 宣告的整套測試指令跑 main，有 44 個測試失敗（9 個檔案，其餘 3016 個通過），GitHub CI 卻全綠。這些失敗都發生在 loom 的 Python 啟動器判斷「執行環境無效、找不到 PyYAML 或 uv」的地方：測試用捷徑指向目前的 Python 來假造執行環境，在 uv 隔離出來的環境裡，透過捷徑啟動的 Python 看不到已安裝的套件。結果是 Build 結束的整套測試與最終檢核在本機都無法通過，任何 loom-plugins 的改動都拿不到檢核紀錄。

## Proposed outcome
在維護者本機用宣告的整套測試指令跑 main，這些測試和 CI 一樣通過；測試仍然驗證原本要驗證的啟動器行為。

## Acceptance
1. 在本機（uv 0.13.7）用 KICKOFF-DEFAULTS 宣告的整套測試指令跑這個分支，整套測試全部通過，沒有失敗。
2. 原本失敗的 44 個測試仍在執行（沒有被跳過、刪除或放寬斷言），各自驗證的啟動器行為不變。
3. GitHub CI 在這個分支上維持全綠。

## Constraints
- 只改測試與測試用的輔助程式；不改 loom-python 啟動器、hook 或檢查程式的實際行為，除非查到啟動器本身有錯，屆時回頭確認。
- 不改 KICKOFF-DEFAULTS 的整套測試指令。

## Out of scope
- 最終檢核沿用測試結果的功能（另一個進行中的改動 2026-12-07-finalize-reuse-suite-run）。
- 讓整套測試變快。
- 其他作業系統或其他 uv 版本的相容性驗證。

## Open questions
- none
