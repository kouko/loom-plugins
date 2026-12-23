# goal-create 在 Claude Code 上的啟用狀態改為一張表
originator: kouko
kind: engineering
needs-design: no — rewrites internal skill instruction text, its README summaries and tests; no interface surface changes
status: confirmed 2026-12-23
publication: automatic — authorized 2026-12-23 by kouko
intent_confirmed_sha: 2890e07ec0c708cb167152d35d93c14308112e20

## Problem
在 Claude Code 上，goal-create 可以請使用者在對話框核准 Goal。main 上的規則把「還在等核准」和「啟用失敗」混在一起，所以 agent 可能一邊說還在等，一邊又給出手動 `/goal` 指令；使用者兩邊都做，Goal 就會被設定兩次。

已經有三個分支嘗試修正，都沒有合併。最近的分支把規則寫成兩段長文字，並加入「放棄」這個狀態，要求 agent 把使用者沒有回覆當成放棄。但沒有回覆時，對話框仍可能在等，回報「未啟用」就是錯的。它的測試也擋不住意思相反的改寫。

## Proposed outcome
每一種啟用結果只對應一個回報方式和一個處理方式，寫成一張表。沒有「放棄」這個狀態：只要沒有看到核准、拒絕或主機錯誤，就是還在等。

## Acceptance
1. 主機已設定 Goal，或使用者已核准時，規則要求回報已啟用，且不給手動指令。
2. 已請使用者核准但還沒看到結果時，包括使用者沒有回覆或改談別的事，規則要求回報等待核准，且不給手動指令。
3. 使用者拒絕時，規則要求回報未啟用，且不給手動指令。
4. 主機沒有提供提案工具、條件無法忠實縮短到 500 字元以內，或主機明確拒絕時，規則要求回報未啟用，並給一條以 `/goal ` 開頭、包含完整條件的可複製指令，同時說明送出後會取代現有的 Goal。
5. 是否在等待核准，以主機回傳的結果判斷，而不是以 agent 當初要求的方式判斷。
6. 測試會在表中任一狀態被刪除、處理方式被改成相反，或等待核准的狀態改為給手動指令時失敗。
7. goal-create 的三份 README 與規則一致。

## Constraints
- Codex 的啟用和復原規則不變。
- 四個欄位的 Goal 格式、輸入要求和檢查程式不變。
- user-decided — 使用者拒絕後不給手動指令；完整條件已顯示在上方，想用時仍可複製。

## Out of scope
- 重構 goal-create 的其他部分。
- 操作真實的 Goal 或核准對話框。
- Codex 上內容確認方式不明確的問題。

## Open questions
- none
