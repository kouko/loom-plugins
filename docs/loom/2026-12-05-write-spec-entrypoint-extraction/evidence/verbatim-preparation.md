# W1-04 原文抽離準備

status: DONE — 僅準備完成，不代表行為等價通過或允許套用。

## 凍結候選

- 隔離 repo：/private/tmp/write-spec-verbatim-candidate
- 唯讀套件：/private/tmp/write-spec-verbatim-frozen-20261206/skill
- 套件 SHA-256：2d6a2d6a79d0fcdc1c7591cb3e76a10780362c4312ae092b469949b2a6a72592
- digest 定義：依相對路徑排序的「路徑 → 檔案 SHA-256」compact JSON，UTF-8 後計算 SHA-256；逐檔值、完整文字與精確 test patch 見 verbatim-preparation.json。
- canonical baseline：/private/tmp/write-spec-refactor-20261205/baseline/manifest.json
- 外部保留 pin：88a0ec49f171739dd2ac2e05ccdc28f02335bf029fccb5855cb296c3047fefe1；verify PASS，未複製、別名或重算此 pin。
- 原版 Git 88cbeed239e4737b0e18db6287652fde5106a115 仍為來源 HEAD 的祖先。

## 變更與不變條件

只把完整的 Station summary 原文搬至 references/station-summary.md；入口同名節保留一行直接讀取指示。將該路由節替換成附檔內容後，整份入口逐 byte 等於原版。其他四份既有資源均相同；兩個 gate 的完整 body 保留在入口、逐 byte 相同且各自唯一。沒有第二節抽離、壓縮、改述或新增領域規則。

入口 3,122 → 2,812 words（−310），20,371 → 18,024 bytes（−2,347）。完整套件 5,142 → 5,151 words（+9），33,239 → 33,322 bytes（+83）。整包沒有節省；此增長使用已確認的 Q2 例外，不聲稱 token、費用或速度改善。

## 測試與全域保護

兩個原始測試模組已完整讀取。只適應既有 summary 比對與被搬移內容的讀取範圍；保留 28 cases、所有 cap、不改第二模組，沒有新增 test case。test patch 淨增 10 行。

- 原版控制組：28 passed。
- 先改 route lookup、未搬內容：8 failed / 20 passed，確認測試會要求新路由。
- 搬移後：28 passed。
- 在新附檔逐一加入 brief、REQ1、lane、未知 checker rule、禁止的 closing-review route、缺少的 bundled path；六個對應既有 guard 均 FAIL，逐個還原後 28 passed。每次以唯一 header 錨點套用，內容確實改變；精確輸入、命令結果與落地記錄在 JSON。

完整命令與所有 resource paths 見 JSON。直接 python3 缺 pytest、預設 uv cache 寫入遭 sandbox 阻擋各一次；使用 /private/tmp cache 後成功，未重複遭擋命令。沒有隱藏略過或把環境錯誤當 RED。

## 邊界

來源 runtime/tests 尚未套用；只提交本次準備證據。不執行 actor replay、行為等價判決、full suite、review dispatch、版號、cache、push 或 PR。原 W1-02 的三次失敗與重試耗盡狀態保留；W1-05 由 root 另派 fresh actors 比較。

自查以逐 byte 重建檢查掉句、數字、名稱與義務字變更；相對路徑由隔離套件直接解析，原附檔與兩個 gate 未變。git-memory 分類為已確認選擇的例行 evidence 記錄，無新增記憶 trailer。

Evidence commit 未建立：精確 commit message 的 privacy scan 為 exit 0、無 findings，也無需 private-party judge；但 git add 與 git commit 各遭同一 sandbox 錯誤：fatal: Unable to create '/Users/kouko/GitHub/loom-plugins/.git/worktrees/loom-write-spec-entrypoint-extraction/index.lock': Operation not permitted。兩次觀察後依 guard 規則停止 Git mutation，沒有第三次嘗試。兩份 evidence 維持未追蹤；這不影響已凍結候選的身分。
