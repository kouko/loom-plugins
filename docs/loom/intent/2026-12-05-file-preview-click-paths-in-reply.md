# 點回覆內文裡的檔案路徑就打開 file-preview 預覽
originator: kouko
kind: product
needs-design: yes — 改變回覆內文的點擊行為、拿掉回覆下方連結列、預覽面板文字改英文；既有 spec 描述的是連結列，沒有涵蓋點內文路徑
evidence: [docs/loom/2026-12-04-file-preview-pane-mod/spec.md, docs/loom/intent/2026-12-04-file-preview-pane-mod.md]
status: confirmed 2026-12-05
intent_confirmed_sha: 13ac861a5d843644d38069efca5fb5c0dbef2d95
publication: automatic — authorized 2026-12-05 by kouko

## Problem
使用者想在 Claude Code 對話裡點回覆中提到的檔案，在旁邊看到排版後的 Markdown 或差異比對。現在 file-preview 另外在每則回覆下方加一列灰色連結，使用者不知道要點那一列；而且在 Claude Code 2.1.337 上，點下去打開的是 Claude Code 內建的檢視器（Markdown 不排版、沒有差異比對），不是 file-preview 的預覽。結果 file-preview 的核心功能實際上用不到。

另外兩點：預覽面板上方的按鈕與提示文字目前是中文，使用者要英文；使用者希望面板能拉得更寬。

## Proposed outcome
回覆內文裡、以及工具執行紀錄那一列（例如讀檔、寫檔）裡提到的檔案路徑本身就能點，點了打開 file-preview 的預覽；字面讀起來跟原本一樣，不另外多一列連結。預覽面板上的文字是英文。

## Acceptance
1. 在全螢幕終端，單擊回覆內文裡的檔案路徑（Markdown 連結、帶行號路徑、反引號路徑、句子中直接寫的路徑四種寫法），打開的是 file-preview 的預覽（有三個切換按鈕），不是 Claude Code 內建的檢視器；有行號時停在那一行。
2. 在全螢幕終端，單擊有顯示檔名的工具執行紀錄（寫檔、編輯檔案，以及單獨一列顯示檔名的讀檔）裡的檔案路徑，打開的也是 file-preview 的預覽，不是內建檢視器。
3. 點 Markdown 檔，預覽是排版後的樣子（標題、清單、表格照格式顯示，不是 `#`、`-` 原字）。
4. 回覆內文與工具執行紀錄的字面不變：路徑後面不多出網址或其他文字，回覆下方不再出現 `in files:` 那一列。
5. 預覽面板上的按鈕與所有提示文字都是英文。
6. 原有行為不退步：不存在的路徑不能點；非文字檔、太大的檔案照舊顯示對應提示（改英文）；差異檢視兩種比對基準照舊可用。
7. 預覽面板打開時，寬度是 Claude Code 允許的最寬（終端寬度的 45%）；使用者手動拖拉過的寬度在這個上限內仍然優先。

## Constraints
- 只支援 Claude Code 全螢幕終端與桌面版（沿用 2026-12-04 intent）。
- user-decided — 預覽打開時開到允許的最寬（kouko 2026-12-05）。
- user-decided — 工具執行紀錄的路徑也納入範圍（kouko 2026-12-05）。
- Claude Code 限制側邊面板最寬為終端寬度的 45%，mod 無法超過；使用者拖拉的寬度在這個上限內優先。

## Value case
- 受益者：在 Claude Code 裡讀 Claude 回覆、想看檔案內容或差異的使用者（kouko 本人）。
- 急迫性：file-preview 剛發佈的核心功能在目前版本點不到，等於沒有作用。
- 既有替代：Claude Code 2.1.335 起的內建檢視器可看檔案，但 Markdown 不排版、沒有差異比對。
- 被擠掉的工作：無。
- GO — 核心功能目前失效，修好才有用。

## Out of scope
- 讓面板寬於 Claude Code 允許的 45% 上限（mod 做不到）。
- Codex、OpenCode、Antigravity；一般（非全螢幕）終端。
- 收成一行摘要、沒有檔名的讀檔紀錄（例如 `Read 1 file`）；維持收起，不展開（kouko 2026-12-05 選 B）。
- 改變 Claude Code 內建檢視器本身的行為（例如在它處理的地方攔截點擊）。

## Open questions
- none
