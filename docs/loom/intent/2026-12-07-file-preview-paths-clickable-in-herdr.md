# 說明在 herdr 終端裡要怎麼設定，才能點回覆中的路徑打開 file-preview 預覽
originator: kouko
kind: engineering
needs-design: no — 只改 file-preview 的說明文件與版號，不改任何可見行為
evidence: [docs/loom/2026-12-05-file-preview-click-paths-in-reply/spec.md, docs/loom/2026-12-05-file-preview-click-paths-in-reply/acceptance-test-report.md]
status: confirmed 2026-12-07
intent_confirmed_sha: f44a48322727702b21f7bee22c9dbfd81fa6b113
publication: automatic — authorized 2026-12-07 by kouko

## Problem
在 herdr 終端裡用 file-preview 0.2.0 時，回覆裡的藍色路徑點了沒反應，路徑後面還多出 `(file:///…)`。原因是 Claude Code 只對它認得的終端畫可點連結，herdr 不在名單上；plugin 本身改不到這個判斷。在 herdr 裡設 `FORCE_HYPERLINK=1` 後再開 Claude Code，點路徑就會打開預覽、網址字樣也消失（kouko 2026-12-07 在 herdr 實測）。但 README 沒寫這件事，下次遇到的人（包括使用者自己）不會知道要這樣設。

## Proposed outcome
file-preview 的說明文件告訴使用者：在 herdr 這類 Claude Code 認不出的終端裡，要設 `FORCE_HYPERLINK=1`（建議只在那個終端裡設）才能點路徑打開預覽，並附上可以直接貼進 shell 設定檔的寫法；新版本發佈出去。

## Acceptance
1. file-preview 的英文、日文、繁體中文三份 README 都有一段說明：在 herdr 等 Claude Code 認不出的終端裡，路徑會顯示成「路徑 (網址)」且點了不開預覽，要設 `FORCE_HYPERLINK=1` 後重開 Claude Code。
2. 這段說明附一段只在 herdr 裡才設定的 shell 寫法（判斷 `TERM_PROGRAM` 是 `herdr`），照貼進 zsh 設定檔後，在 herdr 新開的 shell 裡 `FORCE_HYPERLINK` 是 1，在其他終端裡沒有設定。
3. file-preview 發佈為新的修補版本（0.2.1），更新紀錄寫明這次只補 herdr 的設定說明。

## Constraints
- user-decided — 不改 plugin 程式；用環境設定解決，README 補說明（kouko 2026-12-07 選「2 搭配 3」）。
- user-decided — 建議寫法只在 herdr 裡開啟，不影響其他終端（kouko 2026-12-07）。
- 使用者自己的 shell 設定檔已在本變更之外加上同一段設定（不屬於這個 repo）。

## Out of scope
- 改 file-preview 的程式或可見行為。
- 改 herdr 或 Claude Code 本身。
- 列出 herdr 以外每一種認不出的終端。
- 預覽面板寬度。

## Open questions
- none
