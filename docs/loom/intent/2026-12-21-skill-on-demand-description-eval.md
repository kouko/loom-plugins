# skill-on-demand：用測試比較與迭代 description
originator: kouko
kind: engineering
needs-design: no — 範圍為既有 skill 的內部選用描述與驗證，不新增介面、外部 API 或檔案格式。
status: confirmed 2026-12-21
intent_confirmed_sha: 19212a980f4fcad700538ae2dd58c92ec54a6995
publication: automatic — authorized 2026-12-21 by kouko

## Problem

目前已讀過 description，發現「具體能力缺口」與「例行工作留在本機」可能存在不同解讀，但尚未測試是否會影響 agent 選用 skill。既有案例要求先套用 skill-on-demand，無法據此判斷 description 是否讓 agent 在正確時機選用它。

## Proposed outcome

以可比較的選用結果判斷現版與候選 description 的差異，依觀察到的錯誤迭代；有足夠改善證據才採用新版，沒有改善則保留現版。

## Acceptance

1. 報告可追查現版與各候選文字在同一組請求下的選用結果、預先確定的判準及逐案差異，且測試未預先指定必須載入 skill-on-demand。
2. 測試涵蓋明確的外部 skill 查找與比較、現有能力缺少方法、一般本機工作、缺少私人資料或存取權，以及離線與來源限制；可分別辨識誤選與漏選，不只呈現總分。
3. 迭代與最終驗證分開保留證據，能看出候選是否只符合反覆調整用的案例，以及原先正確的選用是否退步。
4. 僅在選用結果改善且保留的邊界未退步時更新正式 description 與必要的同步資料；否則保留現版並交代原因。模擬選用與真實宿主自動載入的已驗證範圍分開標示。

## Constraints

- 評估焦點是 description 對選用的影響，不能以主文載入後的表現或文字長度代替。
- 保留已確認的分類、查找、比較與選讀職責，以及現有權限、隱私與來源限制。
- 測試使用合成請求，不發出實際外部 skill 查詢或傳送私人任務內容。
- 有證據支持時，正式修改限於 description、直接受影響的測試及必要發布資料。

## Out of scope

- 修改 skill 主文、讀取器、來源目錄或重建分類。
- 擴增搜尋權限、安裝外部 skill、建立常駐評估服務或全面重寫其他 skill 的描述。

## Open questions

- none
