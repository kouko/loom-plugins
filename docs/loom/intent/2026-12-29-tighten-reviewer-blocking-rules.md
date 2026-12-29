# 收斂 Reviewer 阻塞判定與提供鎖定測試環境前綴
originator: kouko
kind: engineering
needs-design: no — clarifies internal reviewer scoring rules, malformed-output handling, focused test-command dispatch, and structural verdict validation; no user-facing command, screen, or file format changes
status: confirmed 2026-12-29
intent_confirmed_sha: 8fd9e87438c37751f803c77fa1b5f32ac50f8efe
publication: automatic — authorized 2026-12-29 by kouko

## Problem
在 Claude Code 與 Codex 上執行 `closing-review` 時，幾處既有規則的矛盾與過度寬鬆容易觸發不必要的 `NEEDS_REVISION` 退回重做與環境假失敗：

1. `loom-code/skills/closing-review/references/lenses.md` 第 32–34 行把缺 anchor 或 fix 的模糊 finding 直接翻成 `NEEDS_REVISION`（與 `reviewers.py:127-137` 已判 `malformed` 的機械檢查矛盾），把 reviewer 自身的格式錯誤懲罰在實作身上、多耗一整輪 Build 與測試。
2. `lenses.md` 第 75 行寫架構違規「`at least important, so the round sends it back`」，與第 29 行「單一 `important` 為 `PASS_WITH_NOTES`」自相矛盾；且 `fatal` 與 `important` 對「錯誤指令」的定義重疊、未區分初次 diff 審查的新舊缺陷阻塞範圍、未明訂同根因合併規則。
3. `loom-code/agents/reviewer.md` 與 `loom-code/scripts/loom_checker/reviewers.py` 允許維度分數或總結論在沒有任何非 `nit` finding 的情況下升格為 `NEEDS_REVISION`。
4. `loom-code/skills/closing-review/references/reviewer-dispatch.md` 未在派發 packet 提供專案鎖定依賴的測試執行前綴，導致 reviewer 自行跑改動測試檔時容易因環境缺套件出現假失敗。

目前遇到這些情況只能人工辨識、重跑整輪審查與完整測試套件，顯著拖慢 Claude Code／Codex 的交付時間。

## Proposed outcome
以最小終態修正上述 4 處規則與 4 行結構驗證，**不放寬** `>= 1 fatal` / `>= 2 important` 門檻、**不改變**既有 `reviewer-count` 政策、**不新增**新流程或例外白名單：

1. **移除 2 處散文矛盾**：將 `lenses.md:32-34` 改為對齊既有 `malformed-response` 單次同 reviewer 重試（含 `convergence.md:38-47` 既有重試上限與外部 reviewer 例外）；刪除 `lenses.md:75` 矛盾的 `", so the round sends it back"`，保留 `"at least \`important\`"`。
2. **原地收斂 3 條審查判定**：按後果切分 `fatal` vs `important`（`fatal`＝支援路徑上造成錯誤結果、資安漏洞、資料遺失或跳過／遺失保證；`important`＝未觸發 `fatal` 後果且可復原或會被後續檢查攔下的錯誤動作，保留 checker/CI 依賴事實條款）；同一個修法能關閉的同根因合併為 1 條 finding（各 reviewer 內合併並保留最高嚴重度）；保留讀全檔，但初次 diff 型審查只阻塞本次改動引入、惡化、暴露或依賴（或 Acceptance 涵蓋）的缺陷（呼叫 `reviewed_sha` 查證，保留 `plan` 與 fix round 原範圍規則）。
3. **補齊 checker 結構擋板**：`reviewers.py` 與 `reviewer.md` 規定 `NEEDS_REVISION` 維度分數在該維度必須至少有 1 條非 `nit`（`important` 或 `fatal`）finding，且總結論為 `NEEDS_REVISION` 時 `findings` 必須至少有 1 條非 `nit` finding（`PASS_WITH_NOTES` 仍可無 finding 用於未獨立驗證的項目）。
4. **packet 補 1 句鎖定測試前綴**：`reviewer-dispatch.md` 規定當專案宣告鎖定環境測試前綴時，將該前綴附於 packet 專供執行改動測試檔（不傳完整套件指令）；唯讀／受限環境無法執行時依既有規則記 `PASS_WITH_NOTES`（不降級已獨立確立的阻塞問題）。

