# 讓 Loom 通用地接受有效重用的既有驗證測試
originator: kouko
kind: engineering
needs-design: no — 修正 checker 內部對既有測試與本次執行證據的接受判定，沿用現有 finalize-review 及 reviewer 確認流程，不新增使用者介面；每筆驗證仍為接受或拒收的單一結果
status: confirmed 2026-12-01
intent_confirmed_sha: 6a0515e3d197ddf3a84acf15950369e51ff8d0d7
publication: automatic — authorized 2026-12-01 by kouko
evidence: [docs/loom/research/2026-12-01-swift-test-reuse.md]

## Problem

使用 Loom 處理工具未支援辨識的語言、測試框架或自訂執行指令時，已存在且有通過紀錄的驗證測試可能無法直接重用於審查收尾。komado-Refs 的實際送審資料即使附上 reviewer 確認仍被拒收；komado-Viewfinder 的測試執行方式也遇到同類辨識限制。代理因此無法使用既有驗證完成審查，或必須另外維護重複驗證程式。

## Proposed outcome

本次先解決 Swift 專案重用既有測試的問題，採用不依賴專案特例的證據判定途徑；工具無法自行辨識測試時，可由當輪 reviewer 確認，而不將無法判斷視為已確認沒有執行。未實際通過、證據不符或不屬於本次內容的測試仍不能被接受。komado-Refs 與 komado-Viewfinder 是實際驗證案例，不是支援範圍或專屬分支。

## Acceptance

1. 對目前工具尚未支援辨識的 Swift 測試執行方式，已提交的既有驗證測試能藉由合格的當輪 reviewer 確認完成 finalize-review，且產生的審查證明通過 checker 驗證；不必為各專案新增專屬辨識器、複製測試或增加僅為繞過檢查的包裝程式。已具原生結果的 Xcode 路徑可用共用結果讀取器，不排除 Acceptance 6 的有界支援。
2. 工具已確認未執行或未通過的測試仍被拒收；工具無法判斷時，沒有合格確認亦被拒收。零測試、全跳過、只通過其他測試、測試未納入執行，以及錯誤版本、錯誤 reviewer 或錯誤輸出的確認，不能被當成該測試的有效通過證據。
3. 在乾淨隔離環境中，以 komado-Refs 的既有 Swift Testing 測試與 komado-Viewfinder 的既有 XCTest 測試及各自實際執行方式驗證上述通用能力，確認修補不依賴專案名稱、固定目錄或腳本名稱；混合框架輸出中的有效通過不會只因另一框架回報零測試而被誤拒收。
4. 已提交的普通 Swift 程式與測試檔能被 Loom 的共用程式檔辨識納入，不再因缺少可執行權限或 shebang 而漏算；現有已支援測試的接受與拒收保障維持成立。
5. 相關回歸測試、完整 Loom package suite、獨立審查與獨立驗收通過；變更的 plugin 版本及發行資料一致，保留研究、實驗與驗收的可追溯證據。
6. 能讀取 Xcode 原生 `.xcresult` 結果，辨識指定 target 與測試的通過狀態；相同顯示名稱、不同 suite 的同名方法與參數化測試不因全專案名稱重複而被拒收。Xcode app 與 `xcodebuild` CLI 產生的結果共用判定，保留既有 standalone xctest 確認途徑。
7. 原生結果必須由已完成的本次執行取得，並對應受審程式碼、來源測試與指定測試識別；舊結果、錯誤來源版本、失敗、跳過、零測試、不完整結果、其他 target 的同名測試與不支援的格式不得被當成有效通過證據。GUI 結果實測與 CLI 啟動受阻須分開回報；CLI 相容性須有可執行的結果讀取與邊界測試，不把模擬當成真實 CLI 端到端通過。

## Constraints

- 沿用現有 reviewer 確認流程；執行指令必須成功，且確認必須對應本次受審功能內容、當輪 reviewer 與本次輸出。
- 工具已能確認測試沒有執行或沒有通過時，不得用 reviewer 確認覆蓋該結果；不能僅靠副檔名、指令成功退出或其他測試通過而放行。
- 不修改兩個目標專案的原始工作目錄、既有測試或使用者資料；需要實際執行時使用隔離副本，避免測試影響使用者的剪貼簿或其他執行中狀態。
- user-decided — 2026-12-01：使用者在研究後明確要求「先實作讀取 Xcode 原生結果檔的最小版本，讓 Loom 能接受由 Xcode app 或命令列觸發的測試結果 同時也要支援 CLI (雖然現在沒辦法測試....」。此要求確認新增 Acceptance 6–7；不等待重開 Mac，不宣稱 CLI 啟動已修復。
- agent-decided — 這是同一個既有 Swift 重用變更的延伸；舊有測試與獨立審查只證明原範圍，新的功能內容必須重新執行 Build 與 closing-review，不能沿用既有 attestation 作為新功能證明。原生結果來源版本仍須合格 reviewer 確認，機器不從檔案時間或路徑猜測建置版本。

## Out of scope

- 擴充非 Swift 語言或測試框架的支援，以及超出有界 Xcode 原生結果讀取的完整自動探索能力。
- 修改 Swift 專案的產品功能、測試框架或建置流程。
- 與既有測試重用無關的測試框架功能及全面的 checker 重構。

## Open questions

- none
