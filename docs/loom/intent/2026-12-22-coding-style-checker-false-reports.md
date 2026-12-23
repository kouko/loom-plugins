# coding-style 註解檢查程式減少誤報
originator: kouko
kind: engineering
needs-design: no — fixes wrong findings of an existing internal comment checker and corrects rule and README wording; command arguments and output format stay the same
status: confirmed 2026-12-23
publication: automatic — authorized 2026-12-23 by kouko
intent_confirmed_sha: d937987c9a36512109baf55d08b65b7cbccd8127

## Problem
coding-style 要求 agent 寫完程式後執行註解檢查程式，並修正它回報的每一項。2026-12-22 在這個 repo 掃描 740 個檔案，27 個註解回報中有 22 個是錯的：

| 誤報原因 | 數量 |
|---|---|
| 把 Python 字串裡的文字當成註解 | 11 |
| 一段註解折成多行時，把後面的行單獨判斷 | 5 |
| 只比對字詞而看錯意思，或把標記當成註解內容 | 6 |

照規則做的 agent 會去改原本正確的註解，甚至改到字串內容。另外，四處 README 仍寫 SQL 規則要等 dbt 整合，但 coding-style 在 2026-12-16 已包含 dbt model 規則，讀者會以為還不能用。

## Proposed outcome
檢查程式不再因為字串內容或註解折行而誤報；仍可能出現的誤報，由 agent 先確認是否真的違規，再決定要不要修。README 對 dbt 的說明符合現況。

## Acceptance
1. Python 字串裡以 `#` 或 `//` 開頭的行，不會被回報為註解問題。
2. 一段註解折成連續多行時，不會因為後面某一行的開頭字詞而被回報。
3. 2026-12-22 測得的誤報中，前兩類共 16 個不再出現；當時正確的 5 個仍會被回報。
4. coding-style 要求 agent 逐項確認檢查程式的回報，只修正確實違規的註解，並說明判定為誤報的項目。
5. 缺少檔案開頭說明的檢查結果不變；無法解析的 Python 檔案仍能完成檢查。
6. 四處 README 說明 coding-style 已包含 dbt model 規則，且一般 SQL 尚未涵蓋。

## Constraints
- 檢查程式的使用方式、輸出格式和結束代碼不變。

## Out of scope
- 完全消除只比對字詞造成的誤報。
- 增加新的違規偵測，例如目前抓不到的「v2 rewrites this block」。
- 拆分檢查程式或重組 coding-style 的檔案。
- 合併各語言說明中重複的通用規則。
- 刪除 loom-workflow 的 dbt-model-style。

## Open questions
- none
