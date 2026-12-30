# Align Antigravity CLI 1.6.4 hook specs and Stop delivery check — spec
intent: 2026-12-29-update-agy-hook-tool-names@c21014fff56e0e6f163976daa34b34930322aa2e
pre-build-review: not-required — internal agy hook matchers, adapter payload formats, and Stop hook wiring only; no user-facing interface, security boundary expansion, or irreversible data

## Requirements
REQ-1 — agy 1.6.4 skill-folder matcher
  WHEN `loom-workflow/hooks.json` registers the `PreToolUse` skill-folder hook, it shall match only `write_file|edit_file`, with no legacy `write_to_file`, `replace_file_content`, or `multi_replace_file_content` entries. → Acceptance #1
REQ-2 — agy 1.6.4 skill-folder path check
  WHEN `loom-workflow/scripts/agy-validate-skill-folder.sh` receives a `write_file` or `edit_file` payload carrying `toolCall.args.Path`, it shall emit `{"decision":"deny",...}` for a nested skill subdirectory write and `{"decision":"allow"}` for a flat or non-skill write. → Acceptance #2
REQ-3 — agy 1.6.4 language anchor and systemMessage
  WHEN `loom-code/hooks/agy_adapter.py pre-invocation` sees a current-turn `transcript.jsonl` `read_file` call whose `args.Path` targets a loom `SKILL.md`, it shall emit `injectSteps` using `{"systemMessage": {"systemMessage": "..."}}` (never `ephemeralMessage`) and shall not repeat injection within the same turn. → Acceptance #3
REQ-4 — Removal of legacy agy 1.2.2 names
  WHEN either hook receives legacy `agy 1.2.2` tool names (`view_file`, `write_to_file`, `replace_file_content`, `multi_replace_file_content`) or legacy path keys (`AbsolutePath`, `TargetFile`), it shall not trigger the flat-folder denial or language-anchor injection. → Acceptance #4
REQ-5 — agy Stop hook delivery check
  WHEN `loom-code/hooks.json` invokes the `Stop` hook on a normal top-level completion (`terminationReason == "NO_TOOL_CALL"`, `continuationActive` is not `true`, not a subagent, and `fullyIdle` is not `false`) with an auto-publication-authorized incomplete delivery, it shall emit `{"decision": "continue", "reason": "..."}`; otherwise it shall emit `{}` with no invalid top-level keys. → Acceptance #5
REQ-6 — Termination enforcement guidance update
  WHEN `loom-code/hooks/session-start` and `loom-code/skills/ship/references/delivery.md` describe hosts without verified termination enforcement, they shall list OpenCode only and no longer list Antigravity. → Acceptance #6

## Design decision
- user-decided: Support only `agy 1.6.4` tool and argument names (`read_file`/`write_file`/`edit_file` + `Path`) and remove `agy 1.2.2` legacy names (`view_file`/`write_to_file`/`replace_file_content`/`multi_replace_file_content`, `AbsolutePath`/`TargetFile`).
- user-decided: Migrate `PreInvocation` `injectSteps` from deprecated `ephemeralMessage` to `{"systemMessage": {"systemMessage": "..."}}` and wire an `agy` `Stop` hook.
- agent-decided: Implement `stop_gate()` in `loom-code/hooks/agy_adapter.py` translating agy `Stop` payloads to `loom-python --ready delivery --hook --host codex` instead of adding `--host agy` to `publish.py`. Emit `{}` when `terminationReason != "NO_TOOL_CALL"`, `continuationActive is True`, `fullyIdle is False`, or subagent (`rootConversationId` present and `!= conversationId`). Translate `{"decision": "block", "reason": ...}` to `{"decision": "continue", "reason": ...}`; emit `{}` on `systemMessage`-only / unconfirmed / errors so stdout strictly matches agy protojson (`decision`, `reason`).
- agent-decided: Bump `loom-code` minor (`3.134.3` -> `3.135.0`, adds Stop hook and updates `session-start`/`delivery.md` guidance) and `loom-workflow` patch (`5.48.1` -> `5.48.2`).

## Alternatives considered
- Keeping legacy `agy 1.2.2` tool/arg names alongside `1.6.4`: declined by user to avoid maintaining two naming sets.
- Adding `--host agy` directly in `loom-code/scripts/loom_checker/command_handlers/publish.py`: rejected because `agy_adapter.py` already owns all agy protocol translation.
- Skipping the `Stop` hook: declined by user in favor of automatic delivery enforcement on `agy 1.6.4`.

## Current state evidence
- Forward: `loom-workflow/hooks.json` matches `write_to_file|replace_file_content|multi_replace_file_content`; `loom-workflow/scripts/agy-validate-skill-folder.sh` reads `TargetFile`/`AbsolutePath`/`FilePath`/`file_path`/`path`.
- Reverse: `loom-code/hooks/agy_adapter.py` `_reads_loom_skill()` matches `view_file` and `AbsolutePath`; `pre_invocation()` emits `ephemeralMessage`.
- Error: `loom-code/hooks.json` has only `PreToolUse` (`run_command`) and `PreInvocation`, with no `Stop` entry.
- Data: `loom-code/scripts/loom_checker/command_handlers/publish.py` `_delivery_stop()` accepts `--host claude|codex` and emits `{"decision":"block","reason":...}` for `codex`.
- Boundary: `loom-code/hooks/session-start` and `loom-code/skills/ship/references/delivery.md` still state OpenCode and Antigravity have unverified termination enforcement.

## UI flows
N/A
