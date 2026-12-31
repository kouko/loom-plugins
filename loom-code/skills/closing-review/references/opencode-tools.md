# OpenCode tools and dispatch

Advisory, for OpenCode v2 only, observed on 2.0.18. For anything unlisted, read
the live tool schema; never assume.

## Plugin root

OpenCode never substitutes `CLAUDE_PLUGIN_ROOT`. `<loom-code>` is two levels
above the station's `SKILL.md`; the `skill` tool's output states "Base directory
for this skill".

## Tool map

| Claude Code | OpenCode |
|---|---|
| `Agent` | `subagent`; resume with `sessionID` |
| `Skill` | `skill` with `id: "<plugin>:<skill>"` |
| `Bash` | `shell` |
| `Write`, `Edit` | `write`, `edit`, each with `path` |
| (none) | `patch`: multi-file change |

## Dispatch

Pass the role as `agent`, the only agent-type argument: `loom-code:implementer`,
`loom-code:reviewer`, `loom-code:adversary` or `loom-code:acceptance-tester`.
Make one `subagent` call per reviewer identity; never reuse a reply as another
reviewer's verdict. Resume only for the same role and task.

There is no effort parameter: omit both overrides and record
`host-default/unverified`. Never set a model alone.
