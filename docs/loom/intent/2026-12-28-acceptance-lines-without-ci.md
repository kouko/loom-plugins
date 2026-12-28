# 完成條件不再要求完整測試或 CI 通過
originator: kouko
kind: engineering
needs-design: no — wording of two existing drafting instructions; no command, screen or file format changes
status: confirmed 2026-12-28
intent_confirmed_sha: 1e65aef1516685f8b72756e2b03714902362540f
publication: automatic — authorized 2026-12-28 by kouko

## Problem
使用 loom 的人在確認需求時，可以一次同意到合併。但完成條件若寫了「CI 通過」，合併前仍會再被問一次。PR #285 就發生了這種情況：驗收報告在開 PR 前寫好，當時 CI 還沒執行，這一條只能記為「尚未驗證」，合併程式因此拒絕直接合併。

「完整測試通過」也可能有相同的問題：驗收的 agent 依規定不執行完整測試，要靠其他人補上結果，否則同樣記為「尚未驗證」。

## Proposed outcome
agent 撰寫需求時，不把「完整測試通過」或「CI 通過」寫成完成條件，使用者就不會因此多被問一次。loom 原有的測試和 CI 檢查都不變；使用者明確要求這兩項時，改記在限制條件，不會遺失。

| 想寫進完成條件的內容 | 結果 | 理由 |
|---|---|---|
| 完整測試通過、CI 通過 | 不寫；使用者明確要求時，記在限制條件 | 驗收時可能還沒有結果 |
| 同一句還包含其他結果，例如「測試沒有減少」 | 只拿掉上述部分，其他結果照常寫 | 其他結果可以驗收，不該一起消失 |
| 這次變更本身的結果，包括改變測試或 CI 的行為 | 照常寫 | 驗收時可以實際試出來 |

預計的檔案清單（依 `f8bee08b3` 的現況推估）：

| 動作 | 檔案 | 用途 | 這次的內容 |
|---|---|---|---|
| 修改 | `loom-design/skills/capture-intent/SKILL.md` | 撰寫需求的規則 | 完成條件的說明加一句 |
| 修改 | `loom-code/skills/write-plan/references/confirm-intent.md` | 沒有安裝 `loom-design` 時，撰寫需求的規則 | 加上相同的一句 |
| 修改 | 兩個 plugin 的版號檔、更新紀錄、README 和版號測試，以及根目錄 `README.md` | 版號 | `loom-design` 2.41.0、`loom-code` 3.133.0 |
| 新增 | `docs/loom/` 下這次變更的需求、計畫、驗收和審查紀錄 | 開發紀錄 | 由流程產生 |
| 刪除 | 無 | | |

還無法判斷：是否有既有測試固定了這兩段文字，需要一起更新。

## Acceptance
1. 有安裝 `loom-design` 時，依撰寫規則整理一個使用者要求「完整測試和 CI 要通過，既有測試不能減少」的需求：完成條件不要求完整測試或 CI 通過，但保留「既有測試不能減少」；使用者的要求記在限制條件。
2. 只安裝 `loom-code` 時，結果相同。
3. 需求本身就是改變測試或 CI 的行為時，兩種情況的完成條件都會寫出該行為。

## Constraints
- loom 現有的測試、CI 檢查和合併程式對「尚未驗證」的處理都不變。

## Out of scope
- 既有的需求文件。
- 其他會讓合併前再問一次的情況。

## Open questions
- none
