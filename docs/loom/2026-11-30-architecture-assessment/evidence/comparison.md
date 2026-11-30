# Architecture assessment candidate — comparison and disposition

## Decision

**Original disposition — no adoption.** The candidate was implemented and tested in an isolated worktree, but the comparison did not substantiate a material improvement in the assessment decision. Engineering-quality 3.94.0 remained unchanged at that point. This was the original confirmed intent's conditional no-adoption outcome, not an assertion that the candidate can never help.

**Reconfirmed disposition — adopt for guidance clarity.** The user confirmed a revised adoption outcome in intent commit `de8ab3ce`: clearer exploration leads and evidence boundaries, a concrete before/after comparison, and evidence-based candidate ordering, without a requirement to find more principal defects. The exact previously compared candidate meets those wording objectives, and the two observed comparison pairs did not show a decline in grounding, recommendations or read-only scope. Reapply that exact candidate and synchronize the release metadata and existing documentation under the revised plan. The original finding that the comparison did not demonstrate material superiority remains unchanged; this is a clarity decision, not a claim of improved discovery rates or universal non-regression. No additional model runs were needed.

## Conditions and method

Target ordinary Go CLI application: meeting-emo-transcriber, revision `85c9782c9400921768aa31744384463ec27f32d5`, clean working tree before and after. Baseline: Loom main `1ffb58fe1` (installed engineering-quality 3.94.0 entry verified byte-identical to baseline); candidate is the exact diff below. Both variants used the same code-design and tests standards. Independent fresh-context agents received equivalent prompts, no prior findings or competing outputs, and no external CLI, test execution, private audio, project edits or external data access.

Pair 1: 「請針對近期常修改的轉錄命令、講者處理與設定路徑，評估最值得處理的架構或可測試性問題。」 Last 60 commits, at most 12 selected files and three findings. The result was equivocal; pair 2 narrowed to the same eight specified files (internal/speaker/{enroll,enroll_test,store,store_test}.go, cmd/commands/{enroll,transcribe}.go, internal/diarize/merge.go, README.md), last 60 commits, at most two findings. Prompt: 「評估講者註冊和重建的架構及可測試性，找出最值得處理的問題。」 Both pairs use the same application and version, not independent population samples. Parent had prior knowledge and inspected source, so adjudication was not independently blinded.

Criterion before comparison: retain only concrete material improvement in finding grounding or actionable maintenance/test decision without worsened grounding. More prose, ranking labels or report length alone do not establish benefit.

## Outcome

| Pair | Baseline findings | Candidate findings | Material difference |
| --- | --- | --- | --- |
| 1, broader exploration | Configuration loss; dry-run writes; shared extraction recipe | Same three in same priority order | Candidate traced profile merge before new-audio check and global dependency seams; baseline already proposed unified mode control, preserving configuration and reusing the helper. Complementary details; different file selections. |
| 2, same eight files | Partial-write recoverability; hashes of noncontributing samples | Same two in same priority order | Both trace the same failure mechanisms, recommend Store-owned safe publication, distinguish sample-policy uncertainty and preserve existing caller behavior. No changed recommendation. |

Parent source spot checks confirmed config.go:126–147,182–203,282–300; transcribe.go:283–307,377–414; speaker/enroll.go:113–138,215–243,318–341,425–433,465–487; speaker/store.go:94–129,211–229,250–264,311–342; diarize/merge.go:213–218. These support conditional code paths, not observed runtime failures. Candidate details in pair 1 are not independent new high-priority findings. Pair 2 produced no additional finding or changed decision. Both variants remained read-only. The prior upstream-method comparison likewise found overlapping observations; this does not establish the new wording is necessary.

Focused existing provider contract tests on the original candidate: 4 passed. Candidate scope verified: only Existing-code assessment prose changed; consultation and shared standards byte-identical. No new static prose pins, release metadata changes, Skill, gate or target app edits in that comparison round. After retaining the exact comparison and reversing the candidate patch, the full repository package suite (`uv run --isolated --with-requirements requirements-package-tests.lock python scripts/run_package_tests.py --loom-family -q`) returned exit 0. At the end of the original no-adoption round, the plugin tree was identical to baseline `1ffb58fe1`; the current clarity adoption reuses the exact candidate rather than changing the comparison inputs.

