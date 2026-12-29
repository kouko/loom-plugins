# 對齊 Antigravity CLI 1.6.4 的 hook 規格與 Stop 交付檢查 — what I tried and what happened

Tried on 2026-12-29, in a clean copy of the project at 8a95361b1. How I tried each line and what came back: `docs/loom/2026-12-29-update-agy-hook-tool-names/evidence/acceptance-test-evidence.md`.

## 你要求的每一條

| # | 你要求的內容 | Verdict | 實際結果 | Re-run |
|---|---|---|---|---|
| 1 | `loom-workflow/hooks.json` 的 `PreToolUse` matcher 只比對 `write_file\|edit_file`，不再包含 `write_to_file`、`replace_file_content` 或 `multi_replace_file_content`。 | works | 檢查設定檔與自動化測試皆確認只比對 `write_file\|edit_file`，舊版工具名已移除；自動化測試套件會在接受前再跑一次並阻擋失敗。 | — |
| 2 | 以 `agy 1.6.4` 的 `write_file` 或 `edit_file` payload（路徑在 `toolCall.args.Path`）呼叫 `loom-workflow/scripts/agy-validate-skill-folder.sh` 時，寫入 skill 巢狀子目錄會回傳 `{"decision":"deny",...}`，寫入合法扁平路徑會回傳 `{"decision":"allow"}`。 | works | 17 項基礎測試與 8 項對抗測試全數通過，巢狀路徑回傳 deny 並說明原因，扁平與非 skill 路徑回傳 allow。 | — |
| 3 | 以 `agy 1.6.4` 的 `transcript.jsonl` 格式（`name` 為 `read_file`、`args.Path` 指向 loom `SKILL.md`）呼叫 `loom-code/hooks/agy_adapter.py pre-invocation` 時，回傳的 `injectSteps` 使用 `{"systemMessage": {"systemMessage": "..."}}`（不含已棄用的 `ephemeralMessage`），且同一輪重複呼叫不會重複注入。 | works | 158 項 Python 測試全數通過，確認輸出格式改為 `systemMessage` 且不含 `ephemeralMessage`，同一輪不重複注入。 | — |
| 4 | 舊版 `agy 1.2.2` 的工具名稱（`view_file`、`write_to_file`、`replace_file_content`、`multi_replace_file_content`）與舊參數鍵（`AbsolutePath`、`TargetFile`）不再觸發上述兩個 hook。 | works | shell 與 pytest 測試皆確認舊工具名與舊參數鍵不再觸發阻擋或注入；自動化測試套件會在接受前再跑一次並阻擋失敗。 | — |
| 5 | `loom-code/hooks.json` 註冊 `Stop` hook；當主對話正常結束（`terminationReason` 為 `NO_TOOL_CALL`、`continuationActive` 為 `false`、非 subagent 且無未完成背景任務）且存在已授權自動發布但尚未完成交付的變更時，回傳 `{"decision": "continue", "reason": "..."}`；在已重入（`continuationActive: true`）、subagent（`rootConversationId != conversationId`）、背景任務未結束（`fullyIdle: false`）、非正常結束（如 `USER_CANCELED` / `ERROR`）或交付已完成／不適用時，回傳 `{}` 且不輸出 `agy` `Stop` 契約不接受的頂層鍵。 | works | 已確認設定檔註冊 `Stop` hook，且直接執行五種提早放行邊界條件與 158 項 pytest 測試皆通過。 | — |
| 6 | `loom-code/hooks/session-start` 與 `loom-code/skills/ship/references/delivery.md` 不再將 Antigravity 列為終止檢查未驗證的主機（仍保留 OpenCode 未驗證說明）。 | works | 直接檢視兩份檔案內容，皆只保留 OpenCode 終止檢查未驗證的說明，不再列出 Antigravity。 | — |

## 對你既有的資料做了什麼

Nothing — it only updated hook configuration, adapter scripts, documentation wording, and tests. No existing user data files were read or modified.

## 我替你做的決定

- **Stop 轉接層位置** — 在既有的 `agy_adapter.py` 內將 `agy` 的 `Stop` 轉接到既有 `codex` 模式的交付檢查，沒有在 `publish.py` 新增 `--host agy`，因為協定轉換集中在一處較容易維護。日後要拆出獨立 host 參數只需小幅重構。
- **版號調整** — `loom-code` 升為 minor `3.135.0`（新增 `Stop` hook 與說明變更），`loom-workflow` 升為 patch `5.48.2`。

## 你要求我跳過的步驟

Nothing — no step was skipped.

## 我還不確定你想要什麼

Nothing.
