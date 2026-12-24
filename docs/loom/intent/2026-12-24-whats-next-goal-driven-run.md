# whats-next 改為以合併當前 branch 為上限的目標導向連跑
originator: kouko
kind: engineering
needs-design: no — 只改 loom-workflow 的 whats-next skill 說明與測試，沒有使用者直接操作的畫面或 CLI 介面
evidence: [docs/loom/intent/2026-12-03-whats-next-authorized-continuation.md, docs/loom/intent/2026-12-21-whats-next-pre-completion-checks.md]
status: confirmed 2026-12-24
intent_confirmed_sha: 024cb719e7640dd6ee3e2c28501e4c752d3c7537
publication: automatic — authorized 2026-12-24 by kouko

## Problem
目前 `loom-workflow:whats-next` 偏重「推薦眼前這一步」，即使原目標與授權已經足夠一路推進到完成（最遠到合併當前 branch），agent 仍常只做一小步就停下來等待使用者再下指令。同時主文把「宣稱完成前最低檢查」和「選下一步」混排且結尾有一段與執行無關的殘留備註，加上部分原則在多個小節重複出現，影響閱讀與執行連貫性。

## Proposed outcome
`whats-next` 以當前工作目標為起點、最遠到合併當前 branch 為上限，一次看清從現況到終點的路徑，並在既有授權內連續推進所有可行步驟，只在真正需要人類決策或授權的停點停下；同時維持原有授權界線，不跨 session 做長程規劃，也整理主文重複內容與殘留備註。

## Acceptance
1. `whats-next` 明確要求在判斷時先對照最終目標（上限為完成或合併當前 branch，不含跨 session 長程規劃），排出到終點所需的剩餘步驟，並在既有授權內連續執行所有可行步驟，而不是只做單一步驟就停下回報。
2. 既有授權界線維持不變：未獲明確授權的新目標、推送、合併（如 `close-out` 或決策點 ③）、對外傳送資料或豁免驗收，仍必須停下等待使用者決定；已獲授權的 `close-out` 或 Loom 站點流程則直接接手連跑至合併或下一個必要停點。
3. 主文結構精簡並釐清兩種觸發時機（「目標導向連跑」與「Loom 變更以外的完成前最低檢查」），移除與執行無關的殘留備註（`"Output samples and description-only selection measure different things..."`），且總字數不超過原本（1,138 字）。
4. `loom-workflow` 既有 `whats-next` 測試與新增測試全部通過。

## Constraints
- 不加入 hook、每回合強制提醒或背景排程。
- 不取代 `roadmap`（跨 session 長程規劃）或 `goal-create`（`/goal` 條件產生），也不繞過 Loom 的人類決策點 ①②③。
- 僅修改 `loom-workflow` plugin，依規範同步其 patch 版號與發佈中繼資料。

## Out of scope
- 跨 session 長程規劃與 `ROADMAP.md` 維護
- 宿主層 Stop / PreInvocation hook 或強制觸發機制
- 修改 `loom-code`、`loom-design` 或其他 `loom-workflow` skill 的流程規則

## Open questions
- none
