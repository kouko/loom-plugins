# 讓驗收範圍在確認需求時就說清楚，並重整所有驗收規則
originator: kouko
kind: engineering
needs-design: no — changes only the agent-facing rules for writing Acceptance lines and running acceptance testing; the report keeps its sections, columns and verdict words, and no command, screen or file format changes
status: confirmed 2026-12-30
intent_confirmed_sha: af53c570f9fdccfd10a0adae9f2152b8359c7054
publication: automatic — authorized 2026-12-30 by kouko

## Problem
使用 loom 的人常要等很久才拿到驗收結果。近兩週 172 次驗收 agent 執行裡，最慢的 12 次占了 32% 的工作時間。

- **大量同類項目**：規則要求條件的每個部分都測過或試過，卻沒說大量項目能不能抽查。驗收者曾把上百個詞條逐一檢查。
- **長時間量測**：規則沒說能不能採用實作時留下的量測紀錄。有一次驗收光是等重複量測就花了 83 分鐘。
- **驗收後的處理不一致**：規則沒說驗收發現的重要問題要不要先修再送審。有一次問題已寫在驗收報告裡仍直接送審，多跑了一輪修正和確認。
- **規則越來越長又分散**：驗收者會用到的三份規則，從 12 月 22 日的約 1,860 字增加到約 3,110 字，寫條件和修正後重驗的規則又在別的檔案，部分內容重複。

## Proposed outcome
使用者在確認需求時，就知道哪些項目會全部檢查、哪些只抽查幾個。驗收照約定的範圍做，報告寫明實際看了多少；沒有約定時，仍然全部檢查。驗收規則依執行順序排列，同一條規則只寫一次。

```mermaid
flowchart TD
  A[寫驗收條件] --> B{一條條件涵蓋大量同類項目?}
  B -- 否 --> C[照現在的方式寫，全部檢查]
  B -- 是 --> D{涉及金錢、刪除或改寫資料、權限?}
  D -- 是 --> C
  D -- 否 --> E[條件寫明程式檢查全部的哪些內容，以及抽查幾個；使用者一起確認]
  C --> F[驗收]
  E --> F
  F --> G{條件要求長時間或重複量測?}
  G -- 否 --> H[照條件的範圍測試或操作]
  G -- 是 --> I{實作時的紀錄完整，之後的改動也不影響結果?}
  I -- 否 --> J[照條件完整量測]
  I -- 是 --> K[核對紀錄，再實際跑一次]
  K --> L{結果相符?}
  L -- 否 --> J
  L -- 是 --> M[寫報告，註明抽查幾個或採用哪份紀錄]
  J --> M
  H --> M
  M --> N{有條件失敗，或發現重要問題?}
  N -- 是 --> O[先修正] --> P[重驗受影響的條件] --> M
  N -- 否 --> Q[送審]
```

- **抽查發現錯誤時**，該條件不能寫「可用」。修正後要檢查所有項目有沒有同類錯誤，再另外抽查同樣數量、先前沒看過的項目。
- **量測紀錄完整**，是指有執行的指令、原始輸出和當時的程式版本。
- **變更前就有的問題**，如果被這次變更造成更嚴重、更常發生或開始影響這次的結果，就算這次的問題；其餘照舊只告訴使用者。
- **先修再送審**仍受現有的修正與審查次數上限限制；修不好、或修正需要改變需求時，停下來告訴使用者。

預計的檔案清單（依 `9ccee64af` 的現況推估）：

| 動作 | 檔案 | 用途 | 這次的內容 |
| --- | --- | --- | --- |
| 新增 | `docs/loom/intent/2026-12-30-bounded-acceptance-testing.md` 與 `docs/loom/2026-12-30-bounded-acceptance-testing/` | 變更紀錄 | 需求、計畫、規則搬移對照、驗收和審查紀錄 |
| 修改 | `loom-design/skills/capture-intent/SKILL.md` | 寫需求的規則 | 大量同類項目的條件要寫明檢查範圍 |
| 修改 | `loom-code/skills/write-plan/references/confirm-intent.md` | 沒裝 loom-design 時寫需求的規則 | 同上 |
| 修改 | `loom-code/agents/acceptance-tester.md` | 驗收者的規則 | 抽查、量測紀錄、舊問題的判斷；依執行順序重整 |
| 修改 | `loom-code/skills/closing-review/references/acceptance.md` | 安排驗收的規則 | 先修再送審；依執行順序重整 |
| 修改 | `loom-code/skills/closing-review/references/acceptance-test-report.md` | 驗收報告的格式說明 | 寫明抽查數量的方式；去掉重複說明，章節、欄位和結果用詞不變 |
| 修改 | `loom-code/skills/closing-review/references/fixes.md` | 修正問題的規則 | 分開送審前和送審後的修正 |
| 視需要修改 | `loom-code/skills/closing-review/SKILL.md`、`loom-code/skills/build/` 與 `loom-code/agents/implementer.md` | 前後步驟的規則 | 只改會互相矛盾的句子，以及實作時怎麼留下量測紀錄 |
| 修改 | `loom-code/tests/`、`loom-design/tests/` 裡檢查這些規則的測試 | 測試 | 跟著規則位置調整；實際要改哪些，重整後才能確定 |
| 修改 | `loom-code` 與 `loom-design` 的版號、`CHANGELOG.md`、各語言 `README` 和根目錄 `README.md` | 發版 | 兩個 plugin 都升 minor 版 |
| 刪除 | 無 | — | — |

## Acceptance
1. 條件涵蓋大量同類項目時，給使用者確認的需求寫明哪些內容由程式檢查全部、哪些抽查幾個；有沒有安裝 loom-design 都一樣。
2. 約定抽查的條件，驗收只檢查約定的範圍，報告寫明總數和抽查數量。
3. 沒有約定抽查，或涉及金錢、刪除或改寫資料、權限的條件，仍然檢查全部項目。
4. 抽查發現錯誤時，該條件不會寫成「可用」；修正後會檢查全部項目有沒有同類錯誤，再抽查先前沒看過的項目。
5. 條件需要長時間或重複量測時，紀錄完整且仍適用就核對紀錄並實際跑一次；紀錄缺漏、過期或結果不符時，完整重新量測。
6. 驗收有條件失敗或發現重要問題時，修正並重驗後才會送審。
7. 被這次變更擴大的舊問題，會列為這次的問題，而不是變更前就有的問題。
8. 重整前的每條驗收規則都有對照紀錄，寫明現在的位置或刪除的理由，沒有規則無故消失。
9. 加入新規則後，上面列為「修改」的六個規則檔總字數仍比重整前（7,653 字）少。

## Constraints
- 不新增檢查程式、報告章節、欄位或流程步驟。
- 抽查數量由每個變更在確認需求時決定，loom 的規則不寫固定數字。
- 已確認的舊需求沒有寫抽查時，照舊全部檢查。
- 驗收仍由沒有參與實作的 agent 進行，審查維持在驗收之後。

## Out of scope
- 驗收以外的 loom 規則。
- 讓驗收和審查同時進行。
- 減少審查人數、改變審查標準，或讓 reviewer 不重跑測試。
- ekotoba 的查詢速度。

## Open questions
- none