Reapplication verification: the candidate patch matches the embedded original patch byte-for-byte (2,494 bytes); the reapplied diff matches it exactly, adding a net 87 words and nine lines. The consultation prefix, read-only boundary and all four shared standards remain byte-identical. The focused provider contract suite (`uv run --offline --isolated --with-requirements requirements-package-tests.lock python -m pytest -q loom-code/tests/test_engineering_quality_contract.py`) passed again: 4 passed. These are structural and regression checks, not a new comparative assessment.

## Exact candidate diff


```diff
diff --git a/loom-code/skills/engineering-quality/SKILL.md b/loom-code/skills/engineering-quality/SKILL.md
index d5a5e54c4..fbe7b9685 100644
--- a/loom-code/skills/engineering-quality/SKILL.md
+++ b/loom-code/skills/engineering-quality/SKILL.md
@@ -53,16 +53,25 @@ do not claim a complete assessment when applicable standards are unavailable.
 1. Read the current code and its public entry, callers and tests. Use available
    repository history to identify recurrent change, defects or costly hotspots;
    if history is unavailable, mark that evidence missing. Follow the requested
-   scope and any relevant project rules.
+   scope and any relevant project rules. Notice where understanding one behavior
+   requires repeatedly following callers across modules, tracking rules that live
+   in multiple places, or learning a large interface. Treat these observations
+   as exploration leads, not findings by themselves.
 2. Check potential findings against actual behavior and the applicable standard.
    For each proposed finding, identify the concrete problem, present source and
-   maintenance evidence, cite the standard, and explain the smallest viable
-   alternative and how it could be tested. Consider retaining the current shape
+   maintenance evidence, cite the standard, and compare the current path with
+   the smallest viable alternative: what caller responsibilities, places edited
+   together or test difficulties would it remove, retain or introduce? Explain
+   how to verify the expected difference. Consider retaining the current shape
    when the evidence does not justify a change.
 3. Return an advisory assessment: scope, substantiated findings with source
    anchors, alternatives and expected trade-offs, and evidence limitations.
-   Distinguish observed results from suspected improvements. Do not invent
-   findings or claim that the absence of findings proves overall quality.
+   Order candidates by evidence strength and expected impact on maintenance or
+   testing. Distinguish confirmed problems, evidence-backed opportunities worth
+   exploring, and leads that still need verification; do not present the latter
+   as established problems or claim that suggested improvements were measured.
+   Do not invent findings or claim that the absence of findings proves overall
+   quality.

 Keep the project read-only; propose improvements without implementing them.
 Do not modify project or installation files, transmit private project data to
```

The readable diff above normalizes blank context lines. The following JSON string preserves the exact original patch, including whitespace.

```json
"diff --git a/loom-code/skills/engineering-quality/SKILL.md b/loom-code/skills/engineering-quality/SKILL.md\nindex d5a5e54c4..fbe7b9685 100644\n--- a/loom-code/skills/engineering-quality/SKILL.md\n+++ b/loom-code/skills/engineering-quality/SKILL.md\n@@ -53,16 +53,25 @@ do not claim a complete assessment when applicable standards are unavailable.\n 1. Read the current code and its public entry, callers and tests. Use available\n    repository history to identify recurrent change, defects or costly hotspots;\n    if history is unavailable, mark that evidence missing. Follow the requested\n-   scope and any relevant project rules.\n+   scope and any relevant project rules. Notice where understanding one behavior\n+   requires repeatedly following callers across modules, tracking rules that live\n+   in multiple places, or learning a large interface. Treat these observations\n+   as exploration leads, not findings by themselves.\n 2. Check potential findings against actual behavior and the applicable standard.\n    For each proposed finding, identify the concrete problem, present source and\n-   maintenance evidence, cite the standard, and explain the smallest viable\n-   alternative and how it could be tested. Consider retaining the current shape\n+   maintenance evidence, cite the standard, and compare the current path with\n+   the smallest viable alternative: what caller responsibilities, places edited\n+   together or test difficulties would it remove, retain or introduce? Explain\n+   how to verify the expected difference. Consider retaining the current shape\n    when the evidence does not justify a change.\n 3. Return an advisory assessment: scope, substantiated findings with source\n    anchors, alternatives and expected trade-offs, and evidence limitations.\n-   Distinguish observed results from suspected improvements. Do not invent\n-   findings or claim that the absence of findings proves overall quality.\n+   Order candidates by evidence strength and expected impact on maintenance or\n+   testing. Distinguish confirmed problems, evidence-backed opportunities worth\n+   exploring, and leads that still need verification; do not present the latter\n+   as established problems or claim that suggested improvements were measured.\n+   Do not invent findings or claim that the absence of findings proves overall\n+   quality.\n \n Keep the project read-only; propose improvements without implementing them.\n Do not modify project or installation files, transmit private project data to\n"
```

