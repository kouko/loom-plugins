---
name: using-loom-workflow
description: |
  Route broad Loom workflow-tool requests to the right skill. Use when the request spans tools or the right workflow skill is unclear.
user-invocable: true
---

# Using loom-workflow

Select the matching skill below and read its full `SKILL.md` before acting.
Directly named skills remain directly invocable; this router is optional.
The selected skill owns its procedure, permissions, and output contract.

| Request | Load |
|---|---|
| Find, compare and select external skills by task and domain, on request or for a specific gap in existing capabilities | [skill-on-demand](../skill-on-demand/SKILL.md) |
| Judge a proposal, choose what to keep, or assess a simpler implementation | [critique](../critique/SKILL.md) |
| Write, edit, or review dbt + Redshift model style and structure | [dbt-model-style](../dbt-model-style/SKILL.md) |
| Create, resume, review or update staged project planning across sessions, including its next-stage decisions | [roadmap](../roadmap/SKILL.md) |
| Review selected past or current session snapshots for recurring issues in a readable target skill or its related plugin integration | [skill-retro](../skill-retro/SKILL.md) |
| Commit, create/merge a PR, or recall a decision bound to Git history | [git-memory](../git-memory/SKILL.md) |
| Explicitly invoke `goal-create` by name for a session goal | [goal-create](../goal-create/SKILL.md) |
| Save state for another session or resume a saved HANDOFF | [handoff](../handoff/SKILL.md) |
| Choose the next action for the current goal, reconsider direction after a blocker or new evidence, avoid ending with advice while authorized work remains, or check work before claiming it complete outside a Loom change | [whats-next](../whats-next/SKILL.md) |
| Operate herdr panes, agents or conversations, when the user explicitly names herdr | [loom-herdr](../loom-herdr/SKILL.md) |
| Ask for a second opinion from another model, higher effort, or another vendor | [independent-advisor](../independent-advisor/SKILL.md) |
| Remember, recall, reconcile, or forget a durable repository lesson; or a task needs a prior lesson; or you are saving a lesson to your own host memory | [loom-memory](../loom-memory/SKILL.md) |
| Write a clear, concise and complete prose reply in coding chat; use tables, ASCII or Mermaid for useful comparisons, flows, decisions, states or reasoning chains; or render documented reasoning as a standalone page | [loom-visualization](../loom-visualization/SKILL.md) |
| Create or validate a diagram file that the user and agent edit in an external editor | [loom-interactive-diagram](../loom-interactive-diagram/SKILL.md) |
| Re-orient within this conversation: 'where were we', '剛剛講到哪', or 振り返り when asking where the current conversation stands | [recap-state](../recap-state/SKILL.md) |
| Review the current or one specified coding session for project development improvements, or 振り返り seeking project development improvements | [project-retro](../project-retro/SKILL.md) |

Do not select `goal-create` from an inferred need or an unnamed goal request.
Changing a critique lens selects `critique`; changing who answers selects
`independent-advisor`. A built-in `/recap` away-summary is not `recap-state`.
Trivial one-line answers can use the per-turn reminder directly. Other prose
replies and useful diagrams in coding chat select `loom-visualization`;
Obsidian notes do not. A single
implementation change belongs to an available Loom lifecycle station; this toolbox
does not supply intent, spec, plan, build, review, or ship procedures.
