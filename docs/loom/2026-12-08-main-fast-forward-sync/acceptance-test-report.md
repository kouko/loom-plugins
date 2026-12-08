# 保護主分支同步 — 實際驗收結果

Tried on 2026-12-08, in a clean copy of the project at 926d048c81d26b62bbd88443c2882ba6900a3b4e. How I tried each line and what came back: `docs/loom/2026-12-08-main-fast-forward-sync/evidence/acceptance-test-evidence.md`.

## 逐條驗證你的要求

| # | 你的要求 | Verdict | 實際結果 | Re-run |
|---|---|---|---|---|
| 1 | Fast-forward-only synchronization from the corresponding remote trunk is allowed on main and master, including the command form used by the Viewfinder session. | partly | 兩種主分支的一般同步都成功，但分支設定要求壓縮合併時，命令獲准卻只暫存變更，沒有同步分支位置。 | — |
| 2 | Direct commits, direct pushes to protected branches, merges from feature branches, and merges without an explicit fast-forward-only restriction remain refused under the existing protection policy. | fails | 明示的受保護操作都被拒絕，但分支設定能把獲准的同步變成在主分支暫存開發變更。 | — |
| 3 | A permitted synchronization preserves local tracked and untracked work; divergence or an obstructing local change stops the operation without discarding work. | fails | 一般修改、未追蹤檔案與分歧保護通過；使用者現有的自動暫存設定卻讓受阻同步繼續，推進分支並留下衝突與暫存備份。 | — |
| 4 | The exception follows the effective checkout for command forms already recognized by the guard, including directory changes and git -C, and behaves consistently through the shared hook and its existing host adapters. | works | 切換目錄與指定 Git 目錄的命令判斷一致，兩種直接掛鉤與另外兩種宿主轉接測試均通過。 | — |
| 5 | Existing feature-branch operations and the explicit protection opt-out retain their current behavior. | works | 功能分支操作及明確關閉保護仍獲准，既有回歸測試通過。 | — |

## 對你既有的資料做了什麼

驗收只操作新建的臨時版本庫，沒有改動你的既有專案資料。實際使用此版本時，若既有設定啟用自動暫存，阻擋同步的本機修改可能變成衝突內容，原修改另存於 Git 暫存備份，主分支也已前進；這不符合本次要求的「停止操作」。

## 代你決定的事項

- **只接受明確且單一的對應遠端來源** — 實作者選擇要求明示僅快轉與可唯一辨識的對應遠端主分支，拒絕標籤、修訂運算、額外來源及衝突選項；放寬需另改判斷與測試。
- **交由 Git 保護歷史與本機修改** — 實作者選擇讓掛鉤只判斷命令、由 Git 停止分歧或受阻同步；本次驗收證明自動暫存設定會破壞此假設，需修正後重驗。
- **沿用既有命令解析與各宿主共用入口** — 實作者沒有擴大支援的命令包裝形式，也沒有改變合併後清理政策；若要擴大支援，需要另外處理。
- **次版本發行與文件同步** — 實作者因保護說明變更選擇提升次版本，更新發行記錄、說明及版號檢查，並由單一來源產生衍生資訊；變更發行策略需再同步這些項目。
- **保留工作目錄並更名工作分支** — 實作者沿用原本乾淨的專用工作目錄，改成可識別本次修正的分支名稱；之後發布與清理會使用此名稱。
- 沒有被主代理駁回的重要或致命問題。

## 你要求跳過的步驟

無；沒有跳過任何步驟。完整自動測試由接受變更前的檢查執行，失敗會阻擋接受；本次另跑相關測試，全部通過。

## 還不確定你是否想要的事情

無；已發現的兩項問題均違反既定要求，應修正後再驗收。
