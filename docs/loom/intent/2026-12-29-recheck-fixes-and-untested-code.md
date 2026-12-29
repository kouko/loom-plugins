# 修正過、只模擬過或沒有測試的地方，不能當成已驗證
originator: kouko
kind: engineering
needs-design: no — changes internal build and acceptance rules and the checker's text reading; no command, screen or external interface changes
status: confirmed 2026-12-29
intent_confirmed_sha: 37715b19f469fb4efbd57ab01a464cd13cbb90d9
publication: automatic — authorized 2026-12-29 by kouko

## Problem
有些地方沒有真正驗證過，流程卻把它們當成已驗證，使用者要到合併後才發現故障：

- 修正本身可能帶來新的故障，但修正後只重跑既有測試，不會再攻擊修正的地方。
- 驗收時，用替代品模擬過的部分也可能被標成 `works`。只讀過程式碼不算數，現行規則已有寫明。
- 改到的程式若沒有任何測試會執行，完整測試通過時，使用者不會知道那部分沒測過。
- PR 說明或計畫的行內程式碼出現 HTML 註解開頭符號，或某行以三個反引號開頭但只是行內程式碼時，檢查程式讀不到後面的文字。內容正確的 PR 因此被擋（PR #293 第一次送出時發生），計畫裡選定的外部審查則被當成沒選，且沒有提示。
- 計畫把外部審查記成 `openai`、`google` 或 `anthropic` 時，也被當成沒選，且沒有提示；說明文件要求寫的正是公司名稱。
- 上一次變更留下兩處規則缺口：報告的內容規格沒有列出舊缺陷段落；被反駁但 reviewer 仍堅持的問題，沒寫理由怎麼填，agent 只能自己判斷。

## Proposed outcome
沒有真正驗證過的地方，會再驗一次，或清楚告訴使用者。

| 情況 | 結果 |
| --- | --- |
| 修好一個 `important` 以上的問題，且改到會執行的程式或 agent 遵循的規則 | 既有測試通過後，對抗 agent 只攻擊這次修正的地方，每個修正回合一次 |
| 這次攻擊又找到問題 | 修好並重跑測試，不再派第三次，避免沒有盡頭 |
| 修正只改紀錄、版號或一般說明文字 | 不再攻擊 |
| 驗收項目的某部分只用替代品模擬過 | 該部分算沒試過，整條標 `not verified`，寫明原因 |
| 改到的程式沒有任何測試會執行 | 不擋，列在驗收報告；沒有報告時在對話中告訴使用者 |
| 行內程式碼含註解開頭符號，或一行以三個反引號開頭但不是程式碼區塊 | 照常讀後面的文字 |
| 真正的註解與程式碼區塊 | 與現行相同，裡面的文字不算 |
| 註解結束後，同一行直接接標題 | 不算標題，與 Markdown 標準一致 |
| 外部審查記成公司名稱 | 與記成工具名稱同樣有效 |
| 外部審查記成認不得的名稱 | 拒絕並說明可用的名稱，不再當成沒選 |
| 問題被反駁，但 reviewer 仍堅持 | 規則寫明不修的理由怎麼填 |
| 報告的內容規格 | 列出舊缺陷段落，與報告範本一致 |

預計的檔案清單（依 `976b31108` 的現況推估）：

| 動作 | 檔案 | 這次的內容 |
| --- | --- | --- |
| 新增 | `docs/loom/intent/2026-12-29-recheck-fixes-and-untested-code.md`、`docs/loom/2026-12-29-recheck-fixes-and-untested-code/` | 變更紀錄 |
| 修改 | `loom-code/skills/build/references/` 的 `fix.md`、`integration.md`、`recovery.md`、`adversarial.md`，`loom-code/agents/adversary.md` | 修正後再攻擊一次的條件與範圍 |
| 修改 | `loom-code/agents/acceptance-tester.md`、`loom-code/skills/closing-review/references/` 的 `acceptance.md`、`acceptance-test-report.md` | 模擬的部分不算 `works`；報告列出沒有測試的程式 |
| 修改 | `loom-code/scripts/loom_checker/rule_checks/publish.py`、`loom-code/scripts/loom_checker/reviewers.py` | 讀完整的文字；認得公司名稱，拒絕認不得的名稱 |
| 修改 | `loom-code/skills/write-plan/references/second-vendor-record.md` | 寫明可用的名稱 |
| 修改 | `loom-code/skills/closing-review/references/fixes.md`、`loom-code/contract/manifest.yaml` | 補上兩處規則缺口 |
| 修改 | `loom-code/tests/` 的對應測試 | 驗證上述行為 |
| 修改 | `loom-code` 的版號、`CHANGELOG.md`、各語言 README、根目錄 `README.md` | 升 minor 版 |
| 刪除 | 無 | — |

## Acceptance
1. 規則寫明：修好 `important` 以上的問題後，對抗 agent 對修正處再攻擊一次；同一處寫明不需要再攻擊的情況，以及每個修正回合最多一次。
2. 驗收規則寫明：只用替代品模擬過的部分不能算 `works`。
3. 規則寫明：改到的程式沒有任何測試會執行時，必須告訴使用者；報告範本有放它的位置。
4. PR 說明的行內程式碼含註解開頭符號，或有一行以三個反引號開頭但不是程式碼區塊時，後面的段落仍讀得到；真正的註解與程式碼區塊裡的標題仍不算數，註解結束後同一行直接接的標題也不算數。
5. 計畫裡在這類文字之後選定的外部審查仍然有效。
6. 外部審查記成 `openai`、`google`、`anthropic` 與記成 `codex`、`gemini`、`claude` 效果相同；記成其他名稱會被拒絕，並列出可用的名稱。
7. 修正規則寫明：被反駁但 reviewer 仍堅持的問題，不修的理由怎麼填。
8. 報告的內容規格列出舊缺陷段落，與報告範本一致。

## Constraints
- 不新增需要使用者回答的停頓點。
- 依 `AGENTS.md` 同步版號、CHANGELOG、衍生 manifest 與 README。

## Out of scope
- 為缺少測試的程式補測試，或擋下這類變更。
- 審查人數政策，以及哪些發現會退回的條件。

## Open questions
- none
