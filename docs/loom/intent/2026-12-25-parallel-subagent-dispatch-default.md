# 預設平行分派互不衝突的 subagent 工作（Build、驗收與收尾審查）
originator: kouko
kind: engineering
needs-design: no — 只改 loom-code 的站點執行指引與測試，沒有使用者直接操作的畫面或 CLI 介面
evidence: [docs/loom/intent/2026-12-25-loom-memory-entry-file-check.md]
status: confirmed 2026-12-25
intent_confirmed_sha: bd888cbd0634ae8e58e5a27cd1330b6b560d8d21
publication: automatic — authorized 2026-12-25 by kouko

## Problem
實際使用紀錄（`ekotoba` 專案 2026-12-23 至 12-25 的長 session，166 則訊息、367 次 `Agent` 呼叫）顯示，即使工作包含大量彼此獨立的項目（驗收項目、資料查證、多組獨立任務），agent 預設仍只派 **1 個** subagent 依序做完。使用者必須反覆催問 8 次「能不能多開 subagent 加速」，agent 每次才臨時平行拆當下那一步；寫進私有記憶也無法解決長 session 壓縮與規則慣性。

根因是現行 `loom-code` 站點指引預設單數派工：`build/references/implementation.md` 僅將平行派工寫為 `optional`，`closing-review/references/acceptance.md` 寫成「派一個 `acceptance-tester`」，`reviewer-dispatch.md` 也未明確要求同回合平行派出所有獨立審查者。

## Proposed outcome
在 `loom-code` 的 `Build` 實作、`closing-review` 驗收測試與收尾審查中，預設在開工前先判斷哪些工作彼此獨立，並於同一回合平行分派多個 subagent；僅在會改動同一批檔案、共用符號或有明確先後依賴時才依序執行。

## Acceptance
1. `loom-code/skills/build/references/implementation.md` 明確要求在派工前先檢查當前波次／批次內哪些任務具獨立檔案集合或獨立唯讀查證範圍，並於同一回合預設平行分派（重疊檔案、共用符號或先後依賴者維持依序執行）。
2. `loom-code/skills/closing-review/references/acceptance.md` 明確允許並預設將多條互不相關的驗收條件平行分派給多個 fresh-context `acceptance-tester` 執行，最後統一彙整成單一份 `acceptance-test-report.md` 與證據檔（維持原有 `Tried on ... at <sha>` 與 fresh-context 獨立性規則）。
3. `loom-code/skills/closing-review/references/reviewer-dispatch.md` 明確要求在 `finalize-review --check` 通過後，於同一回合平行派出所有 `data.reviewer_floor` 位獨立審查者（除非宿主不支援並行）。
4. `loom-code` 既有與新增測試（驗證上述三份指引確實要求預設平行與相依例外，且未弱化 fresh-context／檔案不重疊限制）全部通過，並依規範同步 patch 版號與發佈中繼資料。

## Constraints
- 不改變 `loom_checker.py`、`attestation.json` 格式或 `acceptance-test-report.md` 的必要格式與獨立性要求。
- 不讓會修改相同檔案或有 producer/consumer 相依的工作平行執行。
- 僅修改 `loom-code` plugin。

## Out of scope
- 新增全域 hook 或排程器強制平行派工
- 修改 `loom-design` 或 `loom-workflow`
- 修改 Antigravity / Codex 宿主自身的並行執行上限

## Open questions
- none
