# 如實標示審查用的模型
originator: kouko
kind: engineering
needs-design: no — 只改檢查程式的查核與既有 PR 說明、驗收報告的一段文字，沒有新的畫面或指令；所有分支都已寫在 Proposed outcome
status: confirmed 2026-12-30
intent_confirmed_sha: ab686ddbe86bbacb004541e74a72744b2bcedef7
publication: automatic — authorized 2026-12-30 by kouko

## Problem
使用者會刻意用第三方或本機模型執行 agent，但 loom 的審查紀錄由主代理自己填寫模型，檢查程式只確認欄位不是空白。PR 說明和驗收報告也沒有規定要寫出審查模型。結果是審查由本機模型執行，使用者卻被告知是 Anthropic 的模型，無法判斷這次審查有多可信。

repo 內 564 筆審查者紀錄中，179 筆寫的是「沿用主代理」或「無法得知」這類文字，4 筆把廠商寫成 Anthropic、模型卻是 Qwen。

選了其他廠商的審查時，「是否真的是不同廠商」的檢查也使用主代理自己填的廠商名稱，所以可能誤判為通過。

## Proposed outcome
產生審查紀錄時，檢查程式從執行紀錄讀取每位審查者的模型，不採用主代理填寫的名稱。結果寫進審查紀錄、PR 說明和驗收報告，之後合併前也看得到。

| 執行紀錄的情況 | 標示 |
|---|---|
| 寫的是 Claude，且直接連到 Anthropic | 已確認，列出模型名稱 |
| 寫的是其他模型 | 不是 Claude，列出紀錄中的名稱 |
| 寫的是 Claude，但經過自訂連線或其他雲端服務 | 無法確認，因為中間的服務可以換成別的模型而不改名稱 |
| 找不到紀錄，或使用 Codex CLI、Antigravity CLI、OpenCode | 無法確認；主代理或工具回報的名稱只列為「未核對」 |

只要有一位審查者不是 Claude 或無法確認，驗收報告就在最前面說明，並告訴使用者可以要求補審。流程照常進行，不詢問、不阻擋。

使用者選了其他廠商的審查時，改用查到的模型判斷是否為不同廠商；查到其實是同一家，就不算完成。無法確認時只標示，不阻擋。

預計修改的檔案（依 2026-12-30 的 repo 估計）：

| 動作 | 檔案 | 用途 |
|---|---|---|
| 修改 | `loom-code/scripts/loom_checker/` 的 `reviewers.py`、`attestation.py`、`command_handlers/finalize.py` | 讀取執行紀錄、判斷標示並存入審查紀錄 |
| 修改 | `loom-code/scripts/loom_checker/` 的 `rule_checks/publish.py`、`command_handlers/publish.py` | 沿用既有的 PR 說明檢查，比對標示 |
| 修改 | `loom-code/contract/manifest.yaml` | 審查紀錄多一個選填欄位 |
| 修改 | `loom-code/skills/closing-review/references/` 的 `finalization.md`、`acceptance-test-report.md`；`loom-code/skills/ship/references/draft.md` | 流程說明與報告範本 |
| 新增、修改 | `loom-code/tests/` | 回歸測試 |
| 新增、修改 | 這次變更的需求、計畫和驗收紀錄；版本檔、更新紀錄、README | 紀錄與發布 |

## Acceptance
1. 審查由本機模型執行、主代理卻填寫 Claude 時，PR 說明和驗收報告都顯示執行紀錄中的模型名稱，並寫明不是 Claude。
2. 直接連到 Anthropic 且紀錄是 Claude 時，顯示已確認的模型名稱。
3. 經過自訂連線，而紀錄仍寫 Claude 時，顯示「無法確認」與原因。
4. 找不到執行紀錄，或使用其他三種工具時，顯示「無法確認」，不推測模型。
5. PR 說明漏掉這段標示，或和審查紀錄不同時，無法開 PR，並顯示該補上的文字。
6. 標示結果不改變審查人數，不阻擋流程，也不詢問使用者。
7. 選了其他廠商的審查，但查到兩邊其實是同一家時，不算完成該項審查。
8. 公開的紀錄和 PR 只寫「經過自訂連線」，不含連線位址或金鑰。
9. 修改前已存在的審查紀錄仍然有效。

## Constraints
- 保留使用者選擇任何模型的自由。
- 審查不是由 Claude 執行或無法確認時只標示，不詢問、不自動補審（使用者 2026-12-30 選定）。
- 不增加新的關卡或規則，沿用既有的檢查程式。
- 執行紀錄只在本機讀取，不寫入對話內容。
- 等「減少打斷」、「減少核准提示」和「減少 main 更新後的重複驗證」合併後才開始修改 repo。
- 合併 PR 前另外詢問使用者。

## Out of scope
- 判斷哪個模型比較強，或限制可用的模型。
- 核對驗收、實作和攻擊測試的 agent 使用的模型。
- 讀取 Codex CLI、Antigravity CLI、OpenCode 的執行紀錄。

## Open questions
- none
