---
name: loom-herdr
description: |
  Operate herdr panes, tabs, agents and conversations using the installed herdr instructions and scoped extensions. Select only when the user explicitly names herdr; do not select for background, parallel or delegated work that never mentions herdr.
user-invocable: true
---

# loom-herdr

One skill for herdr: the installed herdr supplies its own instructions at
run time, and this skill adds only what those instructions lack.

## 1. Check you are inside herdr

```bash
test "${HERDR_ENV:-}" = 1
```

If the check fails, tell the user you are not running inside herdr and
stop. Run no herdr control command.

## 2. Load the official instructions

```bash
herdr --skill
```

Read the whole output and follow it as part of this skill; it is the
authority for herdr commands and outranks anything below on syntax.
IF `herdr --skill` exits non-zero or prints nothing, THEN run
`herdr --version`, report that version and the failure to the user, and
stop without guessing commands.

## 3. Extensions

After loading the official instructions, read and follow the procedure
for the requested operation. Each applies only to its own operation.
For other requests, use the official instructions.

| Request | Instructions |
|---|---|
| Inspect a selected tab | [Procedure](references/inspect.md) |
| Search for a keyword | [Procedure](references/search.md) |
| Lead a multi-turn conversation | [Procedure](references/conversation.md) |

### Host permission recovery

For a Codex herdr command blocked by the sandbox with `Operation not
permitted`, use the host's native approval flow when the live tool supports
it and policy permits requesting escalation (an approval policy of `never`
disables this path).
Request one retry of the original operation with
`sandbox_permissions: "require_escalated"` and a concrete justification.
Stop after an already-escalated failure or a failed retry.
Preserve the original user-authorized scope and the `HERDR_ENV` guard.
Report explicit denial, unavailable escalation, or retry failure as the blocker.
Inspect current state through authorized read-only operations after an
ambiguous mutation failure before considering replay; retry only when that
inspection establishes the mutation was unapplied.
Keep global settings unchanged; per-command recovery is the default.
Permanent network access and restarting Codex are not prerequisites.
The error alone does not establish a network restriction.

Consult the live tool schema for Claude Code's Bash or Antigravity CLI's
run_command native unsandboxed request, subject to effective host policy.
Their documented recovery paths are described in the official
[Claude sandbox reference](https://code.claude.com/docs/en/sandbox-reference)
and [Antigravity CLI sandbox reference](https://antigravity.google/docs/sandbox/#antigravity-cli).
Use OpenCode's native permission flow for command and external-directory
access, following its running version's
[permissions reference](https://opencode.ai/docs/permissions/).
An outer launcher or container restriction requires that outer host's
approval mechanism; OpenCode permission approval does not lift OS containment.
Never invent an escape parameter or change persistent permission rules.
Apply the same scope, denial, bounded-retry and mutation-state safeguards
to these hosts.
Treat Claude Code, OpenCode and Antigravity recovery as unverified in live
Herdr execution here; their exact live request schemas and effective settings
must be checked in the running host.
