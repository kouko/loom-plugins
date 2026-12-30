# 讓 dispatch_profile 任務分類的 complex 風險優先於 mechanical
originator: kouko
kind: engineering
needs-design: no — reverses classification precedence between complex and mechanical task evidence in dispatch_profile.py and its three reference copies; no user-facing command, screen, or file format changes
status: confirmed 2026-12-30
intent_confirmed_sha: 4d7604daaef904fed73abbcd2784bd68d1c01637
publication: automatic — authorized 2026-12-30 by kouko

## Problem
`loom-code/scripts/dispatch_profile.py` 的 `_classify()`（以及 `build`、`write-plan`、`closing-review` 三份 `dispatch-profile.md`）目前先判斷 `mechanical` 三個欄位是否全為 `true`，才往下判斷 `complex` 的五個高風險欄位。

當一個任務同時帶有高風險證據（如 `trust_boundary`、`irreversible_decision`、`changed_consumed_interface`、`multiple_plausible_causes`、`inconsistent_evidence`）且符合 `mechanical` 三個欄位時，會被錯誤判為 `mechanical` 而降級一階 model，在未來若調降一般任務 effort 時會進一步放大高風險任務被誤降級的風險。

## Proposed outcome
調整分類優先序，讓五個 `complex` 高風險欄位皆優先於 `mechanical`（包含確定性的 `changed_consumed_interface` 變更亦採安全優先）：

1. `loom-code/scripts/dispatch_profile.py` 的 `_classify()` 改為先檢查 `COMPLEX_FIELDS`（任一為 `true` 即回傳 `complex`），再檢查 `MECHANICAL_FIELDS`（三個全為 `true` 才回傳 `mechanical`），其餘回傳 `ordinary`。
2. 同步更新三份必須位元組完全一致的 `dispatch-profile.md`（`loom-code/skills/build/references/dispatch-profile.md`、`loom-code/skills/closing-review/references/dispatch-profile.md`、`loom-code/skills/write-plan/references/dispatch-profile.md`），先列出 `complex` 清單再以 `Otherwise` 列出 `mechanical` 清單（維持清單導語最後一個 code span 分別為 `` `complex` `` 與 `` `mechanical` ``，確保 `test_dispatch_profile_contract.py` 解析正常）。
3. 於 `loom-code/tests/test_dispatch_profile_resolver.py` 補上混合證據參數化測試（全部 3 個 `mechanical` 欄位為 `true` 搭配任一或多個 `complex` 欄位，以及跨 `economy`/`standard`/`frontier` 的路由結果），並保留既有 `test_mechanical_route_computes_each_model_tier`。

| 輸入條件 | 結果 |
| --- | --- |
| 任一 `COMPLEX_FIELDS` 為 `true`（不論 `MECHANICAL_FIELDS` 是否全為 `true`） | 判為 `complex`（依 `complex` 規則升階或維持高階，不降階） |
| 無任何 `COMPLEX_FIELDS` 為 `true`，且 3 個 `MECHANICAL_FIELDS` 全為 `true` | 判為 `mechanical`（維持既有降階規則） |
| 未滿足上述條件 | 判為 `ordinary`（維持既有規則） |
| 無效欄位或值類型錯誤 | 維持既有 `InputError` 驗證行為 |

預計的檔案清單（依 `cdbb3f9` 的現況推估）：

| 動作 | 檔案 | 用途 | 這次的內容 |
| --- | --- | --- | --- |
| 新增 | `docs/loom/intent/2026-12-30-dispatch-profile-complex-precedence.md` 與 `docs/loom/2026-12-30-dispatch-profile-complex-precedence/` | 變更紀錄 | intent、plan、reviews、attestation 等流程產物 |
| 修改 | `loom-code/scripts/dispatch_profile.py` | 任務分類器 | `_classify()` 先檢查 `COMPLEX_FIELDS` 再檢查 `MECHANICAL_FIELDS` |
| 修改 | `loom-code/skills/build/references/dispatch-profile.md`、`loom-code/skills/closing-review/references/dispatch-profile.md`、`loom-code/skills/write-plan/references/dispatch-profile.md` | 派發規則文件 | 同步調整為 `complex` 優先於 `mechanical`，保持三份位元組一致 |
| 修改 | `loom-code/tests/test_dispatch_profile_resolver.py` | 分類器測試 | 新增混合證據參數化測試 |
| 修改 | `loom-code` 的 `.claude-plugin/plugin.json`、衍生 manifest、`CHANGELOG.md`、各語言 `README*.md`、根目錄 `README.md` 與 `loom-code/tests/test_write_plan_station_text.py` | 版號 | 依 `AGENTS.md` 同步升 minor 版 `3.136.0` → `3.137.0` |
| 刪除 | 無 | — | 不刪除檔案 |

## Acceptance
1. 在 `loom-code/scripts/dispatch_profile.py` 中，當全部 3 個 `MECHANICAL_FIELDS` 皆為 `true` 且 5 個 `COMPLEX_FIELDS` 中任一個（或多個）同時為 `true` 時，`_classify()` 回傳 `complex`（且 `initial` 路由依 `complex` 規則升階或維持高階，不降階）。
2. 純 `mechanical`（3 個 `MECHANICAL_FIELDS` 全 `true` 且無任何 `COMPLEX_FIELDS` 為 `true`）、`ordinary`（未滿足上述條件）、無效欄位驗證與不支援 profile 的既有 fallback 行為維持不變。
3. `loom-code/skills/build/references/dispatch-profile.md`、`loom-code/skills/closing-review/references/dispatch-profile.md` 與 `loom-code/skills/write-plan/references/dispatch-profile.md` 三份文件位元組完全一致，均明訂 `complex` 優先於 `mechanical`，且維持 `test_dispatch_profile_contract.py` 所需的清單標記格式。

## Constraints
- 保留 `test_dispatch_profile_resolver.py::test_mechanical_route_computes_each_model_tier` 測試名稱（受 `test_dispatch_profile_contract.py` 註冊檢查）。
- 維持三份 `dispatch-profile.md` 位元組完全一致（受 `test_skill_capability_boundaries.py` 檢查）。
- `loom-code` 的版號、CHANGELOG、衍生 manifest 與 README 須依 `AGENTS.md` 同步更新。

## Out of scope
- 調整一般審查（`ordinary`）的 effort 上限或新增 model tier。
- 修改 `COMPLEX_FIELDS` 或 `MECHANICAL_FIELDS` 的欄位清單。

## Open questions
- none
