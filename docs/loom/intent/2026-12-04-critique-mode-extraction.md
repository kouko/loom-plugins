# 縮短 critique 的入口內容並保留既有評估行為
originator: kouko
kind: engineering
needs-design: no — 既有模式與輸出契約維持不變；本次調整 skill 內容的放置與條件式讀取，不新增對外介面或行為狀態。
evidence: [loom-workflow/skills/critique/SKILL.md]
status: confirmed 2026-12-04
intent_confirmed_sha: c2e638192d2e82213a5745f2e3c70fff9697150a
publication: automatic — authorized 2026-12-04 by kouko

## Problem
使用者希望縮短 Loom skill 的 SKILL.md。現有 critique 入口同時包含兩種評估模式的完整程序，即使任務只需要其中一種，也會讀到另一種模式的內容；目前只能讀取整份入口再辨識所需程序。

## Proposed outcome
critique 的入口更短，agent 能按任務選擇所需的評估程序，同時保留原有的判斷規則與必要輸出。

## Acceptance
1. critique 的 SKILL.md 字數低於變更前版本，交付證據列出相同計量方式下的前後入口字數、完整 skill 套件字數，以及代表路徑實際讀取的檔案與內容量。
2. 單一模式的評估能讀取該模式的完整程序，無須讀取另一模式的完整程序；需要先篩選再逐項評估的多提案任務仍遵循既有模式順序。
3. 既有模式選擇、共同規則、各模式判斷規則、必要輸出與適用邊界均保留；拆分前後的代表案例未出現因遺漏規則而改變的評估行為，未能驗證的部分明確揭露。
4. 搬移後的內容與引用均可從 skill 的正式入口找到並正確讀取；獨立安裝時可完成既有任務，不依賴本 repo 的開發紀錄或其他 plugin 的內部路徑。

## Constraints
- 本輪只處理 critique，保留原本的判斷規則與輸出要求。
- 入口保留模式選擇、共同規則與多項提案先篩選再逐項評估的順序；兩種模式的完整程序移到 references。
- 保留前輪評估報告與證據，不覆寫為已驗證的改寫結果。

## Out of scope
- 其他 Loom skills 的縮減或流程表搬移。
- 新的評估模式、判斷標準、輸出格式或 skill 觸發描述調整。
- 將入口字數減少宣稱為已證明的整體 token、費用或輸出品質改善。

## Open questions
- none
