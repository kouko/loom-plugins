# 讓完整測試的時間上限可以由專案設定
originator: kouko
kind: engineering
needs-design: no — 在既有專案設定檔加一個單值設定並補充既有的逾時訊息，不新增畫面、指令參數或多狀態流程
status: confirmed 2026-12-30
intent_confirmed_sha: b774dd8e505b7f879c78fc59d3596ecf89cc8777
publication: automatic — authorized 2026-12-30 by kouko

## Problem
loom 結案時會跑專案的完整測試，每個測試指令最多跑 600 秒，超過就中止並判定失敗。目前只能用環境變數 `LOOM_PROBE_RUN_TIMEOUT` 調整，但沒有任何說明文件提到它，逾時訊息也沒有說怎麼調整。環境變數也不會跟著專案走，每個人、每個執行環境都要自己設定。

測試較久的專案會受影響：已有專案跑到 501 秒，再增加一些測試就會無法結案，而使用者看不出該怎麼處理。

## Proposed outcome
專案可以在 `docs/loom/KICKOFF-DEFAULTS.md` 寫一行 `- test-timeout: <秒數> — <原因> (<日期>)`，指定每個測試指令最多跑幾秒。這個上限適用於 Build 結尾的完整測試、結案時重跑的完整測試，以及結案時重跑的對抗測試程式，範圍和現在的 600 秒相同。環境變數 `LOOM_PROBE_RUN_TIMEOUT` 移除，設定檔是唯一來源。

| 情況 | 結果 |
| --- | --- |
| 沒有寫 `test-timeout` | 上限維持 600 秒 |
| 寫了 1 到 999999 的整數 | 使用該秒數 |
| 寫了其他內容（文字、0、負數、小數、空白、超過 999999） | 測試開始前就停止，指出錯誤的值和正確寫法，不會悄悄改用 600 秒 |
| 測試超過上限 | 中止並判定失敗；訊息寫出目前上限，以及要在哪個檔案寫哪一行來調高 |

預計的檔案清單（依 `6a7385d` 的現況推估）：

| 動作 | 檔案 | 這次的內容 |
| --- | --- | --- |
| 新增 | `docs/loom/intent/2026-12-30-configurable-suite-time-limit.md`、`docs/loom/2026-12-30-configurable-suite-time-limit/` | 這次變更的需求、計畫、審查與驗收紀錄 |
| 修改 | `loom-code/scripts/loom_checker/probes.py`、`command_handlers/package_tests.py`、`command_handlers/finalize.py` | 讀取設定、檢查數值、補充逾時訊息 |
| 修改 | `loom-code/contract/manifest.yaml`、`loom-code/contract/templates/KICKOFF-DEFAULTS.md`、`loom-code/scripts/loom_checker.py` 的說明文字、`loom-code/skills/build/references/integration.md` | 宣告並說明新設定 |
| 修改 | `loom-code/tests/` 的相關測試 | 新增設定與逾時訊息的測試；原本使用環境變數的測試改用設定 |
| 修改 | `docs/loom/ROADMAP.md` | 移除已完成的「Suite timeout」項目 |
| 修改 | `loom-code` 的版號檔、`CHANGELOG.md`、各語言 README、根目錄 README | 升 minor 版 |
| 刪除 | 無 | 不刪除檔案 |

## Acceptance
1. 專案設定寫了 `test-timeout`（1 到 999999 的整數）時，Build 結尾的完整測試、結案時的完整測試和對抗測試程式都以該秒數為上限。
2. 專案沒有寫這個設定時，上限仍是 600 秒。
3. 測試超過上限時，訊息寫出目前的上限秒數，以及要在哪個檔案寫哪一行來調整。
4. 設定值不是 1 到 999999 的整數時，測試不會開始，訊息指出錯誤的值和正確寫法。
5. 設定 `LOOM_PROBE_RUN_TIMEOUT` 不再影響上限，程式與現行文件中不再有這個變數（歷史紀錄與更新紀錄除外）。
6. 設定的專案範本和說明列出這個設定的寫法、預設值與適用範圍。

## Constraints
- 以 PR 交付，不自行合併。
- 先寫失敗的測試，再做最小改動。

## Out of scope
- 縮短測試時間
- 修改其他專案的設定
- 外部審查與 git 指令各自的時間上限

## Open questions
- none