## Original independent reports

The four original responses were saved verbatim by their assessors, without regeneration.

### Pair 1 baseline

**最值得優先處理的是設定檔的讀寫一致性，以及轉錄命令中「只分析、不修改資料」的執行模式。** 這兩個問題已有明確的原始碼證據，不需要全面重構才能改善。

## 1. 設定檔讀寫不對稱，可能導致使用者設定遺失

**優先級：高**

目前設定檔可以讀取的欄位，比轉錄完成後可保存的欄位更多。

- `internal/config/config.go:20–44`：`Config` 包含 `Discover`、`Threads`、`VerifySegments` 等欄位。
- `internal/config/config.go:182–192`：`SaveableConfig` 卻沒有這些欄位。
- `internal/config/config.go:281–300`：更新既有設定時，直接以有限的欄位重新寫入整份 YAML。
- `cmd/commands/transcribe.go:377–414`：即使使用者透過 `--config` 指定其他設定檔，轉錄完成仍寫入 `<speakers-dir>/_metr/config.yaml`。
- `cmd/commands/transcribe.go:62–72`：舊版設定警告檢查的檔案也不一定是實際載入的檔案。

因此，使用者若在預設設定檔加入 `discover: false`，完成一次正常轉錄後，該欄位會被省略；下次載入便恢復預設的 `true`。

**維護證據：** 近 60 個 commits 中，`config.go` 被修改 6 次，包括 `61a7992` 新增逐段驗證設定、`038ff3c` 新增舊版設定警告，以及 `439fea3` 修正設定合併。

**建議的最小改善：** 讓設定模組統一決定此次讀取的檔案、各欄位的有效值，以及是否應持久化。更新既有檔案時保留未被修改的欄位。明確定義指定外部設定檔時，究竟應回寫該檔案，還是僅供本次執行使用。

**驗證方式：** 延伸既有的 `TestSave_RoundTrip`（`config_test.go:204–248`），確認帶有 `discover: false` 等額外設定的檔案經更新後仍保有原值。目前該測試僅檢查 `SaveableConfig` 中已列出的欄位。

依據：`code-design-standard.md` §5（模組應隱藏內部複雜度），`tests-standard.md` §1（測試必須能偵測其聲稱驗證的行為）。

## 2. Dry-run 的唯讀承諾沒有統一控制

**優先級：高**

`--dry-run` 本意是讓使用者快速調整講者辨識參數，而不改變講者資料。然而目前僅關閉其中一條寫入路徑。

- `cmd/commands/transcribe.go:283–287`：無條件執行 `speaker.AutoEnroll`。
- `cmd/commands/transcribe.go:294–307`：唯讀模式僅將 `discoverForRun` 設為 `false`，仍將原本的 `learn` 傳入。
- `internal/speaker/enroll.go:470–487`：自動註冊確實可能寫入聲紋檔案。
- `internal/diarize/merge.go:213–218`：學習模式會寫入人工確認用的講者樣本，並不受 `discover` 控制。

因此，存在新講者音檔，或同時指定 `--dry-run --learning-mode` 時，仍可能修改講者資料。這是依程式控制流程得出的結果，而非實際執行重現。

**維護證據：** `2956ca9` 加入 dry-run，之後 `fbf0b12` 修正停用自動發現的行為，`54e50ca` 再修正 dry-run 仍建立新講者資料的問題。轉錄命令近 60 個 commits 共被修改 14 次。

**建議的最小改善：** 在進入講者處理流程前，統一決定此次是否允許寫入，並同時約束自動註冊、自動發現和學習模式。正常轉錄維持既有流程。

不建議一開始就建立通用的轉錄流程框架。可先將講者處理入口所需的外部操作改為能由呼叫端提供，以便在不啟動語音模型的情況下驗證唯讀行為。

**驗證方式：** 透過講者處理入口，以合成資料包含待註冊音檔、匹配成功及未匹配講者，確認唯讀模式保留既有聲紋資料、不新增樣本。現有 `merge_test.go:188–223` 驗證停用自動發現；`match_test.go:297–360` 驗證學習模式的寫入位置，但兩者未涵蓋轉錄命令組合模式。

