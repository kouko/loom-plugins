# 把 dbt-model-style 的內容與機制併入 coding-style
originator: kouko
kind: engineering
needs-design: no — changes skill text and bundled scripts of the coding-style skill only; no user-facing CLI, API or UI surface
status: confirmed 2026-12-13
intent_confirmed_sha: 7e60e1d227c2bb4badd90dec8859147c4a19793c
publication: automatic — authorized 2026-12-13 by kouko

## Problem
寫 dbt model 的規範（CTE 結構、`final` 不寫邏輯、欄位註解、Redshift 語法、config、檔頭與檔頭檢查程式）只存在 loom-workflow 的 dbt-model-style。coding-style 是 loom-code 裡管程式碼風格的 skill，卻把 SQL 標成「待 dbt 整合後補足」而不處理。kouko 的最終目標是只留一個 coding-style，讓 dbt model 和一般 SQL 都照同一套規範寫；目前規範分在兩個 plugin，這個目標沒有起點。

## Proposed outcome
coding-style 擁有 dbt-model-style 的全部內容與機制（規則、範例 model、自我檢查清單、檔頭檢查程式），只用 coding-style 就能照現行 dbt 規範寫出 dbt model。dbt-model-style 暫時保留，原本用它的人不受影響。這一步不改任何 dbt 規則本身。

## Acceptance
1. coding-style 的 skill 資料夾內含 dbt-model-style 的全部規則、範例 model、自我檢查清單與檔頭檢查程式，且 coding-style 的 SKILL.md 指示寫 dbt model 時要讀哪些檔、跑哪個檢查。
2. 一個只讀 coding-style（不讀 dbt-model-style）的全新 agent，被要求寫一個 dbt model 時，寫出的 model 符合 dbt 規範的核心規則（`final` CTE 無邏輯與無別名、引用上游的 CTE 大寫並 `SELECT *`、欄位註解寫商業定義），並實際跑 coding-style 內附的檔頭檢查程式且通過。
3. 對同一批 dbt model 檔案，coding-style 內附的檔頭檢查程式與 dbt-model-style 原本的檔頭檢查程式給出相同的結果（相同的通過／失敗與相同的錯誤）。
4. dbt-model-style 仍然存在，用它寫 dbt model 的行為與合併前相同。

## Constraints
- dbt 規則本身不改：本次只搬移與接線，不新增、刪除或改寫任何 dbt 規則。
- skill 資料夾維持扁平（subfolder 內不可再開 subfolder）。
- 兩個 plugin 的版號依 repo 規則升版。
- user-decided — 過渡期間 dbt-model-style 保留完整內容，與 coding-style 內的副本並存，並以檢查確保兩份內容一致（kouko，2026-12-13，選項 A）。

## Out of scope
- 把 CTE 與結構規則套用到一般（非 dbt）SQL。
- 刪除 dbt-model-style。
- 把 dbt 規則拆成「通用 SQL／Redshift／dbt」三層。
- 擴充 coding-style 的註解檢查程式去讀 SQL 的 `--` 註解。

## Open questions
- none
