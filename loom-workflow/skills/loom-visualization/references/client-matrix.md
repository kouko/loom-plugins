# Client capability matrix

Verified: 2026-09-14

Which presentation form each client can display; `SKILL.md` Step 3 says which
one to send. A cell nobody has confirmed is marked `unverified` and is treated
as "does not render". That rule applies to the Mermaid column only: GFM
markdown tables are the default form in every client.

| Client | Detection signal | GFM table | Mermaid | Form in a chat reply | Sources |
|---|---|---|---|---|---|
| Claude Code CLI / JetBrains | `CLAUDECODE=1`, `CLAUDE_CODE_ENTRYPOINT=cli` | unverified | no (source shown raw) | markdown table | https://code.claude.com/docs/en/env-vars, https://github.com/anthropics/claude-code/issues/14375 |
| Claude Code VS Code | `CLAUDECODE=1`, `CLAUDE_CODE_ENTRYPOINT` names the IDE extension | unverified | no (source shown raw) | markdown table | https://code.claude.com/docs/en/env-vars, https://github.com/anthropics/claude-code/issues/20529 |
| Claude Desktop Code tab | `CLAUDECODE=1` | unverified | no (source shown raw) | markdown table | https://code.claude.com/docs/en/env-vars, https://github.com/anthropics/claude-code/issues/52517 |
| claude.ai / Claude Desktop chat | no shell; host identity only | yes | yes (reported to render) | markdown table; Mermaid also allowed | https://github.com/anthropics/claude-code/issues/52517 |
| Codex CLI | `CODEX_THREAD_ID`, `CODEX_SANDBOX` or `CODEX_CI` | yes | unverified | markdown table | https://github.com/openai/codex/blob/main/codex-rs/core/src/spawn.rs, https://github.com/openai/codex/pull/24489 |
| Codex app / IDE | `CODEX_THREAD_ID`, `CODEX_SANDBOX` or `CODEX_CI` (reported as `codex`; app vs CLI not distinguished) | unverified | unverified (user report of rendering, not confirmed) | markdown table | https://github.com/openai/codex/blob/main/codex-rs/core/src/spawn.rs, https://github.com/openai/codex/issues/7004 |
| Antigravity IDE | unverified | unverified | no (reported broken) | markdown table | https://discuss.ai.google.dev/t/failed-to-render-mermaid-diagram-invalid-mermaid-header/169531 |
| Antigravity CLI (`agy`) | unverified | unverified | no (rendered as ASCII) | markdown table | https://antigravity.google/docs/cli/artifacts/ |
| Gemini CLI (legacy) | `GEMINI_CLI=1` | unverified | unverified | markdown table | https://geminicli.com/docs/tools/shell/ |
| unknown | none of the above | unverified | unverified | markdown table | — |
