# 淘汰兩支沒有程式呼叫的工具和它們的測試
originator: kouko
kind: engineering
needs-design: no — 只移除內部維護用的工具和測試，沒有使用者直接操作的畫面改變
status: confirmed 2026-12-24
intent_confirmed_sha: 2518db359accd0cb7f8602798eef691bcced8543
publication: automatic — authorized 2026-12-24 by kouko

## Problem
`coldread_role_split.py`（571 行）和 `rehearse_probes.py`（410 行）沒有其他程式呼叫，卻有約 2,970 行測試。每次跑測試和修改專案時，都要負擔它們的時間和維護成本。

## Proposed outcome
移除兩支工具和只為它們存在的測試；測試中檢查其他東西的部分留下。

## Acceptance
1. 兩支工具和只為它們存在的測試都已移除，專案中沒有程式、測試或現行說明仍要人或 agent 使用它們。
2. 刪除的每個測試都有紀錄，說明它檢查的是工具本身，或檢查的是其他東西；後者只有在後果小時才刪除，並寫明原因。
3. 仍在使用的程式和文件中，原本指向這兩支工具的內容，改為直接寫出需要的事實或手動做法，而且照手動做法執行可以成功。
4. 除了版本資料、更新紀錄和第 3 項的文字外，其他工具和給 agent 的說明都沒有改變。
5. 程式和測試的總行數減少，並寫明實際行數。
6. 完整測試通過，包含實際呼叫 agy 的測試。

## Constraints
- 使用者接受的代價：之後想重做那項量測，或用工具預先執行對抗測試時，要從 git 歷史取回。
- 過去變更的紀錄和量測結果不修改。
- 不使用外部審查。

## Out of scope
- 其他工具的精簡
- 涉及同意和安全規則的 D 批測試

## Open questions
- none
