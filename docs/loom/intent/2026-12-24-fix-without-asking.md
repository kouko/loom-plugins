# 修正不符合已確認需求的 bug 時不必先問
originator: kouko
kind: engineering
needs-design: no — 只改給 agent 讀的修錯規則，沒有使用者直接操作的畫面或指令改變
status: confirmed 2026-12-24
intent_confirmed_sha: 02dc3b953f6401c633aa2e9a180910273304a865
publication: automatic — authorized 2026-12-24 by kouko

## Problem
修錯規則要求 agent 改變使用者看得到的行為前先問。照字面解讀，幾乎每個看得到的 bug 都要先問，但正確的結果使用者已經確認過，再問一次只會多等一輪。

## Proposed outcome
結果和已確認的需求不符時，agent 直接修正，完成後告訴使用者。其他原本要問的情況仍然要問。

## Acceptance
1. 修錯規則寫明：修正和已確認需求不符的結果不必先問，完成後告訴使用者。
2. 下列情況仍然要先問：需求沒有說清楚而有兩種以上合理結果、會改變原本正確的行為、改變需求、不修使用者回報的 bug、退回舊版。
3. 審查卡住和 CI 失敗時的說明與修錯規則一致，不再要求為第 1 項的情況問使用者或停下來。
4. 全新的 agent 只看新文字處理同一組四個問題，共 3 次，12 個判斷全部正確；同一組問題也用舊文字試 3 次作為對照。兩組結果都附上紀錄，包含答錯的。
5. 規則的條數不變，說明字數合計最多增加 15 個英文字；沒有新增程式或測試。
6. 完整測試通過，包含實際呼叫 agy 的測試。

## Constraints
- 不使用外部審查。

## Out of scope
- 新功能和需求變更的確認流程
- 不可復原的操作需要同意的規則

## Open questions
- none
