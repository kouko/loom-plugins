# git-memory 改用 git 直接查以前的決定
originator: kouko
kind: engineering
needs-design: no — 只改 agent 執行的 skill 說明與內部查詢程式，沒有使用者直接操作的畫面或指令
status: confirmed 2026-12-22
intent_confirmed_sha: 4d9202cbe152adb9c4425178b9dfc806f138348e
publication: automatic — authorized 2026-12-22 by kouko

## Problem
agent 動手前會查以前做過的決定，避免推翻使用者已經決定的事。現在這個查詢只認得舊的紀錄格式，近三個月的 159 個 commit 裡有 149 個用新格式寫下決定，它都讀不到。實測 5 個主題，它全部回答沒有紀錄，但 commit 紀錄裡其實都有相關內容。說明又寫著查不到就代表沒有決定過，所以 agent 可能重做或推翻已定案的事。

這個查詢同時也是 git-memory 裡最複雜的部分：一支 965 行的程式，大部分用來查詢，另外還有數千行測試在維持它。

## Proposed outcome
agent 用 git 本身的搜尋就能找到以前的決定，不再需要專用的查詢程式。git-memory 的程式、說明和測試總量都變少，其他功能照舊。

## Acceptance
1. 照 skill 的說明查詢 whats-next、close-out、herdr、visualization、coding-style 這 5 個主題，每個都能找到 commit 紀錄裡相關的決定。
2. 新格式和舊格式寫下的決定都找得到，也能查某個檔案或資料夾相關的決定。
3. 查不到時，agent 只會說沒有找到紀錄，不會說從來沒有決定過。
4. 檢查 commit 是否寫下決定的三種功能，對同一個 commit 的判斷和修改前相同。
5. commit 和 PR 前的隱私檢查，判斷和修改前相同。
6. 專用程式的行數減少一半以上，git-memory 的說明文字和測試總量也比修改前少，而且沒有新增檔案、步驟或規則來取代被刪的部分。

## Constraints
- 使用者決定：簡化是讓總量變少，不能只是把內容搬到別的檔案，也不新增規則。
- 使用者決定：接受不再自動隱藏已被取代的舊決定。

## Out of scope
- 一般 commit 要讀多少撰寫說明
- 決定的撰寫格式，以及已經寫好的 commit 和 PR
- loom-memory 與其他 skill 的簡化

## Open questions
- none
