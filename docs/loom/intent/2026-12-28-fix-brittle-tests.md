# Fix brittle tests
originator: kouko
kind: engineering
needs-design: no — repairs existing tests and their shared setup only; no command, screen or file format changes
status: confirmed 2026-12-28 (again the same day, with the three exceptions in Acceptance 4)
intent_confirmed_sha: 796b5b8ab657a865b3f0f64ee11203bb3663db31
publication: automatic — authorized 2026-12-28 by kouko

## Problem
維護這個 repo 的人會遇到產品沒壞、測試卻失敗的情況，得花時間查一個不存在的錯誤。2026-12-28 依測試準則第 7 節清查 341 個測試檔，找到兩類原因：

- 測試沿用執行者的環境。git 簽章無法使用、`LOOM_CODE_MODE=off` 或設定了 `GIT_CONFIG_GLOBAL` 時，會有數十到數百個測試失敗。設定了 `GIT_DIR` 時更嚴重：實測有 11 個測試 commit 和假的使用者名稱、email 寫進它指向的 repo，測試仍顯示通過。
- 測試綁死會變動的內容。契約檔升版、改寫一句 skill 說明、在文件段落加一行，都可能讓測試失敗。

目前只能逐一查看失敗的測試，再修改測試裡的數字，或清掉自己的環境設定後重跑。

## Proposed outcome
測試結果只取決於產品內容。執行者的 git 設定、git 環境變數、`LOOM_CODE_MODE` 和 zsh 設定不影響結果，測試也不會寫入執行者的其他 repo。正常更新文件、版號或 skill 說明時，不必跟著修改無關的測試數字。沒有保護作用的測試會移除；仍有作用的測試只放寬造成誤報的部分。

預計的檔案清單（依 `55cdb4b4b` 的現況推估）：

| 動作 | 檔案 | 用途 | 這次的內容 |
|---|---|---|---|
| 修改 | `tests/conftest.py`、`loom-code/tests/conftest.py`、`loom-workflow/tests/` 下的共用設定 | 測試共用設定 | 隔離執行者的環境 |
| 修改 | `loom-workflow/tests/test-memory-grep-verify*.sh`、`claude-only/file-preview/tests/diff.unit.ts`、`loom-code/tests/test_hooks_json.py` | 自行建立 repo 或啟動 zsh 的測試 | 隔離執行者的環境 |
| 修改 | `loom-workflow/tests/loom-interactive-diagram/` 的 2 個等待測試、`loom-code/tests/test_external_review.py`、`test_external_review_adversarial.py` | 有時間限制的測試 | 放寬或移除過短的時限 |
| 修改 | `tests/test_loom_skill_description_catalog.py`、`tests/test_agy_install_docs.py` | skill 說明與 PRINCIPLES.md 的檢查 | 移除個別字數、skill 清單與舊批准日期的比對，保留總字數上限和平台名稱 |
| 修改 | `loom-workflow/tests/` 的 3 個 shell 測試 | 檢查文件段落 | 改成讀完整個段落 |
| 修改 | `loom-code/tests/` 的 `test_adversary_routing.py`、`test_reviewer_mechanical_evidence.py`、`test_probes_language_policy.py`、`test_probes_charter_charter.py`、`test_write_plan_station_text.py` | 文字與數量檢查 | 移除會因正常更新而失敗的固定數量或歷史內容 |
| 修改 | `loom-design/tests/interface/test_knowledge_triage.py`，`loom-code/tests/` 的 `test_adversarial_version_metadata_sync.py`、`test_test_budget_text.py`、`test_loom_checker_intent.py`、`test_simplified_station_text.py`、`local/test-code-team-coexistence.sh` | 含有應移除測試的檔案 | 移除沒有保護作用的測試，或改掉 README 版號的誤判 |
| 修改 | 四個 plugin 的版號檔、更新紀錄、README、版號測試，以及根目錄 `README.md` | 版號 | 依 repo 規則升 patch 版 |
| 新增 | `docs/loom/` 下這次變更的紀錄 | 開發紀錄 | 由流程產生 |
| 刪除 | 無 | | 只刪除檔案內的個別測試 |

還無法判斷：是否需要新增一個共用設定檔，讓 `loom-workflow` 的所有測試使用同一份隔離設定。

## Acceptance
1. `GIT_DIR` 指向另一個 repo 時執行會建立暫存 repo 的測試，那個 repo 的 commit 和設定都不變。
2. 使用者啟用了無法使用的 commit 簽章，或設定了會拒絕 commit 的全域 git hook 時，測試結果和沒有這些設定時相同。
3. 環境中有 `LOOM_CODE_MODE=off` 或 `GIT_CONFIG_GLOBAL` 時，測試結果和沒有這些設定時相同。
4. 契約檔升版、在總字數上限內改寫一個 skill 的說明、更新紀錄提到審查參考檔的檔名，或在受檢查的文件段落加一行時，沒有測試因此失敗。三種刻意保留的檢查除外：決定 skill 何時啟動的關鍵詞、loom-memory「Record」段落的內容比對，以及文件的字數上限。
5. 測試不再要求固定的閘門標記總數、審查文件引用次數、範本份數、舊批准日期或 1.5.1 更新紀錄標題。
6. 等待測試在程式啟動較慢時仍通過，在程式真的停住不結束時仍失敗。
7. 每個移除或放寬的測試都有紀錄，說明原本防範的錯誤現在由哪個測試檢查，或為什麼不需要檢查。

## Constraints
- 發布程式遇到 `GIT_CONFIG_GLOBAL` 等變數時拒絕執行，這個行為不變。
- AGENTS.md 要求的版號比對保留。
- skill 說明的總字數上限保留。

## Out of scope
- 依測試準則第 3、4、5 節清查綁死實作或文字的測試。
- 尋找重複的測試。
- 檢查規則總數 31 和「state anchor」出現次數的測試。
- 跳過驗收的紀錄格式不對時的錯誤訊息。

## Open questions
- none
