# 跨語言 coding style 與註解撰寫規範 skill
originator: kouko
kind: engineering
needs-design: no — SKILL.md 屬 skill/gate artifact，非使用者介面 surface；interface-surfaces globs 不涵蓋 skill
evidence: [loom-code/skills/engineering-quality/references/code-design-standard.md, loom-workflow/skills/dbt-model-style/SKILL.md]
status: confirmed 2026-12-10
intent_confirmed_sha: 4b71288b535dd2fdd44ad127c037834d980c465c
publication: automatic — authorized 2026-12-10 by kouko

## Problem
loom 目前沒有跨語言的 coding style 或註解撰寫規範。`dbt-model-style` 只涵蓋 dbt SQL；`code-design-standard` 只涵蓋設計層面（命名、抽象、Rule of Three），不觸及格式或註解。因此 agent 在寫 Python、TypeScript、Shell、Swift 程式碼，以及寫臨時的一次性程式碼時，沒有統一的註解與風格標準可依循，註解品質不穩定，常見的 LLM 反模式（在註解裡記錄這次改動、逐行重述程式在做什麼、改程式後沒同步註解）沒有機制擋下。

## Proposed outcome
一個放在 `loom-code` 的 coding-style skill，以 `dbt-model-style` 的骨架為基礎，定義跨語言的註解規範：對外介面必寫註解、函式內只解釋 why 或非顯而易見的意圖、流程重要節點與非顯而易見邏輯允許 inline 註解方便人讀、禁止在註解中記錄改動與重述程式；格式交由各語言現有的 formatter，不重寫格式規則。涵蓋 Python、TypeScript、Shell、Swift 四種語言，且寫臨時的一次性程式碼的 agent 也遵守同一套規範。

## Acceptance
1. 新的 coding-style skill 位於 `loom-code/skills/coding-style/`，SKILL.md 遵循 repo 的 skill 規範（單層 subfolder、token 上限、module criteria、測試位於 `loom-code/tests/`），獨立安裝時可完成既有任務，不依賴本 repo 的開發紀錄或其他 plugin 的內部路徑。
2. SKILL.md 定義通用註解規則，至少涵蓋：對外介面/公開項目必寫註解、函式內註解只解釋 why 或非顯而易見意圖、流程重要節點與非顯而易見邏輯允許 inline 註解、禁止在註解中記錄此次改動、禁止重述程式在做什麼。規則以通用原則為主；SQL 相關規範（如對外界面必寫註解、final CTE 只能挑欄位+註解、註解不能用 emoji、改說明三處一起改等）預留待 dbt-model-style 整合完成後作為共用參考或延攬，不在此技能版本中硬性納入。
3. 提供四種語言的 reference（Python、TypeScript、Shell、Swift），各定義該語言的 docstring/註解慣例與 formatter 指引；格式規則指向現有 formatter，不逐條重寫縮排或空白規則。
4. skill 的適用範圍明確涵蓋「臨時/一次性程式碼」；fresh-context agent 依照 skill 寫一個臨時 script 時，輸出符合 SKILL.md 的註解規則（僅通用規則，SQL 細節待 dbt 整合後補足）。
5. 若有機械化檢查（checker 或驗證腳本），其對禁止模式（例如註解中有「此次改了什麼」）的代表案例有可重算的 pass/fail 結果（僅針對通用規則，SQL 細節待 dbt 整合後補足）。
6. `dbt-model-style` 保持不變、不併入；coding-style 與 `engineering-quality` 的職責界線在 SKILL.md 中明確標示：coding-style 處理註解風格與介面說明，engineering-quality 處理命名、抽象、Rule of Three 等設計層面規則。coding-style 中關於 dbt-model-style 的規則說明標記為「預留待 dbt 整合後補足」。

## Constraints
- 放於 `loom-code` plugin。
- 第一批語言：Python、TypeScript、Shell、Swift。
- 註解取向：對外介面必寫 + 函式內只寫 why + 流程重要節點與非顯而易見邏輯允許 inline 註解。
- 臨時/一次性程式碼也要遵守同一套規範。
- 沿用 `dbt-model-style` 的 MUST/SHOULD/MAY + (adapt) 分層與 self-check 模式。
- 格式交由 repo 現有 formatter，不逐條重寫格式規則。
- 遵循 repo 的 skill conventions（扁平結構、token 上限、module criteria、測試位置）。

## Out of scope
- 併入或搬移 `dbt-model-style`；dbt 維持獨立 skill。
- 涵蓋上述四種以外的語言。
- 工程設計規則（命名、抽象、Rule of Three 等，屬 `engineering-quality`）。
- 對外 UI、CLI、API 變更。
- 新增或改動 lint 工具、formatter 或 CI 配置。

## Open questions
- none
