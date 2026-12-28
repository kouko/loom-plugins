# Prevent brittle data and context tests in loom-code tests standard — 我試了什麼與結果

Tried on 2026-12-28, in a clean copy of the project at 107422220. How I tried
each line and what came back: `docs/loom/2026-12-28-prevent-brittle-data-and-context-tests/evidence/acceptance-test-evidence.md`.

## 你要求的每一條，逐條驗證

| # | 你要求的內容 | Verdict | 發生了什麼 | Re-run |
|---|---|---|---|---|
| 1 | `loom-code/skills/engineering-quality/references/tests-standard.md` 明確規範資料敏感（邏輯用小型固定 fixture、真實成長資料只測不變量／屬性、不寫死總數／歷史特例、不在單元測試鎖死成長資料集的全文快照雜湊）與環境／時間敏感（隔離時鐘、時區、本機路徑、外部網路與共用可變狀態）均為 finding，且與 §2 的 `known-good literal` 無衝突。 | works | 規範文件第 7 節已完整寫明資料與環境敏感度規則並明確指向第 2 節，相關自動化測試已通過（完整測試套件也會在驗收前執行並於失敗時阻擋）。 | — |
| 2 | `loom-code/skills/closing-review/references/lenses.md` 的 `tests` 維度清單納入這項規則，使獨立 reviewer 審查時能據以標記 finding。 | works | 審查清單的 `tests` 維度已納入這項條目指標且未重述細則，自動化測試已通過（完整測試套件也會在驗收前執行並於失敗時阻擋）。 | — |
| 3 | `loom-code/tests/test_tests_standard_text.py` 釘選新增規則句且確認規則僅存在於 `tests-standard.md`（未在 `engineering-baseline.md`、`lenses.md` 或 `adversarial.md` 重述）。 | works | 釘選測試已涵蓋所有新增規則句，並驗證它們只出現在單一來源文件，未在其他參考文件中重述，自動化測試已通過。 | — |
| 4 | `loom-code` 版號依 repo 規範完成 patch bump，且所有衍生 manifest、CHANGELOG、README 與版號 pin test 保持一致。 | works | 所有設定檔同步檢查通過，四份 manifest 皆為 `3.134.1`，版號釘選測試全數通過。 | — |

## 對你既有的資料做了什麼

Nothing — it only touched files this change created.

## 我替你做的決定

Nothing — every choice was either yours or forced.

## 你叫我跳過的步驟

Nothing — no step was skipped.

## 我不確定你是否想要的事

Nothing.
