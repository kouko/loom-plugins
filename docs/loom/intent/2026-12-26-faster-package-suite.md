# 縮短完整 package 測試的時間
originator: kouko
kind: engineering
needs-design: no — internal test runner and tests; the command and its arguments stay the same
status: confirmed 2026-12-26
intent_confirmed_sha: 66d48ab0bae4b5163128e8e47ffa675fddb653dd
publication: automatic — authorized 2026-12-26 by kouko

## Problem
每個變更都要等完整測試，修正後還要再跑一次；PR #282 就跑了五次。電腦沒有其他重工作時，一次約 3 分鐘，使用者和 agent 都只能等。五組測試依序執行，其中最大的一組佔 132 秒。有一個檢查所有變更紀錄的測試單獨跑也要 43 秒，因為它啟動 3,774 次 git，而且變更紀錄越多就越慢。

## Proposed outcome
完整測試用更短的時間跑完同樣的檢查，結果同樣可靠。指令不變。

- 五組測試同時開始，不再一組等一組。某一組若不能安全地和其他組同時執行，就維持依序執行。
- 特別慢的測試減少重複啟動 git 等外部程式，檢查的內容不變。
- 兩種做法都要做，並逐項量測；沒有效果的修改不保留。

| 執行方式 | 情況 | 結果 | 理由 |
|---|---|---|---|
| 完整測試 | 全部通過 | 顯示每組結果，回報成功 | 和現在相同 |
| 完整測試 | 任何一組失敗 | 其他組仍跑完，列出所有失敗的組和內容，回報失敗 | 一次看到所有問題，不用修一個再跑一次 |
| 只跑指定的一組 | 通過或失敗 | 和現在相同 | CI 使用這種方式 |

預計的檔案清單（依 `a616d0f29` 的現況推估）：

| 動作 | 檔案 | 用途 | 這次的內容 |
|---|---|---|---|
| 修改 | `scripts/run_package_tests.py` | 執行完整測試的程式 | 五組同時執行，分組顯示結果 |
| 修改 | `tests/test_run_package_tests.py` | 上述程式的測試 | 檢查同時執行、失敗回報和輸出 |
| 修改 | `loom-code/tests/test_adversarial_change_store_programs.py` | 檢查變更紀錄中的程式位置 | 減少啟動 git 的次數 |
| 修改 | `loom-code/tests/test_delivery_stop.py`、`tests/test_loom_plugin_install_layout.py` | 其他較慢的測試 | 量測後有效才改 |
| 修改 | `loom-code` 的 `.claude-plugin/plugin.json`、`.codex-plugin/plugin.json`、`plugin.json`、`package.json`、`CHANGELOG.md`、`README.md`、`README.ja.md`、`README.zh-TW.md`、`tests/test_write_plan_station_text.py`，以及根目錄 `README.md` | 版號和更新紀錄 | 新的 patch 版 |
| 新增 | `docs/loom/` 下這次變更的需求、計畫、驗收和審查紀錄 | 開發紀錄 | 由流程產生 |
| 刪除 | 無 | | |

還無法判斷：除了表中的測試，是否還有其他慢的測試值得改；檢查程式共用的部分是否也要改。

## Acceptance
1. 沒有其他測試同時執行時，新舊版本交替各跑三次，新版完整測試時間的中位數至少縮短四分之一。
2. 改動前後執行的測試項目相同，沒有刪除、略過或放寬任何檢查；為新行為增加的測試除外。
3. 任何一組失敗時，完整測試回報失敗，並列出所有失敗的組和內容。
4. 新版連續執行三次，結果一致。
5. 只跑指定一組的方式和 CI 照常通過。

## Constraints
- 不減少任何測試。
- 執行完整測試的指令不變。

## Out of scope
- 驗收和審查 agent 的等待時間。
- CI 的執行方式。

## Open questions
- none
