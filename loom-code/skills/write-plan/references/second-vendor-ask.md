# `second-vendor: ask`

`ask` is a standing choice that puts one cross-model review question to the
user on each change that lacks a qualifying direct user request. Skip the per-change question when a direct user request names an outside coding agent and an unambiguous active review target.
Skip it, and write the [selection record](second-vendor-record.md), only when that
request covers the change's code review; one for the plan alone does neither.
After a covering request or an accepted answer below, reviews run
without a second question; the `loom-code:external-review` disclosure is a notice.
For a direct request, do not add a question to `## Questions asked`. If provider or target
is ambiguous, or material scope expands beyond the active task, ask for the
missing choice. A suggestion alone does not authorize review, so under `ask`
ask one per-change question. The answer never rewrites the KICKOFF line. Check
local executable availability first, but defer model discovery and execution
until authorization.

With a runnable candidate or an unverified `agy`, prefer the current host's
native question tool.
Claude Code uses `AskUserQuestion` when it is available in the current agent;
the authoritative tool reference names that tool and owns its live schema
([Claude Code tools reference](https://code.claude.com/docs/en/tools-reference)).
Codex uses `request_user_input` only when the host exposes it in the active
mode; its live tool schema owns the valid question shape and availability, and
the official implementation enforces both mode and root-thread availability
([Codex handler](https://github.com/openai/codex/blob/main/codex-rs/core/src/tools/handlers/request_user_input.rs)).
Ask whether to use the named candidate for an independent review by a different
model family; for unverified `agy`, say its model family will be checked after
they accept. Treat the two choice meanings as `decline this change` and
`use <tool>`, and render both choices in the user's current conversation
language. If the native interface requires one option to be recommended, mark
`decline this change` as recommended so extra quota use and repository-data
egress remain opt-in.

When a runnable executor exists but the native tool is unavailable, ask one
blocking plain-language Markdown question with the same two choices and no
fabricated recommendation. When no eligible or unverified executor is runnable,
state that no such review tool is currently available and continue without asking.

Add the question to the running list kept in step 3, so it lands in the
plan's `## Questions asked` section and the intent's decision record. That answer
names a CLI ([record it](second-vendor-record.md)) or declines cross-model review for this change.
