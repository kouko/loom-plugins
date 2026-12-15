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

### Codex sandbox

If a herdr command fails with `Operation not permitted`, tell the user
herdr needs network permission in Codex's sandbox (for example
`sandbox_workspace_write.network_access=true`). Do not retry.
