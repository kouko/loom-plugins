# 依執行順序重排 external-review，並讓收尾審查不再重複它的規則
originator: kouko
kind: engineering
needs-design: no — 只改 agent 執行的 skill 說明與內部測試，沒有使用者直接操作的畫面或指令
evidence: [docs/loom/intent/2026-11-13-uninterrupted-external-review.md, docs/loom/intent/2026-12-14-skill-capability-boundaries.md]
status: confirmed 2026-12-23
intent_confirmed_sha: d6981bfa11a72166ab25d4e62ef550c6433d2b79
publication: automatic — authorized 2026-12-23 by kouko

## Problem
agent 請外部工具（Codex、Claude Code、agy）做收尾審查時，要讀 external-review 主說明和收尾審查的外部審查步驟，共 2,524 字，其中有不少重複，多耗額度，修改規則時也容易漏改其中一處：

- external-review 主說明把「使用者已明確要求就不用再問一次」講了三次。
- 收尾審查的步驟又寫了一次授權、告知和同一輪繼續執行的規則。
- external-review 的授權條件、紀錄格式和執行中的處理交錯出現，沒有照執行順序排列。

## Proposed outcome
agent 由上往下照著 external-review 做就能完成一次外部審查；收尾審查只補充自己的規則。說明總量變少，授權條件、告知內容、執行方式和失敗處理都和現在一樣。

## Acceptance
1. external-review 主說明依執行順序排列：先告知並記錄授權，再選模型、執行，最後回報。
2. external-review 和收尾審查共用的授權、告知與同一輪繼續執行的規則，只在 external-review 完整寫一次；收尾審查的步驟在告知使用者之前就要求先讀它。
3. 收尾審查使用外部審查時，這兩份說明合計比現在的 2,524 字少至少 20%；external-review 全部說明加上收尾審查那份步驟，也比現在的 3,107 字少。
4. 何時可以直接執行、何時要先問使用者、要告知哪些事、何時要停下來、失敗後能不能重試，條件都和修改前相同；原有規則都保留，也沒有新增規則或步驟。
5. 用明確要求、要求不明確、使用者取消或改換工具、執行失敗四種示範情況，照新說明做出的處理和修改前說明的要求一致。

## Constraints
- 使用者決定：簡化是讓總量變少，不能只是把內容搬到別的檔案，也不新增規則（2026-12-22 已確認，本次沿用）。
- 有保護標記的規則移動後仍要留在保護標記內（2026-12-23 已確認，本次沿用）。
- skill 之間只透過公開入口協作，不直接讀另一個 skill 的內部檔案（2026-12-14 已確認，本次沿用）。

## Out of scope
- second-opinion（原 independent-advisor）
- 外部審查的執行程式、授權紀錄格式和支援的工具
- 各工具專屬說明的規則內容
- 其他 skill 的重構

## Open questions
- none
