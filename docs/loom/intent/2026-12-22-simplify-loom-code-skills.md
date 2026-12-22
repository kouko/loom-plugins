# 簡化 loom-code 的 skill 說明
originator: kouko
kind: engineering
needs-design: no — 只刪減 agent 讀的 skill 說明並補上程式已要求的固定值，沒有使用者直接操作的畫面或指令改變
status: confirmed 2026-12-22
intent_confirmed_sha: 868d5076cc5c3e73826476b9378fd0a7e13f624c
publication: automatic — authorized 2026-12-22 by kouko

## Problem
agent 每做一次變更，都要讀大量 loom-code 說明，其中一部分是程式本來就會自己計算或處理的細節，讀了也不影響 agent 該做的事。同一份「選模型和重試」說明（dispatch-profile.md，1,600 字）在 write-plan、build、closing-review 各有一份，一次變更最多讀三遍。

這份說明同時漏寫了程式要求的固定值。實測照文字描述填寫時，機械性工作的欄位會被程式拒絕，重試的理由會被判定為不能升級，agent 只能讀程式碼或猜。

另外有一個檢查永遠會通過（write-plan 檢查自己所屬 plugin 的合約版本），以及一段已不存在的流程的說明（Gate-only）。

## Proposed outcome
loom-code 的說明總量變少，只留下 agent 需要判斷或填寫的內容；照著說明填的資料，程式都會接受。各站的行為和保證照舊。

## Acceptance
1. dispatch-profile.md 的四份（plugin 層原版和三個 skill 的副本）都比修改前短，三個 skill 的副本彼此相同，而且不再重述程式會計算的升降級、上限和重試次數規則。
2. 只看 dispatch-profile.md 就能填出程式接受的資料：mechanical 的三個欄位名，以及 failure_kind、failure_trigger 的每一個可用值都有列出，和程式接受的值一致。
3. dispatch_profile.py 沒有改動，相同輸入得到和修改前相同的結果。
4. write-plan 和 Codex 首次使用的說明不再要求檢查 loom-code 自己的合約版本，Codex 的 hook 檢查和信任確認仍然保留；合約版本檢查指令本身仍可使用，結果不變。
5. closing-review 不再讀 cli-results.md，只看 reviewer-dispatch.md 就能執行審查人數指令；結果無效或執行失敗時，仍然不派審查者，也不採用預設人數。
6. 驗收報告的說明裡不再有 Gate-only 段落，其餘必填內容不變。
7. ship 的 CI 和交付說明比修改前短，並保留 agent 要遵守的內容：不自行建立背景監控、CI 失敗時的修復流程、交付前的查證指令、不能把未確認說成完成，以及 OpenCode 和 Antigravity 沒有已驗證的停止檢查。land.md 和 close-out.md 沒有改動。
8. loom-code 的 skills 和 references 說明總字數比修改前（67,018 字）少，而且沒有在其中新增檔案、步驟或規則。
9. loom-code 的 README 三種語言版本，內容和修改後的流程一致。
10. 完整測試通過。

## Constraints
- 使用者決定：簡化是讓總量變少，不能只是把內容搬到別的檔案，也不新增規則、步驟或檔案。
- 使用者決定：行為和保證不變。
- 使用者決定：dispatch-profile.md 的所有副本一起改。
- 另一個對話正在改 loom-workflow 的 git-memory；最外層 README.md 會重疊，後合併的一方要先同步 main。
- 完整測試不和另一個對話同時執行，測試時不執行 agy。

## Out of scope
- 外部審查的同意規則
- 只是把內容搬到別處的項目
- loom-workflow 和 loom-design
- land.md 和 close-out.md
- checker 程式和合約版本檢查指令本身

## Open questions
- none
