# main 更新後沿用審查結果，只查合併後的影響
originator: kouko
kind: engineering
needs-design: no — 只改變檢查程式判斷審查紀錄是否有效的條件和流程說明，沒有新的畫面或指令；所有分支都已寫在 Proposed outcome
status: confirmed 2026-12-30
intent_confirmed_sha: 8cfc435feec5c2bc9856e6aeafd78e101825e9fe
publication: automatic — authorized 2026-12-30 by kouko

## Problem
審查通過後 main 一更新，loom 就要重做全部驗證，或請使用者決定是否略過，即使 PR 自己的內容沒有改變。原因是審查紀錄對應整個 repo 的內容。

2026-10-20 到 2026-12-30 之間，183 個有審查紀錄的 PR 中有 42 個（23%）遇到，共 51 次；從併入 main 到產生新紀錄，中位數是 13 分鐘。重做也會用掉審查次數上限。所有使用 loom 的專案都可能遇到。

## Proposed outcome
PR 自己的內容沒有改變時，沿用原本的審查和驗收結果，只檢查和 main 合起來的影響。程式每次都從 repo 重新計算，依序檢查：

| 順序 | 檢查 | 不符合時 |
|---|---|---|
| 1 | PR 自己的內容和審查時相同；版本號和更新紀錄可以因併入而調整 | 照現在的方式完整重驗 |
| 2 | 兩邊沒有改到其他相同的檔案 | 照現在的方式完整重驗 |
| 3 | 合起來的完整測試通過 | 修正後完整重驗 |
| 4 | 一個沒參與開發的 agent 檢查合起來的影響，並重測受影響的驗收條件，沒有發現問題 | 修正後完整重驗 |

四項都符合，審查紀錄才有效，過程不詢問使用者。main 再更新一次，就從第 1 項重新檢查。

預計修改的檔案（依 2026-12-30 的 repo 估計）：

| 動作 | 檔案 | 用途 |
|---|---|---|
| 修改 | `loom-code/scripts/loom_checker/` 的 `attestation.py`、`digest.py`、`verification.py`、`command_handlers/finalize.py` | 判斷能否沿用，並記錄新的測試和檢查結果 |
| 修改 | `loom-code/contract/` 的 `manifest.yaml`、`templates/attestation.json` | 紀錄格式 |
| 修改 | `loom-code/skills/closing-review/` 的 `SKILL.md`、`references/convergence.md`；`loom-code/skills/ship/references/close-out.md` | 流程說明 |
| 新增、修改 | `loom-code/tests/` | 回歸測試 |
| 新增、修改 | 這次變更的需求、計畫和驗收紀錄；版本檔、更新紀錄、README | 紀錄與發布 |

## Acceptance
1. PR 內容沒變、測試通過且獨立檢查沒有問題時，審查紀錄有效，不需要兩位審查者重審。
2. PR 內容有其他改變、兩邊改到其他相同檔案，或測試失敗時，審查紀錄無效；併入 main 時夾帶的修改也算改變。
3. 紀錄中自稱通過，但重新計算不符時，判為無效。
4. 用過去 51 次案例全數檢查「內容是否改變」和「是否改到其他相同檔案」的判斷：兩邊改到其他相同檔案的 16 次，全部要求完整重驗。
5. 重現 PR 220 的情況時，不能沿用原本的審查結果。
6. 準備 3 組「測試通過，但兩邊規則互相矛盾」的案例，各檢查 3 次；9 次中至少找出 8 次。
7. 這樣的重驗不計入審查次數上限，也不會詢問使用者。

## Constraints
- 不修改 `PRINCIPLES.md`。
- 「減少打斷」（`2026-12-30-reduce-post-confirmation-stops`）合併後才開始修改 repo。
- 合併 PR 前另外詢問使用者。

## Out of scope
- 縮短完整測試的時間。
- 修改 loom 建議專案採用的 GitHub 設定。

## Open questions
- none
