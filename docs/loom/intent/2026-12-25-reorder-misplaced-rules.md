# 把寫得太晚的規則移到需要它的步驟之前
originator: kouko
kind: engineering
needs-design: no — 只調整 agent 讀的說明順序，使用者看到的訊息、指令和檔案格式都不變
status: confirmed 2026-12-25
intent_confirmed_sha: 4091c5441dcae426bcb53a7b3444f49e958fa01e
publication: automatic — authorized 2026-12-25 by kouko

## Problem
12/22 到 12/24 的重排以各 skill 的主說明為主，沒有全面檢查補充檔案。12/25 檢查三個 loom plugin 後，下列檔案仍把前面步驟需要的規則或檢查寫在後面。agent 照順序做時，可能做錯、重做，或多花費用；目前沒有證據顯示已經發生過。

| plugin | 檔案 | 寫得太晚的內容 |
|---|---|---|
| loom-code | `skills/write-plan/references/confirm-intent.md` | 哪些細節要記錄、送出前要檢查什麼 |
| loom-code | `skills/write-plan/SKILL.md` | 「不需要規格」的例外，以及寫計畫前的檢查 |
| loom-code | `skills/build/references/implementation.md` | 必須派實作 agent，主 agent 不能自己做 |
| loom-code | `skills/build/references/adversarial.md` | 測試案例的必要條件和指令格式 |
| loom-code | `skills/closing-review/SKILL.md` | 選擇並記錄外部審查者 |
| loom-code | `skills/closing-review/references/reviewer-dispatch.md` | 派審查者之前要先通過的檢查 |
| loom-code | `skills/closing-review/references/acceptance.md` | 要交給驗收 agent 的資料，以及測試還在跑時的限制 |
| loom-code | `skills/ship/SKILL.md` | 「做到合併」的要求要優先判斷 |
| loom-code | `skills/ship/references/close-out.md` | 保留 worktree 的做法，以及問驗收問題前要查的項目 |
| loom-code | `skills/engineering-research/SKILL.md` | 蒐集資料前要讀的方法和來源規則 |
| loom-code | `agents/acceptance-tester.md` | 檔案要寫到哪裡，以及重測時只測受影響的項目 |
| loom-code | `agents/implementer.md` | 會收到哪些輸入，以及 commit 前的文字檢查（影響較小） |
| loom-workflow | `skills/loom-visualization/references/fidelity-check.md` | 哪些問題不能通過 |
| loom-workflow | `skills/loom-visualization/references/page-mode.md` | 頁面必須註明來源 |
| loom-workflow | `skills/loom-visualization/references/ascii-execution.md` | 畫圖時不能用的符號 |
| loom-workflow | `skills/skill-on-demand/references/discovery.md` | 怎樣才算合適的候選 |
| loom-workflow | `skills/second-opinion/references/explore.md` | 兩份答案相同時不必評審 |
| loom-workflow | `skills/skill-retro/SKILL.md` | 派工前要先預覽、取得同意並讀執行規則 |
| loom-design | `skills/prototype/references/concept.md` | 開始前要記下時間 |

## Proposed outcome
agent 照這 19 份說明由前往後做，在每個步驟之前就已讀到該步驟需要的規則和檢查。

## Acceptance
1. 上表每一份檔案中，列出的內容都出現在需要它的步驟之前。
2. 修改前的每一條規則都能指出修改後的位置，意思、適用條件和嚴格程度都相同；唯一例外見 Constraints。
3. 沒有新增規則、步驟或要問使用者的問題，19 份檔案的總字數不增加。
4. 使用者看到的確認訊息、驗收問題，以及 agent 的回報格式都和修改前相同。
5. 其他檔案引用這些檔案的步驟編號或段落時，仍指向正確的內容。
6. 完整測試通過。

## Constraints
- 只調整順序，不改規則內容。唯一例外：`write-plan/SKILL.md` 現在一處寫「不需要規格就直接到步驟 5」，另一處寫每種情況都要先做寫計畫前的檢查；改成一律先檢查。

## Out of scope
- 12/25 檢查中其他只影響閱讀順暢的檔案
- 重排以外的內容修改

## Open questions
- none
