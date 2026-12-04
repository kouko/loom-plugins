# 讓 loom-visualization 的 DAG 框內同時寫名稱與說明，並可用寬圖
originator: kouko
kind: engineering
needs-design: no — 擴充既有 Skill 的 DAG 範例、產生器與檢查腳本，不新增使用者介面或多狀態流程
evidence: [loom-workflow/skills/loom-visualization/templates/12-task-dependencies.md, loom-workflow/skills/loom-visualization/scripts/checks_ascii.py, loom-workflow/skills/loom-visualization/scripts/gen_flow.py, docs/loom/2026-12-03-visualization-dag-drawing/lineage-fixture.md]
status: confirmed 2026-12-04
intent_confirmed_sha: 0b5b9dd22e306ed1adf38a93bf7d5abae43f52fc
publication: automatic — authorized 2026-12-04 by kouko

## Problem

PR #197 之後，loom-visualization 畫 DAG／dbt lineage 時，框裡只寫 model 名稱，每個 model 的用途要另外對照一張表；讀圖的人得在圖和表之間來回看。使用者 2026-12-03 表示最想要的是「每個 model 一個框，框內寫名稱和說明」。

另外兩個現況問題：

- 寬度規則是約 72 欄，超過就拆成多張子圖。使用者的終端機整個 tab 是 202 欄，名稱長的 lineage（最長 55 字元）被迫拆成好幾張，匯流關係散在不同圖裡。
- 對齊檢查會把一般文字誤判成連線：一行裡的 `|` 正下方剛好是含 `v` 的單字（例如 `run a | b` 下一行 `via ssh`），檢查就報錯，模型會去「修正」本來正確的內容。

## Proposed outcome

DAG／lineage 可以畫成「每個節點一個框，框內是名稱、分隔線、最多三行說明」的樣式；原本「圖只寫名稱、說明放表格」的樣式保留，並由 Skill 寫明什麼情況用哪一種。寬圖的寬度上限預設 180 欄，使用者可以改。對齊檢查不再把一般文字的 `|` 誤判成連線。

## Acceptance

1. 一段一般文字中 `|` 正下方是含 `v` 的單字（例如 `run a | b` 下一行 `via ssh`），對齊檢查回報沒有問題；之前能抓到的純 ASCII 斷線，仍然回報錯誤。
2. Skill 提供框內樣式：每個節點一個框，框內第一行是名稱，接一條分隔線，再接最多三行說明；畫出來的圖通過對齊檢查。
3. Skill 寫明框內樣式與「圖＋表格」樣式各自在什麼條件下使用；使用者明確要求其中一種時，照使用者的要求畫。
4. 寬圖的寬度上限預設 180 欄，使用者可以改成別的數字；圖在上限內就不拆成多張。
5. 用框內樣式重畫匿名化 lineage（29 個 model、35 條邊，說明取自 fixture 的用途欄）：每個 model 都在圖上、每條邊都畫出來、名稱完整、說明不超過三行、最寬一行不超過 180 欄、通過對齊檢查。
6. 自動排版產生器與手畫範例兩種做法都在同一份匿名化 lineage 上試過，比較結果（邊是否正確、寬度、是否通過對齊檢查）記錄在 repo 裡；Skill 採用的做法與比較結果一致。
7. Skill 列出對齊檢查會跑的項目時，包含純 ASCII 連線檢查，並寫明表格與圖之間要空一行。
8. 完整套件測試通過；loom-workflow 版號、CHANGELOG 與 README 版號同步更新。

## Constraints

- 只改 loom-visualization Skill 內的說明、範例、產生器與檢查腳本；腳本只用 Python 標準函式庫，資料夾維持單層。
- SKILL.md 維持在 repo 規定的長度上限內。
- 本 repo 公開：只用匿名化的 lineage fixture，不提交原始 model 名稱與說明。
- 在 Claude Code session 內偵測不到終端機寬度（`tput cols` 回 80，實際 tab 是 202 欄），所以寬度不能以 session 內量到的值為準。
- user-decided — 兩種樣式的選擇由 Skill 寫死條件；使用者明確指定時照使用者的（2026-12-04「照推薦」）。
- user-decided — 產生器與手畫範例比較後只留勝出的一個，另一個在同一個改動內刪除（2026-12-04「照推薦」）。
- user-decided — 寬度用固定預設 180 欄、使用者可改，不做終端機寬度偵測（2026-12-04「照推薦」）。

## Out of scope

- monkey-skills 的 ascii-graph（另一個 repo）。
- Mermaid 版的 DAG 與「有 shell 就不用 Mermaid」的規則。
- 自動偵測終端機寬度。

## Open questions
- none
