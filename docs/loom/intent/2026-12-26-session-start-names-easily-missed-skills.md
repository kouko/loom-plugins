# 開場提示提醒三個容易漏用的 skill
originator: kouko
kind: engineering
needs-design: no — 只調整開場提示和 skill 對照表的文字，沒有新增使用者介面、指令或檔案格式
evidence: [loom-code/hooks/session-start, loom-code/skills/using-loom-code/SKILL.md]
status: confirmed 2026-12-26
intent_confirmed_sha: ade863fc1e8ea3d2609be0f6e014a82b65a5c4c6
publication: automatic — authorized 2026-12-26 by kouko

## Problem
`engineering-research`、`design-research`、`architecture-design` 常在該用時沒被選到。kouko 近 30 天的 688 則請求中，另一個 Claude 判斷有 13 則明顯該用研究類 skill；到 2026-12-25 為止，正式紀錄中兩個研究 skill 的使用次數是 0。原因之一是 Claude Code 的 skill 清單超過篇幅時，會先刪掉少用 skill 的說明。

2026-12-26 用 Opus 5.6 觀察實際行為：12 題該用這三個 skill 的新題目只選對 5 題；開場加上三行提醒後，12 題全對。kouko 過去的 6 則研究請求從 0 則變成 3 則，新功能、修 bug 和不該用 loom 的 8 題都沒有變差。

另外，還沒有需求文件時，開場提示要求先用 `capture-intent`，`using-loom-code` 的對照表卻指向 `write-plan`。

## Proposed outcome
每個新 session 開始時，agent 就知道這三個 skill 各在什麼情況使用，不必依賴可能被刪掉的清單說明。沒安裝 `loom-design` 時，不會被引導去用它的 skill。

還沒有需求文件的新功能或修 bug 請求，兩處說明一致：先用 `capture-intent`，沒安裝 `loom-design` 時用 `write-plan`。

## Acceptance
1. 新 session 的開場提示說明三個 skill 各自的使用時機，並說明一般查詢和小修改不需要它們。
2. 只安裝 `loom-code` 時，agent 不會因開場提示而嘗試使用 `design-research` 或 `architecture-design`。
3. 還沒有需求文件的新功能或修 bug 請求，開場提示和 `using-loom-code` 指向同一個起點，包含沒安裝 `loom-design` 的情況。
4. 用一組撰寫提醒時沒看過的新題目，在 Claude Code 實際執行：該用這三個 skill 的題目選對次數高於修改前；新功能、修 bug 和不該用 loom 的題目沒有變差。
5. 在 Codex 執行同一組題目並記錄結果；新功能、修 bug 和不該用 loom 的題目沒有變差。
6. 完整 package 測試通過，有改動的 plugin 版號、CHANGELOG 和 README 一致。

## Constraints
- 站點順序和三個決策點不變。
- 開場提示維持在現有字數上限內。
- 三個 plugin 可以分開安裝。

## Out of scope
- 把整體運作說明搬進 `using-*`，或改變三個入口的啟動方式。
- 讓 `build` 使用 `coding-style`。
- 改寫其他 skill 的說明敘述。
- 比較使用研究 skill 後的研究品質、時間和費用。

## Open questions
- none
