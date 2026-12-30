# 減少 loom agent 的指令核准提示
originator: kouko
kind: engineering
needs-design: no — 只調整 agent 說明與其測試，不改使用者輸入或讀取的介面
status: confirmed 2026-12-30
intent_confirmed_sha: 0026189339ee7d175ce653f628a1681bb49d273a
publication: automatic — authorized 2026-12-30 by kouko

## Problem
loom 派出的 agent 執行指令時，常跳出核准提示，使用者必須中斷手邊的事去按同意；所有用 loom 開發的專案都可能遇到。2026-12-30 觀察到的兩次提示都來自同一個驗收 agent，兩次的指令都超過十個動作擠在一起，也都含有組織規定要先詢問的 git 遠端設定指令。這種指令使用者也難以看懂自己同意了什麼。

## Proposed outcome
實作、攻擊測試與驗收三種 agent 執行指令時：
- 首要：會觸發核准的動作，檢查不需要就不做；檢查真的需要，就單獨執行，照常讓使用者核准。自動模式下，2026-12-30 的兩次提示都符合組織的詢問規則。
- 其次：要跑的程式與測試資料，先用編輯工具寫成檔案再執行，並一次執行一件事。這主要幫助手動核准模式與其他工具。

驗證的項目與判定標準不變。做法是改寫三份說明裡已有的「用編輯工具寫檔」那一句，三份說明的總字數不增加。

預計修改的檔案：
- loom-code/agents/acceptance-tester.md、adversary.md、implementer.md
- loom-code/tests/test_agent_model_frontmatter.py
- loom-code 的版本檔、CHANGELOG、三份 README 與根目錄 README
- 本次變更自己的紀錄（intent、plan、審查與驗收）

## Acceptance
1. 用同一份測試專案與同一組驗收項目，舊版與新版說明各執行驗收 agent 三次；由程式檢查全部已執行的指令：新版沒有任何檢查用不到、卻符合組織詢問規則的指令，且內嵌程式或迴圈的指令總數不超過舊版的一半。舊版若也沒有出現符合詢問規則的指令，報告須寫明這部分無法證明有改善。
2. 同一批執行中，新版每一次都找出測試專案裡預先放入的所有缺陷，每個驗收項目的判定都正確。
3. 三份 agent 說明都含有這條做法，移除任何一份的這條做法時，既有測試會失敗。
4. 三份 agent 說明的總字數不高於修改前。

## Constraints
- 不停用、不放寬、也不繞過任何權限規則；需要核准的動作照常詢問。
- 等「減少打斷」與「測試時間上限」兩項變更合併後才開始修改。

## Out of scope
- 各工具或組織的權限設定
- main 更新後的重複驗證
- loom-workflow 圖表範本中的內嵌程式範例

## Open questions
- none
