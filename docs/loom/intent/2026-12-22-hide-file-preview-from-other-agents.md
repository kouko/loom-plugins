# 檔案預覽 plugin 只提供給 Claude Code
originator: kouko
kind: engineering
needs-design: no — 只調整 plugin 的發布清單與存放位置，不新增或改變 GUI、TUI、CLI 參數、API 或檔案格式
status: confirmed 2026-12-22
intent_confirmed_sha: 82c9725d98addf7791313847578ce333db9a0346
publication: automatic — authorized 2026-12-22 by kouko

## Problem

`file-preview` 只能在 Claude Code 運作，但其他 agent 的使用者也會拿到它。在 Codex 加入 loom marketplace 後，清單會列出它，也能安裝成功；在 Antigravity CLI 以整個 repo 安裝時，它會直接被裝進去。這些使用者會看到或裝到一個沒有作用的 plugin。

## Proposed outcome

只有 Claude Code 的使用者能看到並安裝 `file-preview`，其他 agent 只會拿到它們能使用的 loom plugin。

## Acceptance

1. 在全新的 Codex 設定中加入 loom marketplace，plugin 清單只有 `loom-code`、`loom-design`、`loom-workflow`，且無法從該 marketplace 安裝 `file-preview`。
2. 在全新的 Antigravity CLI 設定中以整個 repo 安裝，只會裝入上述三個 plugin。
3. 在全新的 Claude Code 設定中，四個 plugin 都能從 loom marketplace 看到並安裝，`file-preview` 能正常載入。
4. 已安裝舊版 `file-preview` 的 Claude Code 使用者，以原本的更新方式就能取得新版，不必移除重裝。
5. 日後 Claude Code 清單與 Codex 清單的共用 plugin 不一致，或 Claude Code 專用 plugin 又會被其他 agent 取得時，自動測試會失敗。

## Constraints

- marketplace 名稱 `loom` 與四個 plugin 的名稱不變。
- 三個共用 plugin 在各 agent 的既有安裝指令不變。

## Out of scope

- 讓 `file-preview` 支援 Claude Code 以外的 agent。
- 改變 `file-preview` 的預覽功能。
- 自動移除其他使用者電腦上已安裝的 `file-preview`。

## Open questions

- none
