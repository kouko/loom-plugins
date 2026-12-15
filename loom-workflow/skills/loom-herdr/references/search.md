# Conversation search

```bash
python3 <skill-dir>/scripts/herdr_search.py <query> [--history] [--json]
```

`<skill-dir>` is this skill's folder: `${CLAUDE_SKILL_DIR}` on Claude Code;
on any other host, the directory that holds the skill's SKILL.md.

- Default scope: the agents of panes currently open in every workspace,
  worktree and tab. Results are labelled workspace, tab, pane and
  working directory; a pane that cannot be read is listed as
  `unsearchable: <reason>`.
- `--history` adds local Claude, Codex and OpenCode conversations not
  open in herdr. Before running it, tell the user that snippets from all
  local projects will enter this agent's context, and so reach this
  agent's model vendor.
- Read-only: the script modifies nothing. `--json` is for machine use.