| 規則 / 環節 | 條件 | 結果 |
| --- | --- | --- |
| 缺 anchor 或 fix 的模糊 finding | reviewer 輸出格式不完整 | 視為 `malformed-response`，依既有 `convergence.md` 政策原地退回同一位 reviewer 重試一次（不耗輪次、不進 Build） |
| 架構違規（`architecture-conformance`） | 單一違反 ratified 規則 | 維持至少 `important`（單一 `important` 為 `PASS_WITH_NOTES`，依既有門檻判定是否退回） |
| `fatal` vs `important` 判定 | 錯誤結果／資安／資料遺失／跳過或遺失保證（支援路徑） | 判 `fatal`；未觸發上述後果且可復原／後續檢查可攔下者判 `important` |
| 同根因多處出現 | 單一修法可關閉所有位置 | 於同一位 reviewer 內合併為 1 條 finding，保留最高嚴重度 |
| 初次 diff 型審查中的舊缺陷 | 經 `reviewed_sha` 查證非本次引入、惡化、暴露、依賴或 Acceptance 涵蓋 | 不阻塞（`plan` 與 fix round 維持原範圍規則） |
| `NEEDS_REVISION` 結構檢查 | 維度分數或總結論為 `NEEDS_REVISION` 但沒有任何非 `nit` finding | `reviewers.py` 拒絕（`PASS_WITH_NOTES` 仍可無 finding） |
| 鎖定測試前綴 | repo 宣告鎖定依賴前綴；reviewer 為唯讀受限環境 | packet 附前綴供跑改動測試檔（不含完整套件）；無法執行時記 `PASS_WITH_NOTES` 且不降級既有阻塞問題 |

預計的檔案清單（依 `37cbc7c` 的現況推估）：

| 動作 | 檔案 | 用途 | 這次的內容 |
| --- | --- | --- | --- |
| 新增 | `docs/loom/intent/2026-12-29-tighten-reviewer-blocking-rules.md` 與 `docs/loom/2026-12-29-tighten-reviewer-blocking-rules/` | 變更紀錄 | intent、plan、reviews、attestation 等流程產物 |
| 修改 | `loom-code/skills/closing-review/references/lenses.md`、`loom-code/agents/reviewer.md`、`loom-code/skills/closing-review/references/reviewer-dispatch.md`、`loom-code/scripts/loom_checker/reviewers.py` | 審查規則與結構驗證 | 移除 2 處矛盾、原地收斂 3 條規則、補 4 行非-nit finding 擋板、packet 補鎖定測試前綴 |
| 修改 | `loom-code/tests/test_verdict_content.py`、`loom-code/tests/test_reviewer_mechanical_evidence.py` | 審查驗證測試 | 補上無非-nit finding 的 `NEEDS_REVISION` 測試，更新散文模式 |
| 修改 | `loom-code` 的 `.claude-plugin/plugin.json`、衍生 manifest、`CHANGELOG.md`、各語言 `README*.md`、根目錄 `README.md` 與 `loom-code/tests/test_write_plan_station_text.py` | 版號 | 依 `AGENTS.md` 同步升 minor 版 `3.135.0` → `3.136.0` |
| 刪除 | 無 | — | 不刪除檔案 |

還無法判斷：`loom-code/skills/closing-review/references/convergence.md` 或其他契約測試是否需要同步微調措辭，將於規劃／實作時確認。

## Acceptance
1. `loom-code/skills/closing-review/references/lenses.md` 不再將缺 anchor 或 fix 的模糊 finding 翻成 `NEEDS_REVISION` 退回 Build，而是明訂走既有的 `malformed-response` 同 reviewer 重試政策；且第 75 行附近保留 `"at least \`important\`"` 並移除矛盾的 `"so the round sends it back"`。
2. `lenses.md` 明確依後果區分 `fatal` 與 `important`、規定同根因（單一修法可關閉者）於單一 reviewer 內合併並保留最高嚴重度，且明訂初次 diff 型審查只阻塞本次改動引入、惡化、暴露或依賴（或 Acceptance 涵蓋）的缺陷（保留 `plan` 與 fix round 原規則）。
3. `loom-code/scripts/loom_checker/reviewers.py` 與 `loom-code/agents/reviewer.md` 拒絕「維度分數為 `NEEDS_REVISION` 但該維度沒有任何非 `nit` finding」以及「總結論為 `NEEDS_REVISION` 但 `findings` 沒有任何非 `nit` finding」的審查結果，同時維持 `PASS_WITH_NOTES` 可無 finding 的既有行為。
4. `loom-code/skills/closing-review/references/reviewer-dispatch.md` 指示於派發 packet 附上專案鎖定環境測試前綴以執行改動測試檔（不含完整套件），並說明無法執行測試的唯讀環境記 `PASS_WITH_NOTES` 且不降級已確立的阻塞缺陷，同時保留 `controlled_role_dogfood.py` 抽取所需的既定標題與短語。

## Constraints
- 維持既有 `>= 1 fatal` 或 `>= 2 important` = `NEEDS_REVISION` 門檻與既有 `reviewer-count` 政策（預設 2 位含既有例外）。
- 保留 `test_architecture_doc_consumers.py` 與 `controlled_role_dogfood.py` 所依賴的契約短語。
- `loom-code` 的版號、CHANGELOG、衍生 manifest 與 README 須依 `AGENTS.md` 同步更新。

## Out of scope
- 修正 `loom-code/scripts/dispatch_profile.py` 的 `complex` / `mechanical` 分類優先序與三份 `dispatch-profile.md`（另開獨立變更處理）。
- 新增 `notes` 到 `Ship Follow-ups` 的跨站舊缺陷搬運流程，或在 `reviewers.py` 建立強制阻塞規則白名單。
- 優化慢測試或修改 `scripts/run_package_tests.py`。

## Open questions
- none
