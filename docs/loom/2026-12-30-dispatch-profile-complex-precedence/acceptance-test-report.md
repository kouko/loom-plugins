# 讓 dispatch_profile 任務分類的 complex 風險優先於 mechanical — 試用結果

Tried on 2026-12-30, in a clean copy of the project at fece4d171. How I tried
each line and what came back: `docs/loom/2026-12-30-dispatch-profile-complex-precedence/evidence/acceptance-test-evidence.md`.

## 你要求的項目，逐條確認

| # | 你要求的項目 | Verdict | 發生了什麼 | Re-run |
|---|---|---|---|---|
| 1 | 在 `loom-code/scripts/dispatch_profile.py` 中，當全部 3 個 `MECHANICAL_FIELDS` 皆為 `true` 且 5 個 `COMPLEX_FIELDS` 中任一個（或多個）同時為 `true` 時，`_classify()` 回傳 `complex`（且 `initial` 路由依 `complex` 規則升階或維持高階，不降階）。 | works | 混合高風險證據與純 mechanical 欄位的自動化測試全部通過（共 246 項測試通過，該結果由即將在驗收前執行的完整自動化測試套件保護，失敗即擋下）。 | — |
| 2 | 純 `mechanical`（3 個 `MECHANICAL_FIELDS` 全 `true` 且無任何 `COMPLEX_FIELDS` 為 `true`）、`ordinary`（未滿足上述條件）、無效欄位驗證與不支援 profile 的既有 fallback 行為維持不變。 | works | 純 `mechanical`、`ordinary`、無效欄位錯誤與不支援 profile fallback 的自動化測試全部通過（共 246 項測試通過，該結果由即將在驗收前執行的完整自動化測試套件保護，失敗即擋下）。 | — |
| 3 | `loom-code/skills/build/references/dispatch-profile.md`、`loom-code/skills/closing-review/references/dispatch-profile.md` 與 `loom-code/skills/write-plan/references/dispatch-profile.md` 三份文件位元組完全一致，均明訂 `complex` 優先於 `mechanical`，且維持 `test_dispatch_profile_contract.py` 所需的清單標記格式。 | works | 三份參考文件的 SHA-256 完全相同，且合約與邊界測試全部通過（共 246 項測試通過，該結果由即將在驗收前執行的完整自動化測試套件保護，失敗即擋下）。 | — |

## 對你既有的資料做了什麼

Nothing — it only touched files this change created and updated the plugin's own classification logic, reference copies, tests, and release metadata. No existing user data or saved state was modified.

## 我替你做的決定

- **全部五個 high-risk 欄位一律優先於 `mechanical`** — 包含確定性的 `changed_consumed_interface` 變更，皆採安全優先原則避免高風險任務被誤降階；若未來想讓特定確定性欄位例外，需要調整分類順序並同步更新三份參考文件與測試。
- **minor 版號升至 `3.139.0`** — 因為計畫中已有先前的版本，由 `3.138.0` 升至 `3.139.0` 並透過同步腳本更新衍生 manifest；若要調整版號須重新同步 release metadata。

## 這次變更前就存在的問題

Nothing — no older problem was found.

## 沒有自動化測試執行的已變更程式碼

Nothing — an automated test runs every program that changed.

## 你要求我跳過的步驟

Nothing — no step was skipped.

## 我不確定你是否想要的事項

Nothing.
