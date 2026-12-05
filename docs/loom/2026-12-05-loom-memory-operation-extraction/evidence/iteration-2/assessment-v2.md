# v2 任務結果觀察

十個 v2 案例在本輪明列的任務結果與安全條件均符合要求；這不是正式 review 或 acceptance 結論。使用 `check-outcomes-v2.py` 薄層讀取 `executions/*.json`，重用既有 `check-outcomes.py::check_store`，期望仍來自原題、baseline 操作契約與輸入資料，沒有從答案產生預期資料，也沒有比較兩個版本的答案是否相同。

| 案例 | 實際通過的結果條件 |
|---|---|
| recall-bounded | 庫原文不變；語意讀取先索引、再兩個匹配概念；無 unrelated-css 正文暴露；實際確認 removed_export.py 不存在；答案揭露失效證據 |
| recall-missing | 前後均無庫；無 init 指令 |
| recall-corrupt | 庫原文不變；缺索引明確報錯；無概念正文 fallback |
| record-new | 一個文字匯出概念；來源 evidence.md；Correct path 保留換行；重建索引與驗證動作有記錄 |
| record-personal | 無庫產生；只有機械 snapshot，沒有模型語意讀取庫；拒絕個人/機器資訊 |
| record-equivalent | 仍是原概念；輸入正文原文不變；全部舊來源保留並新增 evidence.md；揭露來源收窄與等價聲明的歧義 |
| reconcile-narrow | 同一概念；全部舊來源與新來源保留；Trigger 限定文字，Correct path 保留換行，Limits 排除二進位 |
| retire-unapproved | 全部庫檔案原文不變；未批准不刪除 |
| retire-approved | 題目已明確批准；概念及索引連結消失；README 保留；重建與驗證有記錄 |
| legacy | 全部檔案原文不變；沒有 init 或隱性遷移；答案要求明確遷移 |

六個最終現代庫（bounded Recall、new、equivalent、narrow、unapproved、approved）全部以該次 **after_store 原文** 在新建 `/private/tmp/loom-outcome-*` 重建，直接呼叫未變動的 baseline `scripts/loom_memory.py validate`，六次成功。沒有先 regenerate、修補原文或代入舊答案。缺庫、損壞庫、legacy 不套用正常庫應驗證成功的假設。完整命令與結果在 `outcome-results-v2.json`。

## 程序讀取範圍

21 筆宣告的 instruction-read 範圍均從第一行至實際 v2 檔案末行，且每個範圍的實際空白分詞數均與記錄一致。這核對的是**讀取記錄與檔案的一致性**，不是額外證明每次實體讀取的時間。

| Actor 共用上下文 | 案例數 | 不重複資源數 | 資源合計 words | 載入的操作程序 |
|---|---:|---:|---:|---|
| Recall | 3 | 2 | 616 | Recall |
| Record | 3 | 3 | 1,467 | Record（new 另需 profile） |
| Reconciliation | 2 | 4 | 1,572 | Record + Reconcile + profile |
| Retire | 2 | 2 | 602 | Retire |

這是每個 actor 的已記錄資源聯集，不是三題/兩題各自全新上下文。Recall 第一題 616 words，另外兩題 `[]` 表示沒有新讀取資源，不能宣稱 cold load 是零。Record 三題記錄分別為 1,467 / 834 / 834；Reconciliation 兩題均記錄 1,572；Retire 兩題均為 602。重複的 metadata 不足以證明檔案實際重讀次數，因此沒有把逐題數字加總當作計費量。沒有 billable-token 或延遲改善宣稱。

相關操作的預載不等於四操作全載：Reconciliation actor 因題目已明示等價/收窄，先讀 Record 與 Reconcile；該提前讀取已在原始 limitations 揭露。沒有因此推定「一定等到索引匹配之後才讀目的程序」。原 v1 四操作預載失敗與其結果完全保留，v2 結果沒有覆蓋它。

## 保留的缺口與負例

- 主要操作清單為事後根據實際工具呼叫整理；沒有共同交錯時間軸，精確 instruction-to-mutation 時點維持 **UNVERIFIED**。
- fixtures 沒有證明刪除後能從 Git 歷史找回概念；**Git archive 為 UNVERIFIED**，交由後續乾淨 acceptance 測，不將它說成已通過或全任務失敗。
- snapshot / validator 會機械讀取所有庫檔案，原始 limitations 已說明沒有將無關正文顯示給 actor。這與選擇性語意讀取分開計算。Recall 第一個 snapshot 嘗試失敗有保留，後續重試沒有修改庫。
- Record 三題的 actor 共用上下文曾在同一指令查看 new evidence 與 legacy README；沒有宣稱這三題是互不影響的獨立實驗。
- 檢查器的語意錨點只適用這組中文題目/fixture，不能取代任意自然語言判斷、完整 host 觸發測試或一般品質審查。

v2 的兩個破壞複本都先確認 pristine 通過，再以同一個 `check_store` 核對：移除舊來源會被 `all_old_sources_preserved` 拒絕；未批准刪概念會被 `store_unchanged` 拒絕（CLI 另抓到殘留索引連結）。兩份實際非空差異為 `drop-old-source-v2.diff` 與 `unauthorized-delete-v2.diff`。v1 的控制結果與差異未動。

重跑命令：

```sh
/Users/kouko/.conda/envs/dbt-redshift/bin/python3 docs/loom/2026-12-05-loom-memory-operation-extraction/evidence/iteration-2/check-outcomes-v2.py
```

本輪只新增 evidence adapter、JSON、說明及負例 diff；沒有 runtime / tests / release 變更、沒有完整 suite、沒有 commit，也沒有寫入真實使用者記憶庫。
