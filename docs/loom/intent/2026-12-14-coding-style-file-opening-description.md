# coding-style 規定一般程式碼檔案的開頭說明
originator: kouko
kind: engineering
needs-design: no — changes skill rule text and adds one finding to the existing comment checker; no user-facing CLI arguments or output format change
status: confirmed 2026-12-14
intent_confirmed_sha: 6d037afeade83784d6543327fa942d7ee43e1989
publication: automatic — authorized 2026-12-14 by kouko

## Problem
coding-style 目前對 Python、TypeScript、Shell、Swift 檔案的開頭註解沒有任何規定（只有 dbt model 有檔頭格式）。agent 寫新檔案時，有時完全沒有說明檔案用途，有時寫進作者、日期或修改紀錄這類會過時的內容；讀程式碼的人和 agent 打開檔案時，得先讀完程式才知道這個檔案在做什麼。

## Proposed outcome
coding-style 規定四種語言的每個檔案（含小檔案與一次性腳本）都以該語言原生的文件註解開頭：第一行一句話說明檔案用途，需要時再補一小段（誰會呼叫它、程式碼看不出來的背景）；不寫作者、日期、修改紀錄；不加結構化欄位，除非有工具會讀它。註解檢查程式會指出缺少開頭說明的檔案。

## Acceptance
1. coding-style 寫明上述規則，並為 Python、TypeScript、Shell、Swift 各自說明開頭說明放在哪裡（含 Shell／Python 有 shebang 行時的位置）。
2. 只讀 coding-style 的全新 agent，被要求新寫一個檔案時，寫出的檔案以一句話用途說明開頭，且不含作者、日期或修改紀錄。
3. 註解檢查程式對四種語言中缺少開頭說明的檔案各回報一次，對已有開頭說明的檔案（含 shebang 在前的檔案）不回報。
4. 註解檢查程式原有的兩種檢查（記錄改了什麼的註解、重複程式碼的註解）對同樣的輸入結果不變；dbt model 的規則與檢查不受影響。

## Constraints
- 只做「有沒有開頭說明」的機器檢查，不判斷說明寫得好不好。
- 規則適用於小檔案與一次性腳本，不設例外。

## Out of scope
- 專案資料夾結構（由 architecture-design 負責）。
- dbt model 檔頭格式。
- 授權聲明（license／SPDX）行的規定。
- 用固定開頭的標記註解（例如 AIDEV-NOTE）把給 agent 的約束寫在程式碼旁邊（user-decided 2026-12-14：這次不做，之後遇到 agent 不遵守規則再另開改動）。

## Open questions
- none
