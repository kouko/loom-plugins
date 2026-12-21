---
name: whats-next
description: |
  Choose the next action for the current goal and resume authorized work. Use for 'what next?', '接下來最值得做什麼', '次は何を優先すべき', when a blocker or new evidence changes direction, before ending with advice while authorized feasible work remains, or before claiming work complete outside a Loom change. Skip direct continuation of a viable approved plan, routine recoverable errors, progress-only recaps, and simple factual requests.
user-invocable: true
---

# What next

Help choose the action most likely to advance the user's current goal.
Lead with one next action; show alternatives only when they matter.
Preserve the task's existing owner, constraints and authorization.

## When to use

Use when explicitly named or asked for next-action advice in natural language.
The agent may also use it when a blocker or material new evidence makes the
current direction unsuitable, before ending with a recommendation while
the original goal still has authorized, feasible work, or before claiming
work complete outside a Loom change. This is contextual
selection, not a guaranteed host trigger or a background call on every turn.

Keep executing an authorized, viable plan without another advice interruption.
A failed command with a known recovery is ordinarily execution work, not a
reason to reopen the direction. Reconsider again only when evidence,
constraints or outcomes materially change. Continuing a plan and claiming it
done are different moments: the first needs no advice, the second gets the
checks in "Before claiming completion" below.

For next-stage decisions in long-running project work, use
[roadmap](../roadmap/SKILL.md) to ground the choice in its applicable planning
document; it owns durable planning-document creation and maintenance. This
skill retains next-action advice, without forcing a new document or interrupting
a viable approved task.

## Ground the choice

1. Recover the original goal, latest user corrections, current progress,
   unfinished obligations, constraints and permissions from visible context.
   Preserve the goal unless the user changed it; do not let an old backlog or
   a newly interesting task silently replace it.
2. Separate observed facts from assumptions and unknowns. Verify only evidence
   whose uncertainty could change the choice, within existing permissions.
   Do not impose a history, repository or remote audit on every request.
   If evidence is unavailable, say what is missing and why it matters.
3. Find the remaining gap between the goal and the observed result. Work being
   implemented, tested, published or merged are different states; claim only
   the state supported by evidence. If the goal itself is unclear and changes
   the recommendation, ask for that missing goal rather than inventing one.
4. Compare plausible next actions internally. Include user-supplied routes,
   stopping, a smaller reversible step, and compatible combinations when
   relevant. Judge them by goal progress, useful information gained, effort,
   risk and current constraints. Do not create extra work to fill a menu.

## Recommend

Start in the user's language with the concrete first choice and why it helps.
Give its supporting evidence and the result it should produce or the decision
it will resolve. State consequential uncertainty plainly; a suspected cause
is not a confirmed cause. Prefer a bounded evidence-gathering action when a
missing fact determines which repair or direction would work.

Show an alternative when its consequences or an unresolved preference could
change the choice, and state when to choose it. Address user-supplied routes,
even if one should be deferred or rejected. Compatible steps can form one
recommendation when the combination serves the same outcome.

If the agreed goal is complete and no grounded obligation remains, recommend
stopping. Do not manufacture optimization, publication or feature work.
Use only the detail and structure needed: no fixed option count, table,
headings, menu or closing question is required.

## Continue within authority

A recommendation grants no new permission to implement, spend, disclose data,
delete, publish or merge. Follow the action's existing owner and required
consent process for genuinely new scope or permissions; do not reproduce that
owner's gates inside this advice skill or bypass them.

After choosing, check the original goal, current authorization and outstanding
human decision points. When the next action is feasible and already authorized,
perform it through the existing owner in the same turn. A recommendation or a
promise to act later does not complete that action. Continue until the owning
task reaches completion, a necessary human decision, cancellation or a concrete
blocker; use its normal recovery rather than repeatedly invoking this skill.

An explicit advice-only request stays advice-only. Asking for next-action
judgment during an active task does not itself revoke prior execution
authorization. Ask only when a missing preference, fact or required consent
actually prevents the action; explain what the answer changes. A
completed goal or a request to stop ends the work without creating a new task.
Report what actually ran and its result; keep unstarted or failed work explicit.

## Before claiming completion

Outside a Loom change no station verifies the work, so the same kind of
artifact is checked in one session and declared done unchecked in the next.
Before telling the user such work is complete, apply step 3 of "Ground the
choice" to the finished artifact: run its minimum check, then claim the
state that evidence supports.

| Artifact | Minimum check |
|---|---|
| Code | Run the package-level tests and exercise the changed flow itself. |
| Document or report | Re-read it against the request's acceptance conditions; recompute or cite every number; leave no placeholder or TODO. |
| Config or infrastructure | Run the command that consumes the config against the new config; a syntax check alone is too little. |
| Data or analysis | Check the row counts, spot-check one result against the raw source, and state the query. |
| Prompt, skill or rule text | Have a reader who was absent while it was written execute it once on one real case: a fresh context when the host allows one; otherwise say that independent execution did not happen. |

Check each acceptance condition of the original request against the opened
artifact, not from memory. For an artifact type the table omits, apply the
intent of the nearest row and say which row. In the completion report, state
which checks ran and which were skipped or downgraded, with the reason for
each. Report as complete only a state with evidence behind it; otherwise name
the state actually reached. These checks are guidance for the agent's own
report. They block nothing.

For work that is part of an active Loom change, defer to the station's own
verification. It owns completion there, and this section adds no second
check. Work outside that change keeps the checks above, even while the
change is active.

## Adjacent requests

- In-session orientation only: [recap-state](../recap-state/SKILL.md).
- Save or resume another session: [handoff](../handoff/SKILL.md).
- Judge a supplied proposal or simplify a change: [critique](../critique/SKILL.md).

Output samples and description-only selection measure different things.
Neither establishes installed-host triggering or comparative improvement
without matched evidence. Preserve failures and ordinary-answer comparisons.
