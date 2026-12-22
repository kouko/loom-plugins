# critique 把完成前的驗證指向 whats-next
originator: kouko
kind: engineering
needs-design: no — wording change inside one existing skill's prose, its README and one eval note; no user-typed surface and no multi-state behaviour
evidence: [loom-workflow/skills/critique/SKILL.md, docs/loom/2026-12-04-critique-mode-extraction/evidence/baseline-skill.md, loom-workflow/skills/critique/README.md, loom-workflow/skills/critique/evals/trigger-eval.json, loom-workflow/tests/scripts/test_critique_compaction.py]
status: confirmed 2026-12-22
intent_confirmed_sha: 1a678602cd39439d5ab3162e81c8ceec377b8216
publication: automatic — authorized 2026-12-22 by kouko

## Problem
`critique` 列出它不處理的情況時，說「完成前的驗證交給宿主的驗證流程」，沒有說是哪一個。
whats-next 在 5.38.0 已經提供 Loom 變更以外的完成前最低檢查，但誤選了 critique 的 agent
讀到這句話時不會知道要去用它。critique 的評測資料裡還有一則說明寫著要導向
另一個外掛的 `superpowers:verification-before-completion`，和現在的實際分工不符。
critique 主檔開頭被既有測試要求和一份凍結的對照檔逐字相同，所以單改主檔會讓測試失敗。

## Proposed outcome
critique 說到完成前的驗證時，明確指出：Loom 變更以外用 whats-next，Loom 變更內用工作站自己的驗證。
README 與評測說明的敘述和它一致。對照檔與主檔一起更新，測試規則不變。

## Acceptance
1. critique 主檔說明完成前的驗證時，點名 Loom 變更以外用 whats-next、Loom 變更內用工作站自己的驗證。
2. critique 的 README 描述同一分工，不再只寫「不處理完成前的驗證」。
3. critique 評測資料中那則完成前驗證案例的說明，不再指向 `superpowers:verification-before-completion`，改成指向 whats-next 或工作站驗證；案例本身的「不該選 critique」判定不變。
4. 既有的 critique 主檔對照測試不加任何例外即通過，完整 package suite 通過。
5. loom-workflow 版號提升，CHANGELOG 的新條目寫明對照檔為此更新、原文在 commit `f0415751`。

## Constraints
- user-decided — 對照檔 `docs/loom/2026-12-04-critique-mode-extraction/evidence/baseline-skill.md` 與主檔同步改這一句，測試不加替換例外（做法 B，2026-12-22）。
- 對照檔本身不加註記（測試要求主檔開頭與它逐字相同）；原文出處寫在提交訊息與 CHANGELOG。
- 12 月 4 日那次變更的舊紀錄（字數統計等）不改寫；它們記錄的是當時的量測。
- 不加 hook、不加派工；不改 critique 的說明文字（description）與選用行為。

## Out of scope
- whats-next 本身的內容。
- critique 其他「不處理」項目（如程式碼精簡）的指向。
- 12 月 4 日變更的 before-inventory、acceptance-test-evidence、implementation 三份紀錄。

## Open questions
- none
