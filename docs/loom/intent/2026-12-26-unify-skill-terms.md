# 同一個概念在 loom 的說明裡只用一個名稱
originator: kouko
kind: engineering
needs-design: no — 只改說明文字，沒有碰到宣告的介面表面
status: open

## Problem
2026-11-20 的用詞盤點發現，loom 的 skill 和 agent 說明用好幾個名稱稱呼同一件事，被派出去的 agent 得自己猜兩個詞是不是同一個意思。當時列出 6 個概念：對抗測試的程式、外部審查、驗收報告、完整測試、站與站之間的交接，以及單一任務的完成條件。

當時做了第一批修改但沒有合併，main 之後已大幅改寫。2026-12-26 粗略搜尋 main，部分舊用詞仍在（例如 `probe program`、`acceptance report`、`second-reviewer` 各還有 1 到 2 個檔案），`full suite` 已經沒有了。

## Proposed outcome
這 6 個概念在 loom-code、loom-design 和 loom-workflow 的說明裡各只有一個名稱。

## Acceptance
1. 三個 plugin 的 skill、agent 和 reference 裡，6 個概念各只用一個名稱；其他寫法只出現在機器識別字，或明寫「以前叫做」的說明裡。
2. 站與站之間的交接，不會被寫成容易誤認為 handoff skill 的單獨一個 handoff。
3. 單一任務的完成條件，不再和 intent 的 Acceptance 共用名稱。
4. 步驟 id、attestation 欄位、檔名和設定鍵都沒有改名。

## Constraints
- 2026-11-21 使用者選定的名稱：adversarial program（probe 指單次嘗試）、external review、acceptance test report、package suite、station hand-off、task done criteria。

## Out of scope
- 只有拼法不同的詞，例如 behaviour 和 behavior。
- README 的翻譯同步。

## Open questions
- main 改變很多，開始前需要重新盤點還剩哪些不一致，並確認是否仍值得做。
