# 對齊 Antigravity CLI 1.6.4 的 hook 規格與 Stop 交付檢查
originator: kouko
kind: engineering
needs-design: no — updates internal agy hook matchers, adapter payloads, and Stop hook wiring to agy 1.6.4; no user-facing command, screen, or file format changes
status: confirmed 2026-12-29
intent_confirmed_sha: c21014fff56e0e6f163976daa34b34930322aa2e
publication: automatic — authorized 2026-12-29 by kouko

## Problem
在 `agy 1.6.4` 上使用 loom 時，三處 hook 行為與最新規格脫節：

1. `loom-workflow` 的 skill 資料夾扁平檢查（`PreToolUse`）仍比對舊版 `agy 1.2.2` 的 `write_to_file` / `replace_file_content` / `multi_replace_file_content` 與 `TargetFile` / `AbsolutePath` / `FilePath` / `file_path` / `path`，但 `agy 1.6.4` 使用 `write_file` / `edit_file` 與 `Path`，導致寫入巢狀 skill 子目錄時靜默失效、不會阻擋。
2. `loom-code` 的 `language-anchor`（`PreInvocation`）仍比對 `view_file` 與 `AbsolutePath`，但 `agy 1.6.4` 在 `transcript.jsonl` 記錄的是 `read_file` 與 `Path`，導致讀完 loom `SKILL.md` 後不會注入語言錨點；且 `agy_adapter.py` 的 `PreInvocation` 輸出仍使用已被 `agy 1.6.4` 標記為棄用的 `ephemeralMessage`。
3. `loom-code` 尚未在 `agy` 上接入 `Stop` hook（仍標記 Antigravity 的終止檢查未驗證），因此代理人尚未完成交付檢查就結束回合時無法像 Claude Code／Codex 一樣自動攔截。

目前只能靠事後執行測試套件、人工注意回覆語言，以及手動執行 `loom-python --ready delivery --json` 補救。

## Proposed outcome
將 `loom-workflow` 與 `loom-code` 的 `agy` hook 全部對齊 `agy 1.6.4` 官方規格，並移除舊版 `agy 1.2.2` 工具名與棄用格式（依使用者選擇只支援新版 `agy 1.6.4`）：

1. `loom-workflow/hooks.json` 的 `PreToolUse` matcher 改為 `write_file|edit_file`；`loom-workflow/scripts/agy-validate-skill-folder.sh` 只從 `toolCall.args.Path` 讀取路徑，命中巢狀 skill 子目錄時回傳 `deny`，否則回傳 `allow`。
2. `loom-code/hooks/agy_adapter.py` 的 `_reads_loom_skill()` 改為只比對 `name == "read_file"` 與 `args["Path"]`；`PreInvocation` 改用官方未棄用的 `{"systemMessage": {"systemMessage": "..."}}` 輸出 `injectSteps`。
3. `loom-code/hooks.json` 新增 `Stop` hook，經由 `loom-code/hooks/agy_adapter.py` 轉接既有 `delivery --hook` 檢查：在主對話正常結束（`terminationReason == "NO_TOOL_CALL"`、非 subagent、非 `continuationActive`、且 `fullyIdle` 不為 `false`）時檢查交付狀態；若已授權自動發布且交付未完成則回傳 `{"decision": "continue", "reason": "..."}` 阻止停止，其餘情況回傳 `{}` 放行；並將 `loom-code/hooks/session-start` 與 `loom-code/skills/ship/references/delivery.md` 改為只標記 OpenCode 的終止檢查未驗證。

| Hook | 條件 | 結果 |
|---|---|---|
| `loom-workflow` `PreToolUse`（skill 資料夾扁平檢查） | 工具名為 `write_file` 或 `edit_file`，且 `toolCall.args.Path` 指向某個 skill 的巢狀子目錄 | 回傳 `{"decision":"deny",...}` 阻擋寫入 |
| `loom-workflow` `PreToolUse`（skill 資料夾扁平檢查） | 工具名為 `write_file` 或 `edit_file`，且 `toolCall.args.Path` 為合法扁平路徑、非 skill 路徑或缺少 `Path` | 回傳 `{"decision":"allow"}` 放行 |
| `loom-workflow` `PreToolUse`（skill 資料夾扁平檢查） | 舊版工具名（`write_to_file`、`replace_file_content`、`multi_replace_file_content`）或舊參數鍵（`TargetFile`、`AbsolutePath` 等） | 不再觸發阻擋 |
| `loom-code` `PreInvocation`（`language-anchor`） | 本輪 `transcript.jsonl` 有 `name == "read_file"` 且 `args.Path` 指向 loom `SKILL.md`，且該次讀取尚未注入 | 以 `{"systemMessage": {"systemMessage": "..."}}` 注入語言錨點 |
| `loom-code` `PreInvocation`（`language-anchor`） | 本輪已針對該次讀取注入過錨點，或未讀取 loom `SKILL.md` | 不注入（回傳空物件或僅含其他應注入訊息） |
| `loom-code` `PreInvocation`（`language-anchor`） | 舊版工具名 `view_file` 或舊參數鍵 `AbsolutePath` | 不再觸發注入 |
| `loom-code` `Stop`（交付檢查） | 主對話正常結束（`NO_TOOL_CALL`、`continuationActive: false`、非 subagent、`fullyIdle` 不為 `false`），且有已授權自動發布但未完成的交付 | 回傳 `{"decision": "continue", "reason": "..."}` 要求繼續完成交付 |
| `loom-code` `Stop`（交付檢查） | 已重入（`continuationActive: true`）、subagent、背景任務未結束（`fullyIdle: false`）、非正常結束（如 `USER_CANCELED` / `ERROR`）或交付已完成／不適用 | 回傳 `{}` 放行停止，不輸出不合契約的頂層鍵 |

