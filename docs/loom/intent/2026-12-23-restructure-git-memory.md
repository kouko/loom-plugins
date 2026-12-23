# 依執行順序重排 git-memory，並讓開 PR 只讀需要的規則
originator: kouko
kind: engineering
needs-design: no — 只改 agent 執行的 skill 說明與內部測試，沒有使用者直接操作的畫面或指令
status: confirmed 2026-12-23
intent_confirmed_sha: 2de0cfecea28b2ecef6016cfbf7156465813ead9
publication: automatic — authorized 2026-12-23 by kouko

## Problem
agent 每次 commit、開 PR 和合併前都要用 git-memory，但它的說明不照執行順序寫，也要求 agent 讀當下用不到的內容，多耗額度，也比較難照著做：

- commit 前必做的隱私檢查，排在合併後的檢查後面。
- 一般 commit 也要讀約 400 字、主要用於非 Loom PR 的合併檢查。
- 開 Loom PR 要讀約 4,300 字，其中包含非 Loom PR 的排版規則，以及 Loom PR 不使用的標記格式。
- PR 說明的範例和「何時可以略過」插在步驟中間，圖表格式則在起草之後才說明。

## Proposed outcome
agent 由上往下照著說明做就能完成 commit 或 PR，而且只讀當下需要的規則。說明總量變少，commit、PR 的內容和隱私檢查的結果都和現在一樣。

## Acceptance
1. commit 與 PR 的說明都依實際執行順序排列，隱私檢查排在撰寫之後、提交或開 PR 之前。
2. 一般 commit 不讀合併檢查的說明就能完成，要讀的字數比現在的 1,533 字少至少 20%。
3. 開 Loom PR 不讀非 Loom PR 的規則和標記格式說明就能完成，要讀的字數比現在的 4,326 字少至少 45%。
4. 非 Loom PR 和有決定要記錄的 commit，仍依現在的格式寫出內容；合併檢查在需要時仍找得到，也照現在的方式執行。
5. 隱私檢查的條件、停止時機和例外都和修改前相同，每個 commit 和 PR 仍然都要做。
6. git-memory 說明的總字數比修改前少，原有規則都保留，也沒有新增規則或步驟。

## Constraints
- 使用者決定：簡化是讓總量變少，不能只是把內容搬到別的檔案，也不新增規則（2026-12-22 已確認，本次沿用）。
- 使用者決定：這次的範圍包含重排和拆分，隱私檢查只移動位置，不改條件。

## Out of scope
- 隱私檢查和 commit 檢查的程式
- 查詢舊決定的方式
- write-spec 與其他 skill 的重構

## Open questions
- none