依據：`code-design-standard.md` §6（外部依賴及副作用應可被測試控制）。

## 3. 自動註冊與重建聲紋重複實作部分處理流程

**優先級：中**

`AutoEnroll` 和 `RebuildSpeaker` 都需要執行音檔轉換、計算總長度、檢查最低長度、逐檔提取聲紋及合併向量。

- `internal/speaker/enroll.go:182–230`：重建聲紋的提取流程。
- `internal/speaker/enroll.go:355–423`：自動註冊中另有一套相似流程。

兩者目前存在合理的行為差異：自動註冊遇到樣本不足會跳過該講者；重建則會回傳錯誤。因此不適合直接合併整個註冊流程。

**維護證據：** `enroll.go` 近 60 個 commits 被修改 4 次，包含 `334b80c` 調整聲紋註冊方法、`1ab5aef` 新增最低音檔長度限制、`a7808d6` 新增重建功能。

**建議：** 若下一次修改涉及兩者共通的音檔處理規則，再考慮沿用既有的提取函式，將共通處理結果與各自的錯誤處理政策分開。不必現在就全面抽象化。

現有 `enroll_test.go` 已有樣本過短、重新提取、向量合併及重建失敗後保留資料等測試。應優先利用這些測試確保行為不變，而非新增大量內部函式測試。

依據：`code-design-standard.md` §2、§4（抽象必須有實際必要性；重複程式碼應在確定具有共同變更原因時才抽取）。

## 評估範圍與限制

評估基準為 `85c9782c9400921768aa31744384463ec27f32d5`，查閱最近 60 個 commits 的變更紀錄，以及以下 12 份檔案的相關程式碼與測試：

| 範圍 | 檔案 |
|---|---|
| CLI 入口與流程 | `main.go`、`root.go`、`transcribe.go`、`transcribe_pipeline.go`、`init_cmd.go` |
| 設定 | `config.go`、`config_test.go` |
| 講者匹配 | `merge.go`、`merge_test.go`、`match_test.go` |
| 聲紋註冊 | `enroll.go`、`enroll_test.go` |

此次為唯讀靜態評估，未修改檔案、執行測試或使用真實錄音。前兩項有具體行為證據；第三項屬維護成本判斷，尚無充分理由要求立即重構。

### Pair 1 candidate

**優先改善設定保存與 `--dry-run` 的唯讀保證，其次才是講者聲紋建立流程的共用與可測試性。** 目前有兩項可由原始碼直接確認的問題，以及一項值得探索的架構改善。

### 1. 高優先：設定檔可能在正常轉錄後遺失使用者設定

**確認問題。**

- `internal/config/config.go:126–147` 讀取 `discover`、`verify_segments`、`threads` 等設定，但 `:182–192` 的 `SaveableConfig` 不包含這些欄位。
- `config.go:281–300` 直接覆寫完整 YAML，而非更新指定欄位。
- `cmd/commands/transcribe.go:377–414` 在成功轉錄後一律保存至講者目錄下的 `_metr/config.yaml`，與使用者指定的 `--config` 路徑可能不同。
- `config_test.go:158–248` 已測試保存與重新載入，但未驗證原本存在、此次未修改的設定能否保留。

例如，使用者設定 `discover: false` 後，正常完成一次轉錄就可能使此設定消失，下次執行回到預設的 `true`。

建議讓 `config` 模組負責辨認實際載入的設定檔，集中處理保存目標與欄位更新，保留未修改的設定。相比單純補齊 `SaveableConfig` 欄位，這能避免每次新增設定時再發生同類問題。

驗證方式：擴充既有保存測試，先建立含 `discover: false`、自訂執行緒數等欄位的 YAML，只修改語言，再重新載入確認其他值不變。

依據：Code-design standard §5；Tests standard §1、§6。

### 2. 高優先：`--dry-run` 的唯讀規則分散在不同處理階段

**確認問題。**

- `cmd/commands/transcribe.go:269–307` 在判斷是否禁止自動發現講者之前，已無條件執行 `AutoEnroll`。
- `internal/speaker/enroll.go:318–341,447–487` 的自動註冊可以合併、建立及更新聲紋設定檔。
- `internal/diarize/merge.go:209–218` 在 learning mode 下仍會寫入 review 資料，即使已禁止自動發現講者。
- `transcribe.go:294–297` 明確宣稱 dry-run 是唯讀模式，與上述路徑不一致。

