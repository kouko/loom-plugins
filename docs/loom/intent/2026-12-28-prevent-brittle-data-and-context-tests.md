# Prevent brittle data and context tests in loom-code tests standard
originator: kouko
kind: engineering
needs-design: no — prose-only update to loom-code skill references and contract tests; touches no interface surfaces
status: confirmed 2026-12-28
intent_confirmed_sha: 99bb40f
publication: automatic — authorized 2026-12-28 by kouko

## Problem
`loom-code/skills/engineering-quality/references/tests-standard.md` 目前只涵蓋實作耦合與模組入口規則，對「資料敏感（寫死會隨資料擴充變動的總數、唯一筆數、單一詞條歷史特例、對成長中資料集鎖死全文快照雜湊）」與「環境／時間敏感（直接依賴真實時鐘、時區、未隔離的外部環境或共用可變狀態）」沒有規範，且 §2 的 `known-good literal` 未區分小型固定 fixture 與真實成長資料集。這導致 agent 寫出脆弱測試，合法補充資料或換環境就會把無關分支卡死，且 reviewer 在 `tests` 維度缺乏明文依據攔截。

## Proposed outcome
- 在 `loom-code/skills/engineering-quality/references/tests-standard.md` 補上資料與環境敏感度規則（並釐清 §2 與小型固定 fixture 的邊界）：
  1. 邏輯測試使用小型固定 fixture 驗證精確結果；對持續擴充的真實資料只驗證不變量／屬性（如防誤刪、引用完整性、包含關係、與定義檔數量一致），不寫死總數、唯一結果數或單一歷史特例。
  2. 快照測試僅用於穩定契約或已剝離變動欄位的小範圍輸出；持續擴充的資料集不在單元測試鎖死全文雜湊，完整 diff 留給資料發布檢查。
  3. 測試不直接依賴真實系統時間、時區、本機路徑、未隔離的外部網路或測試間共用可變狀態；時間與外部環境須注入或隔離。
- 在 `loom-code/skills/closing-review/references/lenses.md` 的 `tests` 維度列舉清單同步納入該規則，讓 reviewer 審查時有明確依據。
- 更新 `loom-code/tests/test_tests_standard_text.py` 釘選新增的規則句與 `lenses.md` 指標，並依 repo 規範 bump `loom-code` patch 版號與相關 metadata。

### 預期變更檔案（依目前 repo 狀態估算，無檔案刪除）

| 檔案 | 變更類型 | 用途與本變更內容 |
|---|---|---|
| `loom-code/skills/engineering-quality/references/tests-standard.md` | 修改 | 新增 §7 資料與環境敏感度規則，並釐清與 §2 `known-good literal` 的邊界 |
| `loom-code/skills/closing-review/references/lenses.md` | 修改 | 在 `tests` 維度列舉清單補上資料與環境敏感度指標（不重述細則） |
| `loom-code/tests/test_tests_standard_text.py` | 修改 | 釘選新增規則句與 `lenses.md` 指標，確認規則僅存在於 SSOT |
| `loom-code/.claude-plugin/plugin.json`、`loom-code/.codex-plugin/plugin.json`、`loom-code/plugin.json`、`loom-code/package.json`、`loom-code/CHANGELOG.md`、`loom-code/README*.md`、`README.md`、`loom-code/tests/test_write_plan_station_text.py` | 修改 | `loom-code` patch 版號 bump 與衍生 manifest／README／pin test 同步 |
| `docs/loom/intent/2026-12-28-prevent-brittle-data-and-context-tests.md`、`docs/loom/2026-12-28-prevent-brittle-data-and-context-tests/*` | 新增 | 本變更的 intent、plan、審查紀錄與 attestation |

## Acceptance
1. `loom-code/skills/engineering-quality/references/tests-standard.md` 明確規範資料敏感（邏輯用小型固定 fixture、真實成長資料只測不變量／屬性、不寫死總數／歷史特例、不在單元測試鎖死成長資料集的全文快照雜湊）與環境／時間敏感（隔離時鐘、時區、本機路徑、外部網路與共用可變狀態）均為 finding，且與 §2 的 `known-good literal` 無衝突。
2. `loom-code/skills/closing-review/references/lenses.md` 的 `tests` 維度清單納入這項規則，使獨立 reviewer 審查時能據以標記 finding。
3. `loom-code/tests/test_tests_standard_text.py` 釘選新增規則句且確認規則僅存在於 `tests-standard.md`（未在 `engineering-baseline.md`、`lenses.md` 或 `adversarial.md` 重述）。
4. `loom-code` 版號依 repo 規範完成 patch bump，且所有衍生 manifest、CHANGELOG、README 與版號 pin test 保持一致。

## Constraints
- 規則只寫在 `tests-standard.md`（SSOT），`lenses.md` 僅列舉條目名稱指向它，不重述細則。
- 不新增新的 checker 規則或外部工具依賴。

## Out of scope
- 不修改其他專案的既有測試檔案。
- 不引入新的測試框架（如 Hypothesis）或變更 `loom_checker.py` 程式碼。

## Open questions
- none