預計的檔案清單（依 `58cb40918` 的現況推估）：

| 動作 | 檔案 | 用途 | 這次的內容 |
|---|---|---|---|
| 新增 | `docs/loom/intent/2026-12-29-update-agy-hook-tool-names.md` 與 `docs/loom/2026-12-29-update-agy-hook-tool-names/` | 變更紀錄 | intent、plan、reviews、attestation 等流程產物 |
| 修改 | `loom-workflow/hooks.json`、`loom-workflow/scripts/agy-validate-skill-folder.sh`、`loom-code/hooks.json`、`loom-code/hooks/agy_adapter.py`、`loom-code/hooks/session-start`、`loom-code/skills/ship/references/delivery.md` | agy hook 設定、adapter 與說明 | 更新工具名／參數名、`ephemeralMessage` → `systemMessage`、接入 `Stop` hook 並更新說明文字 |
| 修改 | `loom-workflow/tests/test-agy-validate-skill-folder.sh`、`loom-workflow/tests/test-adversarial-agy-skill-folder.sh`、`loom-code/tests/test_agy_adapter.py`、`loom-code/tests/test_adversarial_agy_adapter.py`、`loom-code/tests/test_adversarial_agy_anchor_turns.py`、`loom-code/tests/test_hooks_json.py`、`loom-code/tests/test_opencode_loader.py` | agy hook 測試 | 更新為新版 `agy 1.6.4` payload、斷言與 `Stop` hook 測試 |
| 修改 | `loom-code` 與 `loom-workflow` 的 `.claude-plugin/plugin.json`、衍生 manifest、`CHANGELOG.md`、各語言 `README*.md`、根目錄 `README.md` 與版號 pin tests | 版號 | 依 `AGENTS.md` 同步升版（`loom-code` 是否升 minor 或 patch 於規劃時確認） |
| 刪除 | 無 | — | 不刪除檔案 |

還無法判斷：`loom-code/scripts/loom_checker/command_handlers/publish.py` 是否需要新增 `--host agy` 或由 `agy_adapter.py` 直接轉換 `--host codex` 的輸出，將於規劃時決定。

## Acceptance
1. `loom-workflow/hooks.json` 的 `PreToolUse` matcher 只比對 `write_file|edit_file`，不再包含 `write_to_file`、`replace_file_content` 或 `multi_replace_file_content`。
2. 以 `agy 1.6.4` 的 `write_file` 或 `edit_file` payload（路徑在 `toolCall.args.Path`）呼叫 `loom-workflow/scripts/agy-validate-skill-folder.sh` 時，寫入 skill 巢狀子目錄會回傳 `{"decision":"deny",...}`，寫入合法扁平路徑會回傳 `{"decision":"allow"}`。
3. 以 `agy 1.6.4` 的 `transcript.jsonl` 格式（`name` 為 `read_file`、`args.Path` 指向 loom `SKILL.md`）呼叫 `loom-code/hooks/agy_adapter.py pre-invocation` 時，回傳的 `injectSteps` 使用 `{"systemMessage": {"systemMessage": "..."}}`（不含已棄用的 `ephemeralMessage`），且同一輪重複呼叫不會重複注入。
4. 舊版 `agy 1.2.2` 的工具名稱（`view_file`、`write_to_file`、`replace_file_content`、`multi_replace_file_content`）與舊參數鍵（`AbsolutePath`、`TargetFile`）不再觸發上述兩個 hook。
5. `loom-code/hooks.json` 註冊 `Stop` hook；當主對話正常結束（`terminationReason` 為 `NO_TOOL_CALL`、`continuationActive` 為 `false`、非 subagent 且無未完成背景任務）且存在已授權自動發布但尚未完成交付的變更時，回傳 `{"decision": "continue", "reason": "..."}`；在已重入（`continuationActive: true`）、subagent（`rootConversationId != conversationId`）、背景任務未結束（`fullyIdle: false`）、非正常結束（如 `USER_CANCELED` / `ERROR`）或交付已完成／不適用時，回傳 `{}` 且不輸出 `agy` `Stop` 契約不接受的頂層鍵。
6. `loom-code/hooks/session-start` 與 `loom-code/skills/ship/references/delivery.md` 不再將 Antigravity 列為終止檢查未驗證的主機（仍保留 OpenCode 未驗證說明）。

## Constraints
- `loom-code` 的 `PreToolUse`（`run_command` / `CommandLine`）與 `PreInvocation` 的 session-start 注入（含壓縮後重注）維持正常運作。
- 所有 `agy` hook 的 `stdout` 必須嚴格符合 `agy 1.6.4` protojson 契約（不可輸出未定義頂層鍵導致 fail-open 錯誤）。
- `loom-code` 與 `loom-workflow` 的版號、CHANGELOG、衍生 manifest 與 README 須依 `AGENTS.md` 同步更新。

## Out of scope
- 更新 `loom-code/skills/{build,closing-review,write-plan}/references/antigravity-tools.md` 的過時參考文字。
- 保留舊版 `agy 1.2.2` 工具名稱與參數名稱的向下相容。
- 將 session-start 從 `PreInvocation` 改移至 `SessionStart` hook（因壓縮後重注仍需依賴 `PreInvocation`）。
- 處理非 loom plugin（如 `obsidian`）的 hook 錯誤。

## Open questions
- none
