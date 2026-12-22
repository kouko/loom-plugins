# coding-style 檔案開頭說明：第一行寫法明確化與收尾
originator: kouko
kind: engineering
needs-design: no — changes skill rule text and fixes edge cases in the existing comment checker; no user-facing CLI arguments or output format change
status: confirmed 2026-12-17
intent_confirmed_sha: 446a41f74c6cf2507332aae5beb4e9942bd95434
publication: automatic — authorized 2026-12-17 by kouko

## Problem
coding-style 規定「第一行用一句話說明檔案用途」，但這句話有兩種讀法：agent 在 TypeScript 和 Swift 把一句話折成兩行，讓只看第一行的人或工具拿不到完整說明；規則也沒有說一行可以多長。另外，上一輪審查留下幾個小問題：規則寫「原生 doc comment」但各語言實際接受一般註解；Swift 沒寫 shebang 要留在第一行；空檔案不會被回報但規則寫「每個檔案」；Python 3.12 以前遇到含 NUL 字元的檔案時，檢查程式會直接當掉；解析失敗時只認三引號的 docstring；BOM 在程式碼裡寫成看不見的字元。

## Proposed outcome
規則寫明：第一行本身是一句完整的用途說明，長度不超過專案設定的行長，沒有設定時以 PEP 8 的 72 字元為參考；寫不進一行就把句子改短，不折行。規則用詞與各語言實際接受的註解一致，Swift 的 shebang 位置寫清楚，空檔案的處理在規則與檢查程式之間一致。檢查程式不再因為 NUL 字元當掉，解析失敗時也認得單引號 docstring。

## Acceptance
1. coding-style 寫明第一行是一句完整說明、不折行，並寫明行長依專案設定、沒有設定時以 72 字元為參考。
2. 只讀 coding-style 的全新 agent 寫新檔案時，第一行本身是一句完整的用途說明，沒有折到第二行。
3. 規則對「用哪種註解」與「空檔案」的說法和檢查程式的實際行為一致；Swift 的說明寫明 shebang 留在第一行。
4. 在專案支援的最低 Python 版本上，含 NUL 字元的 Python 檔案不會讓檢查程式當掉；解析失敗但以單引號 docstring 開頭的檔案不會被回報缺少說明。
5. 檢查程式原有的檢查（記錄改了什麼、重複程式碼、缺少開頭說明）對其他輸入的結果不變。

## Constraints
- user-decided 2026-12-17：第一行採「完整一句、不折行」；行長不寫死數字，依專案設定，沒有設定時以 PEP 8 的 72 字元為參考。
- 檢查程式不檢查第一行長度（避免替每個專案多加一條 lint 規則）。

## Out of scope
- 檢查程式判斷說明寫得好不好。
- 用 AIDEV-NOTE 這類標記註解寫給 agent 的約束。
- dbt model 檔頭格式。

## Open questions
- none
