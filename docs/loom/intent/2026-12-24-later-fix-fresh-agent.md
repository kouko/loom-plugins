# 第三次以後的修正也由沒參與的 agent 找原因
originator: kouko
kind: engineering
needs-design: no — 只改一條給 agent 讀的修錯規則，沒有使用者直接操作的畫面或指令改變
status: confirmed 2026-12-24
intent_confirmed_sha: c88dac0184d2fa6c0c3d3540b49245b6947a356b
publication: automatic — authorized 2026-12-24 by kouko

## Problem
同一個設計決定第二次要修時，規則要求由沒參與先前修正的 agent 找原因。第三次以後只要求往上改一層，沒有說由誰找原因，所以先前判斷不準的 agent 可能繼續判斷。

## Proposed outcome
第二次以後的每次修正，都由沒有決定或寫過先前修正的 agent 找原因。

## Acceptance
1. 修錯規則寫明：同一個決定第二次或之後要修時，由沒有決定或寫過任何先前修正的 agent 找原因，並說出上一次修正在哪一層。
2. 其他規則的意思不變：第二次由原因決定層次，留在同一層要說明理由；第三次以後至少比上一次高一層，每次最多只要求往上一層。
3. 全新的 agent 只看新文字處理兩個案例，一個第二次修正、一個第三次修正，各 3 次，6 次都選對由誰找原因和改哪一層，並附上包含失敗結果的紀錄。
4. 專案的規則最多增加一條分句後的項目，說明字數最多增加 10 個英文字；沒有新增程式或測試。
5. 完整測試通過，包含實際呼叫 agy 的測試。

## Constraints
- 不使用外部審查。

## Out of scope
- 「改變使用者看得到的行為前先問」這條規則的範圍

## Open questions
- none
