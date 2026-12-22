# loom-visualization

[Loom](https://github.com/kouko/loom-plugins/blob/main/README.md) / [loom-workflow](../../README.md) / loom-visualization

Write clear, concise and complete coding-chat replies, using prose or useful visuals.

## When to use

Use this for prose explanations and reports, and when a comparison, decision, flow, state change or relationship is clearer as a table or diagram. A trivial one-line answer can use the per-turn reminder directly; prose needs no diagram setup.

## What you get

Common plain-language guidance preserves necessary context, exact payloads, role distinctions and verification limits before shortening. Real decisions retain meaningful alternatives; routine replies need no artificial menu. Requested recaps and required progress/confirmation remain. Useful visuals follow the information and its destination; a separate page mode can turn already documented reasoning into a standalone HTML page.

## How to use

Install the plugin as described in its [README](../../README.md), then ask
your coding agent to use the skill. For example:

```text
Use loom-workflow:loom-visualization to compare these implementation options.
Use loom-workflow:loom-visualization to explain the review handoffs in this coding client.
```

## Boundaries

- Explicit prose-only requests stay prose. Visual chat replies default to Markdown tables. Mermaid is used only where the client is known to render it, never when the agent has a shell.
- Drawn text diagrams use width-aware generation and alignment checks, especially for CJK labels.
- Page mode presents reasoning already in the source; it is not a way to invent missing evidence or publish without authorization.
- Obsidian notes use their own visualization workflow. Editable diagram files belong to loom-interactive-diagram.

## Further reading

- [Plain-language guide](references/plain-language.md)
- [Chat table guide](references/tables-chat.md)
- [Reasoning-page workflow](references/page-mode.md)

## Related skills

- [loom-workflow:loom-interactive-diagram](../loom-interactive-diagram/README.md)
- [loom-workflow:recap-state](../recap-state/README.md)

Runtime instructions: [SKILL.md](SKILL.md).
