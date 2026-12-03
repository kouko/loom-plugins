# 讓 loom-visualization 畫得出可讀的 DAG，並讓對齊檢查看得到純 ASCII 連線
originator: kouko
kind: engineering
needs-design: no — 修正既有 Skill 的範例與檢查腳本，不新增使用者介面或多狀態流程
evidence: [loom-workflow/skills/loom-visualization/templates/12-task-dependencies.md, loom-workflow/skills/loom-visualization/scripts/glyphs.py]
status: confirmed 2026-12-03
intent_confirmed_sha: 3ec0a728237b95e5799bc74dcd71d150369925b4
publication: automatic — authorized 2026-12-03 by kouko

## Problem

用 loom 內建的視覺化 Skill 畫 dbt model 的 lineage（多個上游分叉、匯流到下游的依賴圖）時，畫出來的圖比 monkey-skills 的 ascii-graph 差很多。2026-12-03 的實例（約 25 個 model 匯流到一張新表）：

- 圖用 `+-->`、`|` 這種純 ASCII 畫，節點只寫代號，要另外對照一張表才知道是哪個 model。
- 有四個節點（X1～X4）沒有任何連線；A3 究竟流向 A2 還是直接流向新表，從圖上看不出來。
- 對照表把五個 model 名稱塞進同一格，表寬約 170 欄，在終端機裡換行亂掉。
- 這張圖照規定交給對齊檢查，結果是「沒有問題」：檢查腳本只認得框線字元（`┌ │ ┬` 等），完全看不到 `+ - |` 畫的線。同樣的斷線改用框線字元畫，檢查就會報錯。

影響：使用 loom 的人拿到看不懂又可能畫錯的依賴圖，而 Skill 規定的驗證步驟沒有發現任何問題，模型也就不會自己修正。

## Proposed outcome

loom-visualization 遇到 DAG／lineage 這類分叉加匯流的依賴圖時，會引導模型用框線字元分層畫圖，每個節點直接寫名稱，分叉和匯流用接點字元清楚表示，畫出完整、方向明確的圖。對齊檢查也要能檢查純 ASCII（`+ - |`）畫的連線，不再因為看不到這些線就直接放行。

## Acceptance

1. Skill 的圖形分類會把 DAG／lineage（多上游分叉、匯流）導到一個用框線字元分層畫、以接點表示分叉和匯流的範例；依賴關係的範例不再教 `+-->` 純 ASCII 畫法。
2. 用更新後的 Skill 重畫 2026-12-03 那份 dbt lineage（與對照表相同的 model 與上下游關係），結果是框線字元圖：每個 model 至少有一條連線，每條匯流的方向從圖上可以看出來，節點直接寫 model 名稱（太長時才縮寫，縮寫要有對照）；如果附對照表，一格只放一個 model；這張圖通過對齊檢查。
3. 對齊檢查對一張用 `+ - |` 畫、有斷線或接點錯位的圖回報錯誤（附行號與欄位），對同一張畫對的圖回報沒有問題。
4. 對齊檢查對現有所有框線字元範例與測試的判定不變。
5. Skill 內有完整的框線字元表（細線、圓角、粗線、雙線、虛線、接點、箭頭，以及各自的建議用途），內容涵蓋 monkey-skills ascii-graph 0.6.1 的同一張表；手畫圖時，Skill 會引導模型先讀這張表。
6. 完整套件測試通過；loom-workflow 版號、CHANGELOG 與 README 版號同步更新。

## Constraints

- 只改 loom-visualization Skill 內的說明、範例與檢查腳本；腳本仍只用 Python 標準函式庫，資料夾維持單層。
- SKILL.md 維持在 repo 規定的長度上限內。
- 本 repo 公開：不提交那份 lineage 的原始 model 名稱與說明；驗收用的資料改用同樣上下游結構、同樣名稱長度的匿名化版本。

## Out of scope

- 自動排版 DAG 的產生器（之前討論的選項 C）。
- 「有 shell 就不用 Mermaid」的規則，以及在 DAG 太密時改用 Mermaid 的退路。
- monkey-skills 的 ascii-graph（另一個 repo）。
- 每個 model 用框線各自框起來、框內同時寫 model 名稱和說明，再用線連起來的畫法：使用者 2026-12-03 表示這是最想要的樣子，等這次完成後再另外討論。

## Open questions
- none
