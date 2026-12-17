# Herdr host permission investigation

Observed on 2026-12-17. This is a read-only investigation, not a claim that
Herdr was executed through every host. No host settings were changed.

## Codex: reproduced and recovered

In this Codex session, `herdr workspace list` returned exit 1 with
`PermissionDenied` / `Operation not permitted`. The identical command using
`exec_command` with `sandbox_permissions: "require_escalated"` returned exit 0
and the workspace list. Subsequent scoped reads of workspace `wA`, pane
`wA:p4`, and its exact saved Codex session also succeeded outside the sandbox.
This establishes an effective recovery here; the error alone does not identify
which OS restriction caused it. The existing skill instead requires stopping
and suggests enabling sandbox networking, which was unnecessary in this run.

## Claude Code: potential restriction, not reproduced in Claude

Local executable version: 2.1.348. The user-level settings file has
`sandbox.enabled: false`; project, managed, and session overrides were not
resolved, so this is not the effective configuration of every Claude session.

The official [sandbox overview](https://code.claude.com/docs/en/sandboxing)
explains that shell commands can be restricted and that an agent can request
an unsandboxed retry after failure. Permission mode decides whether that needs
a prompt or automatic approval. The [sandbox reference](https://code.claude.com/docs/en/sandbox-reference)
also documents refusal under `dontAsk` and managed restrictions on unsandboxed
commands. Therefore Herdr access can plausibly be blocked when sandboxing is
enabled, even though this user's global setting disables it. Use the live
Bash tool's documented per-command unsandboxed request when available; never
assume Codex's parameter names apply. No Claude agent was launched for this
investigation, and no Claude-to-Herdr failure or recovery was reproduced.

The official [settings reference](https://code.claude.com/docs/en/settings-reference#sandbox-network-allowunixsockets)
also states that macOS sandboxing blocks Unix sockets by default unless
allowed, strengthening the potential local Herdr risk. Its
[unsandboxed-command setting](https://code.claude.com/docs/en/settings-reference#sandbox-allowunsandboxedcommands)
documents the per-command `dangerouslyDisableSandbox` request and that policy
can disable it; consult the live tool schema rather than assuming availability.

## OpenCode: permission gate differs from OS containment

Local executable version: v2.5.1. `opencode --version` itself failed in the
outer Codex sandbox because OpenCode could not write its own log; the same
version command succeeded after Codex granted execution outside that sandbox.
This is an outer-host restriction, not evidence that OpenCode sandboxes Herdr.

The official [V2 permissions reference](https://opencode.ai/docs/permissions/)
states that shell commands run with the host user's filesystem, process, and
network authority. Permission rules can still ask or deny; external-directory
checks can also apply, including for saved session files outside the project.
V2 uses `permissions` / `shell`; V1 uses `permission` / `bash`. The inspected
user config still contains a V1-shaped `permission.external_directory` setting;
its effective interpretation in the installed V2 session was not established.
Do not rewrite it or infer a grant from its presence. Use the running host's
native permission flow. No verified OpenCode per-command OS-sandbox escape
parameter was found, so the skill must not invent one. A launcher/container
restriction must be resolved by that outer host. No OpenCode agent was launched
and no OpenCode-to-Herdr execution was reproduced.

## Antigravity CLI: potential restriction, not reproduced in agy

Local executable version: 1.5.32. The inspected user settings file omits
`agentMode`, `enableTerminalSandbox`, and `toolPermission`; absence does not
establish an effective mode.

The CLI section of the official [terminal sandbox reference](https://antigravity.google/docs/sandbox/#antigravity-cli)
documents OS isolation, restricted host resources and socket connections on
macOS, and agent-requested retries outside the sandbox. Auto mode evaluates
those requests; other modes may prompt. The [permissions reference](https://antigravity.google/docs/permissions/?tab=cli)
distinguishes ordinary `command` rules from enterprise/business-only
`unsandboxed` rules. Therefore local Herdr access is potentially affected.
The exact live `run_command` request schema was not obtained: consult it in
the running host and report unavailable escalation rather than inventing a
field or changing global rules. No agy agent was launched, and no agy-to-Herdr
failure or recovery was reproduced.

## Decision

Agent-decided: fix the existing Codex stop instruction in place, with bounded
native permission recovery and concise host-specific notes. Keep investigation
details here rather than copying settings examples into the runtime skill.
Permission denial is terminal for that request, and ambiguous mutation failure
requires read-only state inspection before a retry. No global network grant,
permission bypass flag, persistent allowlist change, or blind mutation replay
is needed.
