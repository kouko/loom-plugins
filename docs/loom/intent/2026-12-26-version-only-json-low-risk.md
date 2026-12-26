# 只改版號的 JSON 檔判為低風險
originator: kouko
kind: engineering
needs-design: no — 只改 checker 的判斷，沒有碰到宣告的介面表面
status: open

## Problem
只把 JSON 檔裡的版本號加一，審查仍會被當成高風險，需要較多審查者。原因是低風險的判斷只認得 `.md`、`.mdx`、`.rst`、`.txt` 四種檔案。任何用 loom 的專案在 `package.json` 改版號，都會多花一次審查。

PR #35 做過這個功能，但因為落後 main 太多而關閉；關閉時的說明寫著「未在 main；如需要另開新的小變更重做」。

## Proposed outcome
JSON 檔只有版本欄位不同時，機械判斷為低風險。

## Acceptance
1. 一個既有的 JSON 檔只有 `version` 欄位改變時，判為低風險。
2. 同一個檔案還有其他欄位改變、檔案是新增的，或內容不是合法的 JSON 時，維持高風險。

## Constraints
- none

## Out of scope
- JSON 以外的設定檔，例如 `pyproject.toml`、`Cargo.toml`。

## Open questions
- 這是 2026-09-19 確認過的舊需求，審查規則之後改過很多次；開始前需要重新確認是否仍值得做。
