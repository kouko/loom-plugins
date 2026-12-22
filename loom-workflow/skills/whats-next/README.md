# What next

[Loom](https://github.com/kouko/loom-plugins/blob/main/README.md) / [loom-workflow](../../README.md) / whats-next

**English** | [日本語](README.ja.md) | [繁體中文](README.zh-TW.md)

Recommend one concrete next action for the current goal, with evidence,
the expected result, and alternatives only when they change the choice.
Ask naturally: “What should we work on next?” or invoke
`loom-workflow:whats-next` using your host's skill interface.

The agent may reconsider direction after a blocker or material new evidence,
or before ending with advice while authorized feasible work remains. It starts
the selected authorized action in the same turn through the existing workflow.
A viable approved plan continues without repeated advice interruptions.
Before claiming work complete outside a Loom change, it runs a minimum check
for the artifact type (code, document or report, config or infrastructure,
data or analysis, prompt, skill or rule text) and reports which checks ran
and which were skipped or downgraded. For work that is part of an active Loom
change, the station's own verification decides completion.
Completed goals may need no further work. Advice preserves existing permissions;
new scope and required consent stay with the action's original workflow.
An explicit advice-only request stays advice-only; cancellation ends the work.

Progress-only orientation belongs to [recap-state](../recap-state/README.md).
Synthetic output and description-selection samples do not establish
installed-host triggering or improvement over ordinary answers.

Runtime instructions: [SKILL.md](SKILL.md).
