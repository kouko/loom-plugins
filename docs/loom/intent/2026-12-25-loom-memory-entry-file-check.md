# 盤點時檢查 CLAUDE.md 是否引入 @AGENTS.md，避免記憶索引不被 Claude Code 讀到
originator: kouko
kind: engineering
needs-design: no — 只改 loom-workflow 的 loom-memory 盤點腳本、指引與測試，沒有使用者直接操作的畫面或 CLI 介面
evidence: [docs/loom/intent/2026-12-24-loom-memory-build-capture-and-recall.md]
status: confirmed 2026-12-25
intent_confirmed_sha: 559fd50f417ecb3274ee1f1d77d9aab2b3816fc6
publication: automatic — authorized 2026-12-25 by kouko

## Problem
`loom-memory` 改以 `AGENTS.md` 作為跨宿主共用的精簡記憶索引入口，但在其他 adopting repo 中，可能已經存在 `CLAUDE.md` 卻沒有寫入 `@AGENTS.md`。在此情況下，Claude Code 啟動時預設只讀 `CLAUDE.md`，不會讀到 `AGENTS.md` 裡的記憶索引連結；現行 `triage_host_memory.py` 與 `SKILL.md` 也不會偵測或提醒這個落差。

## Proposed outcome
`triage_host_memory.py`（CLI 輸出與 `--hook` 提醒）在盤點時一併唯讀檢查 repo 根目錄的 `AGENTS.md` 與 `CLAUDE.md` 狀態；當 `CLAUDE.md` 存在但未包含 `@AGENTS.md` 時（或缺少 `AGENTS.md`），清楚回報與提醒使用者，確認後才補上 `@AGENTS.md`，確保 Claude Code 也能讀到 `AGENTS.md` 的記憶索引。

## Acceptance
1. `triage_host_memory.py` JSON 輸出新增唯讀的入口檔狀態欄位，能正確分辨：`ok`（有 `AGENTS.md`，且無 `CLAUDE.md` 或 `CLAUDE.md` 已含獨立的 `@AGENTS.md`）、`claude_md_missing_import`（有 `AGENTS.md` 與 `CLAUDE.md`，但 `CLAUDE.md` 未引入 `@AGENTS.md`）、以及 `missing_agents_md`（無 `AGENTS.md`）。
2. `--hook` 模式在偵測到 `claude_md_missing_import` 時，會在 `additionalContext` 明確提醒 `CLAUDE.md` 未引入 `@AGENTS.md`，因此 Claude Code 可能讀不到 `AGENTS.md` 的記憶索引。
3. 盤點腳本與 hook 本身維持嚴格唯讀，未經使用者明確確認不會自動修改 `CLAUDE.md` 或建立 `AGENTS.md`；`loom-memory/SKILL.md` 說明在確認後才協助補上 `@AGENTS.md`。
4. `loom-workflow` 既有與新增測試全部通過，並依規範同步 patch 版號與發佈中繼資料。

## Constraints
- 維持 `triage_host_memory.py` 與 `--hook` 嚴格唯讀，不無聲修改使用者的 `CLAUDE.md`。
- 不誤判註解或程式碼區塊內的 `@AGENTS.md` 範例為有效引入。
- 僅修改 `loom-workflow` plugin。

## Out of scope
- 自動修改或建立 adopting repo 的 `CLAUDE.md` / `AGENTS.md`
- 檢查子目錄下的多層 `CLAUDE.md`
- 修改 `loom-code` 或 `loom-design`

## Open questions
- none
