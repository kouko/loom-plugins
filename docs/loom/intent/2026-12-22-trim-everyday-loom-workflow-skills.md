# 精簡每天都會用到的三個 loom-workflow skill
originator: kouko
kind: engineering
needs-design: no — 只改 agent 執行的 skill 說明與內部檢查程式，沒有使用者直接操作的畫面或指令
status: confirmed 2026-12-22
intent_confirmed_sha: 84cfaab7f78c7ac24ede4ef18cd198693a5f88b8
publication: automatic — authorized 2026-12-22 by kouko

## Problem
使用者每天都會用到的三個 skill，讓 agent 每次多讀、多做用不到的東西，拖慢工作也耗用額度：

- git-memory：每次 commit 前都要讀完整的撰寫說明，但它自己寫著 70–80% 的 commit 沒有需要記下的決定。
- loom-visualization：只用文字回覆時，也要讀製作表格的規則；做圖表前還要偵測使用者用哪個程式，但偵測結果不會改變回覆。
- handoff：同一套規則在說明、原則和範例裡重複好幾次。

## Proposed outcome
agent 只在需要時才讀對應的說明，也不再做不影響結果的偵測。三個 skill 的說明總量都變少，使用者得到的結果和現在一樣。

## Acceptance
1. commit 沒有值得記下的決定時，agent 不讀完整的撰寫說明就能完成，而且隱私檢查照樣執行。
2. commit 有值得記下的決定時，agent 仍然依現在的格式寫下決定，PR 的撰寫方式也不變。
3. 只用文字回覆時，agent 不讀製作表格的規則；需要表格時，仍然依現有規則製作。
4. 製作圖表前不再偵測使用者用哪個程式；寫入 Obsidian 筆記庫的判斷，以及什麼時候可以用 Mermaid，都和修改前相同。
5. handoff 產生的紀錄仍然包含現在的十個區塊和使用者的完整原話，接手時仍然先確認才動手。
6. 三個 skill 各自的說明總字數都比修改前少，而且沒有新增規則或步驟。

## Constraints
- 使用者決定：簡化是讓總量變少，不能只是把內容搬到別的檔案，也不新增規則。

## Out of scope
- 把推理過程做成網頁的功能
- skill-on-demand、independent-advisor 與其他 skill 的簡化
- 隱私檢查的規則與程式

## Open questions
- none
