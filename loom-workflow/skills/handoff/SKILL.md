---
name: handoff
version: 0.3.0
description: |
  Check HANDOFF routes for 'wrap up', 'save state' or resuming across sessions. For in-session recap use recap-state.
user-invocable: true
---

# Handoff

Preserve session state for a cold AI reader in a structured file under
`.claude/handoffs/`, the canonical location for discovery. Keep the record
complete and precise so another session can recover the user's exact intent
and verify repository and tool state before acting. `loom-workflow:roadmap`
owns durable project plans. Handoff owns session restart state.

Use only procedures listed below. If none matches, report that the requested
operation is unavailable. Otherwise read the selected procedure in full and
follow it. Read the complete [schema](references/handoff-schema.md) before
handling an artifact.

| Mode | When | Procedure |
|---|---|---|
| `prepare` | The user is ending a session | [Prepare mode](references/prepare.md) |
| `resume` | The user is starting from a prior HANDOFF | [Resume mode](references/resume.md) |

Apply the schema's five principles every time — **structured-schema**,
**quote-not-paraphrase**, **all-user-messages**, **synthesis-check** and
**technical-precision**. Never substitute a free-form summary for the 10
ordered blocks or filter Block 4.

Use `loom-workflow:recap-state` for in-session re-orientation. Handoff is
separate from `/recap`, away-summaries and agent-to-agent delegation.
Do not use `/compact` as a substitute for intentional handoff. Compaction
does not preserve the complete verbatim user-message record.
