# 看 Herdr tab 時一併讀取 session 紀錄
originator: kouko
kind: engineering
needs-design: no — 僅調整既有 skill 的內部操作指引，不新增介面或程式。
status: confirmed 2026-12-07
intent_confirmed_sha: 3197b2098ad001ff28f9f3a1e015f77e47110b8f
publication: automatic — authorized 2026-12-07 by kouko

## Problem
Agent 查看 Herdr tab 時主要依賴終端輸出，可能漏掉畫面外已討論的內容，使用者無法僅靠查看 tab 取得足夠的對話背景。

## Proposed outcome
Agent 查看指定 Herdr tab 的內容時，同時參考終端輸出與對應 session 的已儲存對話紀錄，並清楚交代無法取得的內容。

## Acceptance
1. 使用更新後 skill 的 agent 能取得指定 tab 對應 session 中不在終端畫面內的對話內容，並能區分對話紀錄與終端輸出的來源。
2. 無法定位或讀取對應 session 時，agent 明確回報限制，不把終端輸出宣稱為完整對話。
3. 交付僅調整 skill 指引與必要的驗證、版本及流程紀錄，不新增或修改對話讀取程式。

## Constraints
- user-decided — 採用第一種做法：只改 skill 指引，由 agent 自行定位與讀取 session 紀錄。
- 保留現有終端讀取與對話搜尋能力。

## Out of scope
- 新增對話讀取工具或修改現有搜尋程式。
- 修改 Herdr 本體。

## Open questions
- none
