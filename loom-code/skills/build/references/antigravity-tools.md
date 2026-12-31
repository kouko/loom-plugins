# Antigravity CLI (`agy`) tools and dispatch

Advisory, for agy only, observed on 1.2.2.

**Unverified**; follow the station's fail-closed or fallback rule instead of
assuming:

- argument names of `ask_question`, `grep_search`, `find_by_name` and
  `list_dir`; read the live tool schema
- `Workspace` value meanings
- whether items in one `Subagents` array run concurrently
- effort inheritance

## Plugin root

agy substitutes no variables in skill text. `<loom-code>` is two levels above a
station's `SKILL.md`: `~/.gemini/config/plugins/loom-code/` after
`agy plugin install`.

## Tool map

| Claude Code | Antigravity CLI |
|---|---|
| `Agent` | `invoke_subagent` |
| `AskUserQuestion` | `ask_question` |
| `Bash` | `run_command`: `CommandLine`, `Cwd` |
| `Read` | `view_file`: `AbsolutePath` |
| `Write` | `write_to_file`: `TargetFile` (absolute), `CodeContent`, `Overwrite` |
| `Edit` | `replace_file_content`: `TargetFile`, `TargetContent`, `ReplacementContent` |
| `Grep`, `Glob` | `grep_search`, `find_by_name`, `list_dir` |
| `Skill` | `view_file` on the skill's absolute `SKILL.md` path |

## Dispatch

Never use agy's plugin agents named after loom roles as a `TypeName`: they have
no tools. Dispatch every role to the built-in `self`, which has working tools
and does not see the parent conversation.

Each item of `invoke_subagent`'s `Subagents` array carries:

- `TypeName: "self"` (required).
- `Role` (required): `implementer`, `reviewer`, `adversary` or `acceptance-tester`.
- `Prompt` (required): first, an instruction to read and follow
  `<loom-code>/agents/<role>.md` (absolute path); then the station's dispatch
  packet, as that contract's input section defines.
- `Model` (optional): `inherit`, `flash_lite`, `flash` or `pro`. With no effort
  parameter, omit both overrides: leave `Model` unset or `inherit`, never set it
  alone, and record `host-default/unverified`.
- `Workspace` (optional): `inherit`, `branch` or `share`.

Make a separate invocation per reviewer identity, implementer task, adversary
and acceptance tester, and wait for its background reply. Never reuse a reply
as another reviewer's verdict.
