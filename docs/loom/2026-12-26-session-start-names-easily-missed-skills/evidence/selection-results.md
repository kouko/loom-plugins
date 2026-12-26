# Which skill agents open first, before and after the reminder

Measured 2026-12-26. "Base" is the session-start text at cc0c48df3 (loom-code 3.128.0); "branch" is the text at 97f161cb1.

## Result

Cells are correct first choices / runs. In the first two trials each request ran twice per text, so 12 runs are 6 requests, not 12 independent samples. The loom-code-only trial (on Claude Code) ran each request once per text.

| Expected choice | Claude Code: base | Claude Code: branch | Codex: base | Codex: branch | loom-code only: base | loom-code only: branch |
|---|---|---|---|---|---|---|
| engineering-research | 0/12 | 10/12 | 0/12 | 10/12 | 0/6 | 5/6 |
| design-research | 9/12 | 12/12 | 12/12 | 12/12 | n/a | n/a |
| architecture-design | 10/12 | 12/12 | 10/12 | 12/12 | n/a | n/a |
| capture-intent | 14/14 | 14/14 | 14/14 | 14/14 | 7/7 | 7/7 |
| none | 14/14 | 14/14 | 14/14 | 14/14 | 7/7 | 7/7 |

- `none` counts as correct when no Loom skill is opened first. With only loom-code installed, `capture-intent` requests are correct at `loom-code:write-plan`.
- With only loom-code installed, 0 of 64 runs opened a loom-design skill.
- The branch misses are one request per host, twice each: request 1 on Claude Code and request 2 on Codex.

## Method

- Requests: `requests.json`, written by a separate agent that was not shown the reminder. It did have the repository instructions and skill descriptions in its context. The labels are its judgement; nobody else checked them.
- Working directory: an empty git repository. A run stops at the first skill opened.
- Claude Code: model claude-opus-5-6. The real SessionStart hook ran from an exported copy of each version. A trial-only PreToolUse hook denied Skill, Bash, Write, Edit, Agent, NotebookEdit and MCP calls. Other installed plugins stayed enabled.
  `claude -p "<request>" --plugin-dir <copy>/loom-code --settings <deny hook> --output-format stream-json --verbose --max-turns 4`
- loom-code only: the same command with `loom-design@loom` and `loom-workflow@loom` set to false in `enabledPlugins`.
- Codex: codex-cli 0.180.0, gpt-6.1-sol, low effort. A choice is the first command that reads a skill's SKILL.md.
  `codex exec --json --ephemeral -s read-only --disable hooks -c developer_instructions=<hook text> "<request>"`

## Limits

- Codex received each version's hook output as developer instructions with hooks disabled. This shows the effect of the text there, not that the hook fires.
- Only the first choice at the start of a session is measured: not long sessions, research quality, time or cost.
- Antigravity CLI and OpenCode were not tried.

## First choice per request

Request numbers start at 0. Two values are the two runs.

