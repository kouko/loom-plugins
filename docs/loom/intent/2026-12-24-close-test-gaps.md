# 處理測試沒有保護到的地方
originator: kouko
kind: engineering
needs-design: no — 只改測試，沒有使用者直接操作的畫面或指令改變
status: confirmed 2026-12-24
intent_confirmed_sha: 263a0f4b5705bbc14ac9746260bc27fd15a8c149
publication: automatic — authorized 2026-12-24 by kouko

## Problem
整理測試時記下了 9 個既有缺口：規則或程式被改壞時測試不會發現，或測試本身有缺陷。其中一個實際檢查後確認存在，但影響比原先記錄的小，其餘 8 個還沒有確認。

## Proposed outcome
每個缺口都確認過是否存在、後果多大；後果嚴重的補上，不可能失敗的測試修好或刪除，後果小的只記錄。

## Acceptance
1. 9 個缺口都有紀錄，寫明怎麼確認、是否存在、改壞後的實際後果，以及處理方式和原因。
2. 後果嚴重的缺口補上後，把該規則或程式改壞時測試會失敗，意思不變的改動不會失敗；補在既有的測試檔，沒有新增測試檔。
3. 缺口清單中不可能因所述功能壞掉而失敗的測試，已修好或刪除。
4. 測試總行數不增加，並寫明實際行數。
5. 工具程式和給 agent 的說明沒有改變，版本資料和更新紀錄除外。
6. 完整測試通過，包含實際呼叫 agy 的測試。

## Constraints
- 不使用外部審查。
- 後果小的缺口不補測試。

## Out of scope
- 尋找清單以外的新缺口
- 修改涉及同意和安全規則的既有測試

## Open questions
- none
