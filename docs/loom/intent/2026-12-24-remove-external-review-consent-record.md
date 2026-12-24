# 外部審查不再需要授權紀錄，repo 設定固定工具就等於長期授權
originator: kouko
kind: engineering
needs-design: no — 只改 agent 執行的 skill 說明與內部執行程式，沒有使用者直接操作的畫面或指令
evidence: [docs/loom/intent/2026-11-13-uninterrupted-external-review.md, docs/loom/intent/2026-12-23-restructure-external-review.md]
status: confirmed 2026-12-24
intent_confirmed_sha: 42e6c71d024e0f06773eeb29dc962b19620a0aaf
publication: automatic — authorized 2026-12-24 by kouko

## Problem
使用者想用外部工具（Codex、Claude Code、agy）審查時，授權手續比需要的多：

- repo 已設定固定使用某個外部工具，收尾審查仍要另外取得授權。
- 使用者明確指定工具後，agent 仍要寫一份授權紀錄並通過檢查才能執行。
- 外部審查失敗後，重試一次也要再問使用者。
- 收尾審查和 external-review 對何時檢查授權紀錄的要求互相矛盾；沒有指定模型時，agent 無法照說明做完。

## Proposed outcome
使用者在 repo 設定固定工具，或當次指定、答應使用某個工具後，外部審查就直接執行，不再有授權紀錄和相關檢查。沒有設定也沒有指定時，不會傳送任何資料給外部工具。

## Acceptance
1. repo 設定固定工具時，收尾審查直接使用該工具審查，不再詢問使用者。
2. 使用者當次明確指定工具，或在 `ask` 設定下答應使用時，同樣直接執行，不再問第二次。
3. 設定是 `suggest` 或沒有設定，而且使用者沒有指定工具時，不會查詢外部模型，也不會傳送資料。
4. 執行外部審查不再需要授權紀錄；說明和執行程式裡都沒有授權紀錄和它的檢查。
5. 每次傳送前，agent 簡短告訴使用者資料傳給哪個工具、審查什麼、會使用該工具的額度，以及工具可能讀到審查資料夾以外的檔案；告知後不等待回答。
6. 外部審查失敗時，可以自動用同一個工具重試一次；再失敗就回報未完成，不會改用其他工具。
7. 使用者取消、改換工具，或指定的工具、審查對象不明確時，不會照舊的選擇傳送；不明確時先問使用者。
8. external-review、收尾審查、second-opinion 和第二家審查設定的說明總字數比現在少。

## Constraints
- 使用者決定：採用「repo 設定一次，或當次指定工具，就直接傳」；不採用「所有 repo 預設直接傳」（2026-12-24）。
- 使用者決定：本 repo 的設定維持 `suggest`（2026-12-24）。
- 使用者決定：簡化是讓總量變少，不能只是把內容搬到別的檔案（2026-12-22 已確認，本次沿用）。
- 不把密鑰和私人文件傳給第三方。
- 不繞過平台或主機的拒絕。
- skill 之間只透過公開入口協作，不直接讀另一個 skill 的內部檔案（2026-12-14 已確認，本次沿用）。

## Out of scope
- 新增設定值、設定檔或支援的外部工具
- 外部審查結果的格式、驗證和收尾證明
- 其他 repo 的設定內容
- 舊版 plugin 的相容性

## Open questions
- none
