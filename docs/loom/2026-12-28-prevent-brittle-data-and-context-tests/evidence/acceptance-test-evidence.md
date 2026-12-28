# Prevent brittle data and context tests in loom-code tests standard — acceptance test evidence

Tried on 2026-12-28, in a clean copy of the project at 107422220.

## 1. `loom-code/skills/engineering-quality/references/tests-standard.md` 明確規範資料敏感（邏輯用小型固定 fixture、真實成長資料只測不變量／屬性、不寫死總數／歷史特例、不在單元測試鎖死成長資料集的全文快照雜湊）與環境／時間敏感（隔離時鐘、時區、本機路徑、外部網路與共用可變狀態）均為 finding，且與 §2 的 `known-good literal` 無衝突。
- How I tried it: Read `loom-code/skills/engineering-quality/references/tests-standard.md` (§2 and §7) and ran `uv run --isolated --with-requirements requirements-package-tests.lock pytest loom-code/tests/test_tests_standard_text.py loom-code/tests/test_write_plan_station_text.py -q`.
- What came back: §7 defines rules for small fixed fixtures (explicitly cross-referencing the known-good literals in §2), invariants/properties over growing real datasets, rejecting hardcoded mutable totals/unique-match counts/single historical exceptions as findings, rejecting full-text hashes of growing datasets in unit tests as findings, and rejecting tests coupled to ambient context (real system clocks, time zones, local paths, unisolated network, shared mutable state across tests) as findings. All 43 tests passed in 0.27s.
- Evidence: `loom-code/skills/engineering-quality/references/tests-standard.md:69-84`; `test_tests_standard_text.py::test_moved_rules_stated_once_in_standard_only` passed (43 passed in 0.27s).

## 2. `loom-code/skills/closing-review/references/lenses.md` 的 `tests` 維度清單納入這項規則，使獨立 reviewer 審查時能據以標記 finding。
- How I tried it: Ran `uv run --isolated --with-requirements requirements-package-tests.lock pytest loom-code/tests/test_tests_standard_text.py loom-code/tests/test_write_plan_station_text.py -q`, which executes `test_standard_exists_and_lens_row_cites_it`.
- What came back: `test_standard_exists_and_lens_row_cites_it` passed, confirming the `| tests |` row in `lenses.md` includes `tests coupled to mutable data or ambient context` and cites the consulted `tests` standard without restating the rules.
- Evidence: `loom-code/tests/test_tests_standard_text.py::test_standard_exists_and_lens_row_cites_it` passed (43 passed in 0.27s).

## 3. `loom-code/tests/test_tests_standard_text.py` 釘選新增規則句且確認規則僅存在於 `tests-standard.md`（未在 `engineering-baseline.md`、`lenses.md` 或 `adversarial.md` 重述）。
- How I tried it: Read `loom-code/tests/test_tests_standard_text.py` and ran the pytest command above.
- What came back: `MOVED_RULES` and `RULE_SENTENCES` pin all §7 sentences; `test_moved_rules_stated_once_in_standard_only` verified each rule appears exactly once in `tests-standard.md` and is absent from `engineering-baseline.md`, `lenses.md`, and `adversarial.md`.
- Evidence: `loom-code/tests/test_tests_standard_text.py:39-41,72-80`; `test_moved_rules_stated_once_in_standard_only` passed (43 passed in 0.27s).

## 4. `loom-code` 版號依 repo 規範完成 patch bump，且所有衍生 manifest、CHANGELOG、README 與版號 pin test 保持一致。
- How I tried it: Ran `python3 scripts/sync_codex_manifests.py --check --all`, inspected the `version` field of all four `loom-code` manifest JSON files, and ran `loom-code/tests/test_write_plan_station_text.py`.
- What came back: `sync_codex_manifests.py --check --all` exited 0; all four manifests (`loom-code/.claude-plugin/plugin.json`, `loom-code/.codex-plugin/plugin.json`, `loom-code/plugin.json`, `loom-code/package.json`) report version `3.134.1`; `test_write_plan_station_text.py` passed (`test_current_release_metadata_is_synchronized` included in 43 passed in 0.27s).
- Evidence: `sync_codex_manifests.py --check --all` exit 0; all four manifests at `3.134.1`; `test_write_plan_station_text.py` passed (43 passed in 0.27s).
