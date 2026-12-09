# 保護主分支同步 — 實際驗收結果

Tried on 2026-12-08, in a clean copy of the project at de201ef37f2b5314bdb81cf479b5e8d46deffaa0. How I tried each line and what came back: `docs/loom/2026-12-08-main-fast-forward-sync/evidence/acceptance-test-evidence.md`.

## 逐條驗證你的要求

| # | 你的要求 | Verdict | 實際結果 | Re-run |
|---|---|---|---|---|
| 1 | Fast-forward-only synchronization from the corresponding remote trunk is allowed on main and master, including the command form used by the Viewfinder session. | works | 兩種主分支在既有自動暫存設定下，可由代理先取得遠端資料，再於另一個工具呼叫使用原本的快轉合併命令完成同步，無須手動處理。 | re-tested |
| 2 | Direct commits, direct pushes to protected branches, merges from feature branches, and merges without an explicit fast-forward-only restriction remain refused under the existing protection policy. | works | 受保護操作及額外合併設定維持拒絕；取得同名標籤後，會拒絕有歧義的短名稱，明確指定遠端分支則只同步到正確主分支。 | re-tested |
| 3 | A permitted synchronization preserves local tracked and untracked work; divergence or an obstructing local change stops the operation without discarding work. | works | 隱含自動暫存的修改遭拒；明確關閉自動暫存後，安全同步保留修改，分歧與受阻操作停止且未改動分支、檔案或暫存備份。 | re-tested |
| 4 | The exception follows the effective checkout for command forms already recognized by the guard, including directory changes and git -C, and behaves consistently through the shared hook and its existing host adapters. | works | 重驗切換目錄與指定 Git 目錄後結果一致，兩種直接掛鉤及另外兩種宿主轉接測試均通過。 | re-tested |
| 5 | Existing feature-branch operations and the explicit protection opt-out retain their current behavior. | works | 重驗功能分支操作及明確關閉保護仍獲准，相關回歸測試全部通過。 | re-tested |

## 對你既有的資料做了什麼

驗收只操作新建的臨時版本庫，沒有改動你的既有專案資料。掛鉤只判斷是否允許命令；獲准的同步由 Git 更新分支與工作檔案。修正後，會隱含暫存已修改檔案的命令遭拒；明確關閉自動暫存後，受阻同步由 Git 停止，分支、檔案及暫存備份均保持原狀。

## 代你決定的事項

- **只接受明確且單一的對應遠端來源** — 實作者選擇要求明示僅快轉與可唯一辨識的對應遠端主分支，拒絕標籤、修訂運算、額外來源及衝突選項；放寬需另改判斷與測試。
- **交由 Git 保護歷史與本機修改** — 實作者選擇讓掛鉤只判斷命令、由 Git 停止分歧或受阻同步；初驗發現自動暫存設定會破壞此假設，修正後會先阻止這種命令，或要求明確關閉自動暫存再交給 Git。
- **保守處理既有合併設定** — 只要主分支設定了額外合併選項，就拒絕這次同步，即使其中某些選項本身無害；若自動暫存已啟用且有已追蹤或已暫存的修改，也拒絕隱含自動暫存的同步，但乾淨目錄與只有未追蹤檔案仍可使用原命令。這可能多擋部分安全命令；日後若要放寬，需要逐項證明安全並補驗。
- **避免前置操作改變安全判斷的依據** — 同一串命令只允許先切換目錄；變數賦值、重新導向或任何其他前置操作，都會讓後面的主分支同步遭拒。取得遠端資料也必須獨立呼叫，才能先看見新取得的來源，再判斷合併是否安全；代理仍可自動完成兩次呼叫。若遠端標籤與短名稱相同，短名稱會遭拒，明確指定遠端追蹤分支仍可同步。代價是部分安全的組合命令也要拆開，換來較少的特殊判斷規則。
- **沿用既有命令解析與各宿主共用入口** — 實作者沒有擴大支援的命令包裝形式，也沒有改變合併後清理政策；若要擴大支援，需要另外處理。
- **次版本發行與文件同步** — 實作者因保護說明變更選擇提升次版本，更新發行記錄、說明及版號檢查，並由單一來源產生衍生資訊；變更發行策略需再同步這些項目。
- **保留工作目錄並更名工作分支** — 實作者沿用原本乾淨的專用工作目錄，改成可識別本次修正的分支名稱；之後發布與清理會使用此名稱。
- 沒有被主代理駁回的重要或致命問題。

## 你要求跳過的步驟

無；沒有跳過任何步驟。完整自動測試由接受變更前的檢查執行，失敗會阻擋接受；本次另跑相關測試，全部通過。

## 還不確定你是否想要的事情

無；初驗的兩項問題，以及獨立審查指出的前置操作與新取得同名標籤漏洞均已修正，歷次紀錄保留於證據中。
