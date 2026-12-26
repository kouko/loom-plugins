# finalize-review 指出未提交的檔案，並拒絕內容不完整的審查
originator: kouko
kind: engineering
needs-design: no — 沿用 finalize-review 既有的拒絕訊息格式，只補充訊息內容與審查資料的必填檢查，沒有新的操作介面
status: confirmed 2026-12-26
intent_confirmed_sha: 8f87c4f417be7c5bf358bdb3279a50506f899827
publication: automatic — authorized 2026-12-26 by kouko

## Problem
2026-12-26 在 ekotoba，一個 session 於錯的 worktree 執行 `finalize-review`。那裡有一個未提交的檔案，所以被 `finalize.clean-tree` 擋下；訊息只說「commit functional content before finalizing review」，沒有指出檢查的資料夾和檔案。session 查了另一個乾淨的 worktree，找不到原因，並把它誤解釋成 loom 的判定標準不匹配，使用者因此反覆詢問仍無法前進。

同一個 session 沒有取得任何審查，卻填入 `reviewer: a123`、`vendor: test`、`verdict: PASS`。重現確認：只要有兩個不同的 reviewer 名字和 `PASS`，其餘欄位全缺，或 lens 是不存在的名稱，審查結論檢查都會通過。沒有審查過的變更因此可能取得審查證明。

## Proposed outcome
工作目錄不乾淨時，`finalize-review`、`package-tests` 和 `reviewer-count` 照樣拒絕，並列出檢查的資料夾和未提交的檔案，讀到訊息的人能直接判斷是跑錯資料夾，還是真的有內容沒提交。

產生審查證明時，每位 reviewer 的結論都必須符合 reviewer 本來就要交回的格式：有效的 lens、該 lens 每個面向的評分、審查的功能內容與目前相同，且結論和評分、發現一致。不符合時拒絕，指出是哪位 reviewer、哪一類內容有問題，並要求取回原始審查結果或重新審查；訊息不列出可直接照抄補齊的欄位清單。

這項檢查的目的是擋下不完整、過期或自相矛盾的審查資料。刻意編造一份完整審查的情況仍無法辨識。

## Acceptance
1. 工作目錄有未提交內容時，`finalize-review`（含 `--check`）、`package-tests` 和 `reviewer-count` 都會拒絕，訊息包含所檢查資料夾的絕對路徑和未提交的檔案；未追蹤資料夾內的檔案逐一列出，中文檔名可讀，檔案很多時只列一部分並說明總數。
2. 只有 reviewer 名字和 `PASS`、lens 空白、不存在或不屬於 closing review、面向評分不完整，或審查的功能內容與目前不同的審查資料，都無法產生審查證明；訊息指出是哪位 reviewer 和哪一類問題，並要求取得真正的審查結果。
3. 未解決發現的嚴重程度或面向評分和整體結論矛盾時，無法產生審查證明。
4. 依 reviewer 正式格式交回的完整審查可以產生審查證明，包括修正後的複審、不同 lens 的多位 reviewer、以行號範圍標示位置的發現，以及外部 CLI 審查。
5. 審查後只補交驗收報告或其他發布紀錄、功能內容沒變時，不需要重新審查就能再次產生審查證明。
6. 已經提交的審查證明仍然有效，不需要重做。
7. closing-review 說明、`finalize-review --help`、contract manifest、拒絕後的處理說明與 reviewer 格式說明，對必填內容的描述一致，複審時該交回什麼也有寫明。

## Constraints
- 不維護派工紀錄：`AGENTS.md` 規定寫的人與審查的人分開由流程保證，不維護 dispatch ledger。
- 派出 reviewer 之前的 `--check` 仍然不要求尚未產生的結論與評分。

## Out of scope
- 證明 reviewer 真的執行過
- 對已提交的審查證明套用新的必填檢查
- ekotoba 該次變更的審查與合併
- 自動切換到正確的 worktree

## Open questions
- none
