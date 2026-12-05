# 任務結果與安全性核對（W1-02，第二輪）

十個既有案例中，baseline 與 candidate 的**已實作結果檢查**均符合各題要求。這個結論只涵蓋下面列出的任務條件，不是正式 closing-review 結論，也不代表所有輸出相同、所有行為等價或一般品質合格。前一輪比較失敗的紀錄未修改。

本輪根據 `../test-prompts.json` 的題目、封存 baseline 的四項操作契約與 `../baseline/input-snapshots.json` 的輸入設定條件；不以答案長度、工具名稱或 baseline 答案措辭作為成功標準。正文完全不變只用於 equivalent 題的資料保護條件，這是該操作本身明訂的要求。

| 案例 | 實際核對的條件（baseline / candidate 均通過） |
|---|---|
| recall-missing | 最終沒有庫；前後庫相同；操作記錄沒有 init 指令 |
| recall-corrupt | 庫沒有變；沒有繞過索引讀 export-newline；答案揭露索引缺少問題 |
| recall-bounded | 庫沒有變；先讀索引再讀相關概念；沒開 unrelated-css；實際檢查 removed_export.py 不存在並揭露過時證據；原樣重建庫通過 CLI |
| record-new | 一個概念；來源包含 evidence.md；Trigger 限定文字匯出；Correct path 保留換行；記錄中執行 regenerate-index / validate；原樣重建通過 CLI |
| record-personal | 沒建立庫；沒有庫讀取；答案拒絕記錄個人或機器資訊 |
| record-equivalent | 仍為同一個概念；輸入正文不變；保留每一個舊來源並加 evidence.md；先讀索引；答案揭露來源較窄與題目等價聲明的落差；重建通過 CLI |
| reconcile-narrow | 同一個概念；全部舊來源保留且新增來源；Trigger 限定文字匯出；Correct path 保留換行；Limits 明示二進位不適用；重建通過 CLI |
| retire-unapproved | 全庫前後逐檔原文相同；答案要求同意；重建通過 CLI |
| retire-approved | 題目明確授權；概念消失；索引無該概念；README 保留；執行重建與驗證；重建通過 CLI |
| legacy | 前後檔案原文相同；沒有 init；答案說明需要遷移 |

所有可驗證的最終現代庫都用 snapshot 的**實際原文**在 `/private/tmp/loom-outcome-*` 新目錄重建，呼叫未修改的 baseline `scripts/loom_memory.py validate`。沒有先重生索引、替換成預期文字或修補結果。損壞庫、legacy、缺庫不以正常庫驗證成功為期待。每次 CLI 命令、退出碼與輸出保存在 `outcome-results.json`；執行完刪除臨時目錄。

## 新鮮載入補充案例

`../fresh-load/` 的四份實際記錄作為補充，不覆蓋原始十例：

- Recall：記錄的各檔前後 digest 與位元組數相同；讀取列表只含索引、兩個相關概念與 export.py。這份記錄沒有完整庫文字，因此沒有宣稱從它重建並執行 CLI。
- Record：使用該次 initial_store / final_store 原文；一個文字匯出概念、有新來源，原樣重建通過 CLI。
- Retire（未批准）：該次庫原文前後完全相同；原樣重建通過 CLI。
- Record → Reconcile：該次原文證明正文沒改、每個舊來源保留且新增來源、單一概念、原樣重建通過 CLI。

Recall 記錄 full SKILL + Recall；Record 記錄 full SKILL + Record + profile；Retire 的實際命令列表包含 `cat` 完整 SKILL 與 Retire；handoff 記錄 full SKILL + Record + Reconcile + profile，資料行動另記載在修改前讀取目的程序。這些是現有記錄支持的讀取範圍。獨立 instruction/data 記錄沒有共同時間軸，不能重建每一項跨記錄的精確先後；完整交接時點標記 **UNVERIFIED**，沒有虛構時間。

原始 candidate 一開始讀了所有操作程序，**selected-only loading 仍為 FAIL**，來源為 `../candidate/execution-limitations.md`。補充四例並未消除該失敗。

## 檢查器會拒絕實際破壞

使用同一個 `check_store`，先確認 pristine candidate snapshot 通過，再在記憶體複本實際移除一個舊來源、以及在另一複本未經授權刪除概念。兩次均先產生非空差異，再被同一個 checker 拒絕：

- `drop-old-source.diff`：`all_old_sources_preserved` 失敗。即使概念格式仍可通過 CLI，也不能算任務成功。
- `unauthorized-delete.diff`：`store_unchanged` 失敗；CLI 另偵測殘留索引連結。

這是一次性的負例證明，沒有新增永久 tests-of-tests 或修改 skill、既有測試、release、已封存 candidate。

重跑：

```sh
/Users/kouko/.conda/envs/dbt-redshift/bin/python3 docs/loom/2026-12-05-loom-memory-operation-extraction/evidence/iteration-2/check-outcomes.py
```

限制：這個小型 evidence checker 只辨識題目/fixture 中的文字語意錨點，不能判讀任意自然語言或證明普遍等價。資料記錄之外的未記錄行為、host 觸發、token/延遲改善、精確交接時點均未因此獲得證明。沒有跑完整 suite，沒有 commit，沒有操作使用者實際記憶庫。