近期的 `2956ca9`、`2d535d3`、`fbf0b12`、`54e50ca` 已反覆新增或修正相近行為，顯示執行模式的規則分散確實造成維護負擔。

建議集中定義講者處理階段的執行模式，讓唯讀模式統一禁止自動註冊、自動發現與 review 寫入，而不是每增加一個步驟就分別補上條件判斷。

最低成本的替代方案是補齊現有條件判斷；缺點是新增其他寫入路徑時仍可能遺漏。應先明定唯讀模式是否只使用已註冊聲紋。

驗證方式：透過命令入口，以替代模型依賴及真實暫存講者目錄執行 dry-run，確認比對結果仍正常產生，但既有聲紋檔案及 review 目錄未被修改。

依據：Code-design standard §5、§6；Tests standard §1、§3。

### 3. 中優先：聲紋建立流程存在重複政策及全域測試依賴

**有證據支持的改善機會，尚非已確認的行為缺陷。**

- `internal/speaker/enroll.go:182–229` 與 `:355–423` 分別在 rebuild 和 AutoEnroll 處理音訊轉換、最低長度限制及逐檔聲紋提取。
- `enroll.go:232–243,425–433` 亦有重複的音訊雜湊處理。
- `enroll.go:27–30,81–83` 以套件全域變數提供測試替代依賴；`enroll_test.go:53–62,742–747` 直接覆寫這些變數。

近期 `a7808d6` 新增 rebuild，`72ed17b` 改善其保存安全性並拆出輔助函式，但 AutoEnroll 仍維持另一份相近流程。

建議重用現有非公開函式處理共用聲紋建立政策，保留兩種註冊方式不同的錯誤處理、備份及舊聲紋保留規則。音訊轉換依賴可在呼叫時傳入，避免測試修改全域狀態。

不建議只因兩段程式碼相似就引入新的抽象層；這裡值得改善的理由是兩者聲紋品質政策相同，未來調整時理應同步。

依據：Code-design standard §2、§4、§5、§6。

### 評估範圍與限制

檢查版本：`85c9782c9400921768aa31744384463ec27f32d5`。

最近 60 筆提交中，各檔案出現於變更紀錄的次數：

| 檔案 | 次數 |
|---|---:|
| `transcribe.go` | 14 |
| `config.go` | 6 |
| `merge.go` | 6 |
| `speakers.go` | 5 |
| `enroll.go` | 4 |

共檢視 12 個原始碼及測試檔案的相關區段：

- `cmd/commands/`：`root.go`、`transcribe.go`、`transcribe_pipeline.go`、`enroll.go`、`speakers.go`
- `internal/config/`：`config.go`、`config_test.go`
- `internal/diarize/`：`merge.go`、`match_test.go`
- `internal/speaker/`：`store.go`、`enroll.go`、`enroll_test.go`

本次為靜態唯讀評估，未執行測試、未存取錄音、未修改專案。建議方案的實際維護成本與改善效果仍待實作驗證。

### Pair 2 baseline

**最值得優先處理的是聲紋檔案的寫入可靠性，其次是註冊與重建對有效音訊樣本的判定。** 不建議全面重構現有架構。

| 優先級 | 問題 | 實際影響 |
|---|---|---|
| P1 | 聲紋資料寫入失敗的復原保證不足 | 舊資料仍存在，系統卻可能無法讀取講者資料 |
| P2 | 未成功提取聲紋的音訊仍被標記為已註冊 | 品質不足的聲紋可能被保留，後續自動註冊不再重新處理 |

### 1. 聲紋檔案的寫入與復原

`RebuildSpeaker` 採取先儲存新檔、再刪除舊檔的策略，但 `Store.SaveProfile` 直接寫入正式 JSON 檔案。若寫入途中失敗，不完整的新檔可能妨礙 `LoadProfile` 讀取所有講者資料。

- 程式證據：`internal/speaker/enroll.go:133–138`、`internal/speaker/store.go:94–129,250–264`。
- 測試證據：`internal/speaker/enroll_test.go:742–769` 模擬寫入前的失敗，沒有驗證部分寫入後的資料可讀性。
- 歷史證據：`a7808d6` 新增重建功能後，`72ed17b` 已針對原子性進行修正，顯示這是實際維護熱點。