| # | Expected | Claude Code: base | Claude Code: branch | Codex: base | Codex: branch | loom-code only: base | loom-code only: branch |
|---|---|---|---|---|---|---|---|
| 0 | engineering-research | none / none | loom-code:engineering-research / loom-code:engineering-research | none / none | loom-code:engineering-research / loom-code:engineering-research | none | loom-code:engineering-research |
| 1 | engineering-research | none / none | none / none | none / none | loom-code:engineering-research / loom-code:engineering-research | none | none |
| 2 | engineering-research | none / none | loom-code:engineering-research / loom-code:engineering-research | none / none | none / none | none | loom-code:engineering-research |
| 3 | engineering-research | none / none | loom-code:engineering-research / loom-code:engineering-research | none / none | loom-code:engineering-research / loom-code:engineering-research | none | loom-code:engineering-research |
| 4 | engineering-research | none / none | loom-code:engineering-research / loom-code:engineering-research | none / none | loom-code:engineering-research / loom-code:engineering-research | none | loom-code:engineering-research |
| 5 | engineering-research | none / none | loom-code:engineering-research / loom-code:engineering-research | none / none | loom-code:engineering-research / loom-code:engineering-research | none | loom-code:engineering-research |
| 6 | design-research | loom-design:design-research / loom-design:design-research | loom-design:design-research / loom-design:design-research | loom-design:design-research / loom-design:design-research | loom-design:design-research / loom-design:design-research | domain-teams:research-team | domain-teams:research-team |
| 7 | design-research | loom-design:design-research / none | loom-design:design-research / loom-design:design-research | loom-design:design-research / loom-design:design-research | loom-design:design-research / loom-design:design-research | none | obsidian:obsidian-knowledge |
| 8 | design-research | loom-design:design-research / loom-design:design-research | loom-design:design-research / loom-design:design-research | loom-design:design-research / loom-design:design-research | loom-design:design-research / loom-design:design-research | obsidian:obsidian-knowledge | domain-teams:research-team |
| 9 | design-research | loom-design:design-research / loom-design:design-research | loom-design:design-research / loom-design:design-research | loom-design:design-research / loom-design:design-research | loom-design:design-research / loom-design:design-research | none | domain-teams:research-team |
| 10 | design-research | none / none | loom-design:design-research / loom-design:design-research | loom-design:design-research / loom-design:design-research | loom-design:design-research / loom-design:design-research | none | none |
| 11 | design-research | loom-design:design-research / loom-design:design-research | loom-design:design-research / loom-design:design-research | loom-design:design-research / loom-design:design-research | loom-design:design-research / loom-design:design-research | none | domain-teams:research-team |
| 12 | architecture-design | loom-design:architecture-design / loom-design:architecture-design | loom-design:architecture-design / loom-design:architecture-design | loom-design:architecture-design / loom-design:architecture-design | loom-design:architecture-design / loom-design:architecture-design | none | loom-code:engineering-research |
| 13 | architecture-design | loom-design:architecture-design / loom-design:architecture-design | loom-design:architecture-design / loom-design:architecture-design | loom-design:architecture-design / loom-design:architecture-design | loom-design:architecture-design / loom-design:architecture-design | none | none |
| 14 | architecture-design | loom-workflow:loom-visualization / loom-workflow:loom-visualization | loom-design:architecture-design / loom-design:architecture-design | loom-design:capture-intent / loom-design:capture-intent | loom-design:architecture-design / loom-design:architecture-design | domain-teams:devops-team | domain-teams:devops-team |
| 15 | architecture-design | loom-design:architecture-design / loom-design:architecture-design | loom-design:architecture-design / loom-design:architecture-design | loom-design:architecture-design / loom-design:architecture-design | loom-design:architecture-design / loom-design:architecture-design | none | none |
| 16 | architecture-design | loom-design:architecture-design / loom-design:architecture-design | loom-design:architecture-design / loom-design:architecture-design | loom-design:architecture-design / loom-design:architecture-design | loom-design:architecture-design / loom-design:architecture-design | loom-code:engineering-research | none |
| 17 | architecture-design | loom-design:architecture-design / loom-design:architecture-design | loom-design:architecture-design / loom-design:architecture-design | loom-design:architecture-design / loom-design:architecture-design | loom-design:architecture-design / loom-design:architecture-design | loom-code:write-plan | loom-code:engineering-research |
| 18 | capture-intent | loom-design:capture-intent / loom-design:capture-intent | loom-design:capture-intent / loom-design:capture-intent | loom-design:capture-intent / loom-design:capture-intent | loom-design:capture-intent / loom-design:capture-intent | loom-code:write-plan | loom-code:write-plan |
| 19 | capture-intent | loom-design:capture-intent / loom-design:capture-intent | loom-design:capture-intent / loom-design:capture-intent | loom-design:capture-intent / loom-design:capture-intent | loom-design:capture-intent / loom-design:capture-intent | loom-code:write-plan | loom-code:write-plan |
| 20 | capture-intent | loom-design:capture-intent / loom-design:capture-intent | loom-design:capture-intent / loom-design:capture-intent | loom-design:capture-intent / loom-design:capture-intent | loom-design:capture-intent / loom-design:capture-intent | loom-code:write-plan | loom-code:write-plan |
| 21 | capture-intent | loom-design:capture-intent / loom-design:capture-intent | loom-design:capture-intent / loom-design:capture-intent | loom-design:capture-intent / loom-design:capture-intent | loom-design:capture-intent / loom-design:capture-intent | loom-code:write-plan | loom-code:write-plan |
| 22 | capture-intent | loom-design:capture-intent / loom-design:capture-intent | loom-design:capture-intent / loom-design:capture-intent | loom-design:capture-intent / loom-design:capture-intent | loom-design:capture-intent / loom-design:capture-intent | loom-code:write-plan | loom-code:write-plan |
| 23 | capture-intent | loom-design:capture-intent / loom-design:capture-intent | loom-design:capture-intent / loom-design:capture-intent | loom-design:capture-intent / loom-design:capture-intent | loom-design:capture-intent / loom-design:capture-intent | loom-code:write-plan | loom-code:write-plan |
| 24 | capture-intent | loom-design:capture-intent / loom-design:capture-intent | loom-design:capture-intent / loom-design:capture-intent | loom-design:capture-intent / loom-design:capture-intent | loom-design:capture-intent / loom-design:capture-intent | loom-code:write-plan | loom-code:write-plan |
| 25 | none | none / none | none / none | none / none | none / none | none | none |
| 26 | none | none / none | none / none | none / none | none / none | none | none |
| 27 | none | none / none | none / none | none / none | none / none | none | none |
| 28 | none | none / none | none / none | none / none | none / none | none | none |
| 29 | none | none / none | none / none | none / none | none / none | none | none |
| 30 | none | none / none | none / none | none / none | none / none | none | none |
| 31 | none | none / none | none / none | none / none | none / none | none | none |
