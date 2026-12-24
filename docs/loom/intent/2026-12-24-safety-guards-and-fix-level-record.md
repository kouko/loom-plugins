# 補齊兩條安全規則的測試保護，並在修錯提交記錄修正層次
originator: kouko
kind: engineering
needs-design: no — 只改 loom-code 的 skill 說明與內部測試，沒有使用者直接操作的畫面或 CLI 介面
evidence: [docs/loom/intent/2026-12-24-remove-external-review-consent-record.md]
status: confirmed 2026-12-24
intent_confirmed_sha: ae26909d3ce568a427f3a584e5864819fe4024c4
publication: automatic — authorized 2026-12-24 by kouko

## Problem
近期重構評估發現兩個防護與紀錄缺口：

- 兩條核心安全規則目前沒有測試保護：`loom-code/skills/external-review/SKILL.md` 的「沒有選擇就不傳送資料、也不查詢外部模型」與 `loom-code/skills/engineering-quality/references/fixing-standard.md` 的「不可復原操作等高風險動作一律先問使用者」。將這兩條改為相反意思時，現有測試仍全部通過。
- `fixing-standard.md` 要求第二次以上的修錯要由新 agent 說出上次修在哪一層，第三次修錯至少往上一層；但 `loom-code/skills/build/references/fix.md` 只要求修錯交接與提交訊息記錄缺陷類別與搜尋範圍，沒有要求記錄修正層次，導致後續 agent 只能猜測。

## Proposed outcome
這兩條核心安全規則都有對應的自動化測試保護（改反或移除時測試會失敗），並將 `fixing-standard.md` 的「花錢」條件明確排除包月／固定訂閱方案既含額度；同時修錯交接與提交訊息規範明確要求記錄本次修正層次，讓後續接手的 agent 有明確依據。

## Acceptance
1. `loom-code/skills/external-review/SKILL.md` 中「沒有選擇就不傳送資料、不查詢外部模型，且單獨建議不算選擇」的規則有對應測試保護；若該規則被移除或改為相反意思，測試會失敗。
2. `loom-code/skills/engineering-quality/references/fixing-standard.md` 將「花錢」明確排除包月／固定訂閱方案既含額度，且「花錢（不含包月／固定訂閱方案既含額度）、對使用者資料做不可復原操作、改變已確認需求或使用者可見行為、擱置回報缺陷、或回退前一律先問」的規則有對應測試保護；若該規則或包月排除條件被移除或改為相反意思，測試會失敗。
3. `loom-code/skills/build/references/fix.md` 明確要求修錯交接與提交訊息記錄修正層次（對應 `fixing-standard.md` 定義的三個層次），並有對應測試驗證該要求存在。
4. `loom-code` 既有測試與新增測試全部通過。

## Constraints
- 只在現有測試檔、`loom-code/skills/engineering-quality/references/fixing-standard.md` 與 `loom-code/skills/build/references/fix.md` 進行最小範圍補充，不新增獨立檢查器、除排除包月／固定訂閱方案外不變更其他安全規則語意，也不新增無關的文字鎖定測試。
- 僅動到 `loom-code` plugin，依規範同步其 patch 版號與發佈中繼資料。

## Out of scope
- 修改 `fixing-standard.md` 的三層分類定義或重寫修錯規則
- 為 `fix.md` 新增 git commit-msg hook 或執行期 checker 驗證
- 全面補寫其他非安全相關說明文字的測試

## Open questions
- none