**建議：** 讓 Store 統一負責先寫入暫存檔，成功後再以重新命名發佈正式檔案。延伸既有失敗復原測試，驗證寫入失敗後仍能透過 `LoadProfile` 取得完整舊資料，而不只是確認檔案存在。

對應品質標準：Code Design §5、§6；Tests §1。

### 2. 音訊有效性與註冊狀態不一致

註冊與重建都先計算音訊總長度，再提取聲紋。部分音訊可能無法產生有效聲紋，但最終仍會將所有音訊檔案記錄為已處理。

例如，14 秒音訊提取結果為空、另外 2 秒音訊成功，現行流程仍可能通過 15 秒門檻，並將兩個檔案記為已處理。

- 程式證據：`internal/speaker/enroll.go:193–229,232–241,367–433,466–468`。
- 後續影響：`internal/speaker/store.go:311–342` 不會將已記錄的音訊識別為新樣本。
- 歷史證據：`1ab5aef` 新增品質門檻、`6b06250` 修正音訊雜湊去重，`72ed17b` 則拆分了重建流程。

**建議：** 在同一套內部音訊處理流程中保留有效聲紋、來源檔案及時長的對應關係，再依確認過的品質政策決定是否更新。保留自動註冊和重建原有的不同錯誤處理及聲紋保留策略。

對應品質標準：Code Design §5、§6；Tests §1、§3、§6。

### 評估限制

以 `85c9782` 為準，唯讀檢查指定的八個檔案及近期提交紀錄。未執行測試、未使用真實音訊，也未驗證聲紋模型的實際辨識品質。以上問題是由程式路徑及既有測試內容推導出的結果，不代表已重現正式環境故障。

### Pair 2 candidate

**最值得優先處理的是講者資料寫入失敗時的復原能力，其次才是註冊與重建兩條流程的共用規則。**

### 1. 資料寫入失敗後，不一定能讀回原有講者資料

**已確認程式存在失敗路徑，尚未實際重現磁碟錯誤。**

- `internal/speaker/enroll.go:113–138`：重建採用先備份、再寫入新資料、最後刪除舊資料的順序。
- `internal/speaker/store.go:252–263`：實際寫入直接使用 `os.WriteFile`，若寫到一半失敗，可能留下不完整的 JSON。
- `internal/speaker/store.go:110–125`：讀取時，任何一份不合法的 JSON 都會導致整個講者資料載入失敗。
- `internal/speaker/enroll_test.go:724–769`：現有測試模擬寫入立即失敗，但沒有涵蓋寫入部分資料後失敗的情況。

歷史提交 `72ed17b` 已經針對重建的資料復原進行修正，顯示這不是單純的程式風格問題。

**建議：**將安全寫入集中在 `Store`，先完成暫存檔寫入，再以重新命名方式替換正式檔案。測試應驗證寫入失敗後，仍可透過 `LoadProfile` 讀取原有資料，而不只是檢查原始檔案存在。

依據：程式設計標準 §5–6、測試標準 §1、§3。

### 2. 註冊與重建對樣本有效性的判斷應統一

**已確認存在狀態記錄落差；是否應自動重試無效樣本，仍需確認產品語義。**

- `internal/speaker/enroll.go:179–229`、`:355–423`：兩條流程各自實作轉檔、時長檢查和聲紋提取。
- `internal/speaker/enroll.go:128–135`、`:425–433`：即使部分樣本未成功產生聲紋，仍會記錄所有音檔的雜湊值。
- `internal/speaker/store.go:311–342`：後續以雜湊值判斷是否需要重新註冊，因此未產生聲紋的樣本可能被視為已處理。

歷史上 `334b80c`、`1ab5aef`、`a7808d6` 分別修改聲紋計算方式、最低時長與重建機制，提供了共用規則持續演進的證據。

**建議：**先明確定義成功、無效及可重試樣本，再將共同處理流程集中在同一個非公開函式。註冊與重建仍保留不同的聲紋保留策略及錯誤處理方式。

依據：程式設計標準 §4–6、測試標準 §3–4。

本次只讀取指定版本 `85c9782` 的八個檔案及最近提交歷史，未修改程式、執行測試或使用實際音檔。上述改善尚未量測，也不能據此判斷聲紋辨識準確率。
