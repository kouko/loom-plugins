# 固定外部審查工具的 repo 允許單次變更取消外部審查
originator: kouko
kind: engineering
needs-design: no — 只改內部檢查程式、agent 執行的 skill 說明與測試，沒有使用者直接操作的畫面或 CLI 介面
evidence: [docs/loom/intent/2026-12-24-remove-external-review-consent-record.md]
status: confirmed 2026-12-24
intent_confirmed_sha: d44749a1683f23e3cbdb01aea34de30fa58e8334
publication: automatic — authorized 2026-12-24 by kouko

## Problem
當 repo 在 `docs/loom/KICKOFF-DEFAULTS.md` 設定了固定外部審查工具（例如 `second-vendor: codex`）時，若使用者針對某次變更明確要求「這次不要送外部審查」：

- agent 會依最新指示不傳送資料給外部工具，但收尾審查的檢查程式（`loom_checker/reviewers.py` 的 `selected_outside_family`）無法記錄「本次取消」，只能退回讀取 repo 的固定設定。
- 收尾審查因此要求該外部工具的審查結果，回報 `selected outside vendor has no reviewer verdict` 而無法產生審查證明。
- 使用者目前沒有理想做法：送出會違反本次決定、改掉 repo 設定會影響其他變更且容易忘記改回、跳過審查證明則無法正常完成收尾。

## Proposed outcome
在設定固定外部審查工具的 repo 中，使用者可以針對單一變更明確取消外部審查；該次變更只進行原本的內部審查即可通過收尾審查並產生審查證明，不影響 repo 的固定設定，且最終報告會明確顯示本次取消了外部審查。

## Acceptance
1. repo 設定固定外部審查工具（`claude`、`codex` 或 `gemini`）且本次變更明確記錄取消外部審查時，收尾審查不要求該外部工具的審查結果，內部審查達標即可產生有效審查證明，且 `docs/loom/KICKOFF-DEFAULTS.md` 維持不變。
2. 未記錄本次取消時，固定外部審查工具的既有行為不變（仍要求該外部工具的審查結果，缺少時拒絕產生審查證明）。
3. 本次取消外部審查只能在收到使用者明確取消指示時寫入，並在最終報告中清楚標示本次已由使用者取消外部審查，避免 agent 自行略過。
4. 若本次變更在取消後使用者又明確重新指定外部審查工具，以最新的使用者選擇為準。
5. 現有外部審查與收尾審查的測試及新增測試全部通過。

## Constraints
- 不改變 `docs/loom/KICKOFF-DEFAULTS.md` 的固定外部審查設定，也不影響其他變更。
- 不削弱固定外部審查工具在未取消時的收尾檢查，也不允許 agent 未經使用者明確取消就自行略過外部審查。
- 沿用現有的單次變更選擇紀錄位置，不另外引入新的設定檔或獨立機制。

## Out of scope
- 補齊兩條安全規則的測試與「第三次修正往上一層」的提交訊息層次紀錄（tab 1 提到的第 2、3 項，可另開變更處理）
- 變更本 repo 的 `second-vendor: suggest` 設定
- 支援新的外部審查工具或修改外部審查的執行協定

## Open questions
- none
