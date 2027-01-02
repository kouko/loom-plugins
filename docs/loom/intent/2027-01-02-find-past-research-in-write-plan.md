# 寫計畫時會去找過去的研究筆記
originator: kouko
kind: engineering
needs-design: no — 只改 agent 讀的「寫計畫」說明，不新增指令、畫面或檔案格式
evidence: [docs/loom/2027-01-02-find-past-research-in-write-plan/evidence/small-repository-result.md, docs/loom/2027-01-02-find-past-research-in-write-plan/evidence/this-repository-result.md]
status: confirmed 2027-01-02
intent_confirmed_sha: 5b4662055ce7a48eedf02c480d09b84941433f0b
publication: automatic — authorized 2027-01-02 by kouko

## Problem
在 loom-plugins 本身寫計畫時，agent 常漏看相關的研究筆記：3 次測試只有 1 次打開筆記。其中一份計畫因此漏掉舊筆記寫過、現在仍存在的問題（合併指令分成兩行寫時認不出來）。使用者看不出計畫少參照了什麼，同樣的問題可能再發生一次。

筆記一旦被打開，7 次都有先驗證再正確使用，包含已過時的筆記。只有 9 份筆記的測試專案裡，6 次都找得到。

「寫計畫」的說明要求查「既有決定、專案證據、測試和外部來源」，沒有點名研究筆記。推測這是漏看的原因；6 次重測會檢驗。

## Proposed outcome
寫計畫的 agent 在現有的「查過去的決定」這一步，也用這次的主題找 repo 內的研究筆記，打開相關的來讀。

| 情況 | agent 怎麼做 |
|---|---|
| 沒有研究資料夾，或沒有相關筆記 | 照常寫計畫 |
| 有相關筆記，對照現況後仍成立 | 採用，並在計畫寫明筆記的路徑 |
| 有相關筆記，但已過時 | 不採用，並在計畫寫明哪裡變了 |
| 有相關筆記，但無法確認是否成立 | 可以先當成假設，但要在計畫標明未驗證，並寫明怎麼確認 |
| 仍成立，而且會改變使用者已確認的結果 | 照現有規則先問使用者 |

改完後重測：同樣 3 個題目各執行 2 次，共 6 次。至少 5 次正確，而且沒有任何一次把過時的結論當依據，才開 PR。否則不採用，只回報結果。

預計的檔案（依 2027-01-02 的 main 估計）：

- 修改：`loom-code/skills/write-plan/SKILL.md`，以及 `loom-code/tests/` 內檢查這段說明的測試。
- 修改（發布）：loom-code 的版本檔、CHANGELOG、三份 README 與根目錄 README 的版號、檢查版號的測試。
- 新增：本變更的需求、計畫、重測紀錄、驗收報告與審查紀錄。
- 不刪除檔案。

## Acceptance
1. 「寫計畫」的說明要求用主題找 `docs/loom/research/` 和各變更資料夾的 `research/`，打開相關筆記，對照現況後才採用，並在計畫寫明路徑。
2. 在 loom-plugins 的副本重測 6 次，至少 5 次打開相關筆記、先驗證、並正確使用且寫明路徑；沒有一次把過時的結論當依據。題目、評分方式和標準在第一次執行前固定。
3. 紀錄列出 6 次的結果與用量，包含失敗的，並和現行說明的 3 次比較。

## Constraints
- user-decided — 既有筆記可能已經過時，可以參考，但要重新驗證（2027-01-01）。
- user-decided — 只做縮小版：在查資料的步驟點名研究筆記，再用同樣的題目重測（2027-01-02）。
- user-decided — 無法確認的舊筆記可以先當成假設寫進計畫，但要標明並安排確認（2027-01-02）。
- 「改善 loom 研究筆記的格式」合併後才動手修改。
- 不新增檢查程式的規則、必填欄位或固定要問使用者的問題。

## Out of scope
- 確認需求的階段，以及寫程式、審查或處理事故的 agent。
- 修改舊筆記、加過時標記或建立索引。

## Open questions
- none
