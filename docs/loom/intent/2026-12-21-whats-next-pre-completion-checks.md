# whats-next 在宣稱完成前提供各類成品的最低檢查
originator: kouko
kind: engineering
needs-design: no — 僅擴充既有 Skill 的工程指引與選用時機，不新增使用者介面或獨立狀態機
status: confirmed 2026-12-21
intent_confirmed_sha: c6095347b3e81c95166104d5adffd3f3adf273a3
publication: automatic — authorized 2026-12-21 by kouko

## Problem
不走 Loom 變更的工作（研究報告、資料分析、改設定、寫文件、改提示文字、直接處理的小修改），Agent 說「做完了」之前沒有共用的最低檢查可依循。目前這類檢查只寫在使用者個人的規則檔裡，只在載入該檔的 session 生效，其他設定目錄、其他宿主與其他安裝者都用不到。結果是同一類成品有時驗過、有時沒驗就被宣稱完成，使用者要自己追問才知道實際驗了什麼。

## Proposed outcome
whats-next 在 Loom 變更以外的工作準備宣稱完成時也會被選用，並提供依成品類型區分的最低檢查，讓完成的宣稱帶著實際跑過的檢查與沒跑的項目。

## Acceptance
1. 使用 whats-next 的時機包含「不在 Loom 變更裡的工作準備宣稱完成之前」，Agent 沒被點名時也能在這個時刻選用它。
2. 選用後，Agent 能取得一份依成品類型列出的最低檢查，涵蓋程式碼、文件與報告、設定與基礎設施、資料與分析、提示與 Skill 及規則文字五類。
3. 依這份指引做出的完成回報，寫明哪些檢查實際跑了、哪些沒跑或降級；沒有證據支持的狀態不被宣稱為完成。
4. 在進行中的 Loom 變更裡，這份檢查不取代也不重複該變更所在工作站的驗證。
5. 照已核准計畫直接續作、單純可恢復的失敗、只問事實或只要進度整理的請求，仍然不會選用 whats-next。
6. 選用判斷的對照資料包含新時機的正例與反例，結果區分改善、未改善與未能判定。

## Constraints
- user-decided — 併入既有的 whats-next，不新增 Skill。
- user-decided — 第一版不加任何 hook 或每輪提醒，也不派 Agent 做獨立驗證。
- 新增內容是指引，不作為關卡。
- 延用既有 Loom 工作站、人類確認點與授權界線。

## Out of scope
- 保證在每個宿主的實際 session 中都會被觸發。
- 修改使用者個人的規則檔。
- 模型分級、何時派工、何時該問使用者的規則。
- Loom 工作站內的 Agent 定義與驗證流程。

## Open questions
- none
