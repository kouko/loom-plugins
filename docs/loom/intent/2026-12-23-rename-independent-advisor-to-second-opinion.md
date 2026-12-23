# rename independent advisor to second opinion
originator: kouko
kind: engineering
needs-design: no — 只改既有 skill 的名稱與指向它的文字，審查行為、授權和輸出都不變
status: confirmed 2026-12-23
intent_confirmed_sha: ba760d2ff540c1ea3bbfe4425085d43d3f76a952
publication: automatic — authorized 2026-12-23 by kouko

## Problem
想請另一個模型或外部 agent 提供意見時，使用者說的是「second opinion」，skill 卻叫 `independent-advisor`。從名稱看不出它的用途，使用者需要另外記住或查詢。

## Proposed outcome
這個 skill 改名為 `second-opinion`，名稱直接說明用途；它做的事和原本相同。

## Acceptance
1. 安裝後的 loom-workflow 提供 `second-opinion`，不再提供 `independent-advisor`。
2. 使用者要求其他模型的第二意見，或明確要求外部 agent 審查時，agent 會選用 `second-opinion`。
3. 使用者只要求一般審查、評估提案或詢問看法，沒有要求換模型或外部 agent 時，agent 不會選用 `second-opinion`。
4. 外部審查的授權、費用與外送資料說明，以及審查者須來自不同模型家族的要求，都與改名前相同。
5. 目前使用中的說明、連結和 skill 清單都指向新名稱，沒有失效的連結。

## Constraints
- 不保留舊名稱作為別名。

## Out of scope
- `external-review`、`critique` 等其他 skill 的名稱與行為。
- 過去的更新紀錄、變更紀錄、研究與測試紀錄中的舊名稱。

## Open questions
- none
