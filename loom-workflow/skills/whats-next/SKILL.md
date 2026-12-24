---
name: whats-next
description: |
  Choose the next action toward the current goal and run consecutive authorized steps, up to completing or merging the current branch. Use for 'what next?', '接下來最值得做什麼', '次は何を優先すべき', when a blocker or new evidence changes direction, before ending with advice while authorized feasible work remains, or before claiming work complete outside a Loom change. Skip direct continuation of a viable approved plan, routine recoverable errors, progress-only recaps, and simple factual requests.
user-invocable: true
---

# What next

Move the user's current goal forward, capped at completing or merging the current branch.
This skill handles two moments:

1. **Goal-driven run** — when asked for the next action, when a blocker or material new evidence changes direction, or before ending with advice while authorized feasible work remains.
2. **Pre-completion check** — outside a Loom change, before claiming work complete (see "Before claiming completion" below).

Keep executing a viable approved plan without pausing for advice. A failed command with a known recovery is normal execution work, not a reason to reopen direction. For cross-session planning, use [roadmap](../roadmap/SKILL.md); it owns durable planning documents. This skill creates no new document and handles no multi-session roadmap.

## 1. Map the path to the end state

1. Recover the original goal, capped at completing or merging the current branch, along with the latest user corrections, current progress, constraints, and existing permissions. Do not let an old backlog or a newly interesting task silently replace the goal.
2. Separate observed facts from assumptions and unknowns. Verify only missing evidence whose uncertainty could change the path, within existing permissions; do not impose a history, repository, or remote audit on every request. If evidence is unavailable, state what is missing and why it matters.
3. List the ordered remaining steps from current state to the end state, pairing each with its verification check. Implemented, tested, published, and merged are distinct states; claim only the state supported by evidence. If the goal itself is unclear and changes the path, ask for that missing goal instead of inventing one.
4. Compare plausible routes internally (including user-supplied routes, stopping, or a smaller reversible step) by goal progress, useful information gained, effort, risk, and constraints.

## 2. Execute consecutive authorized steps

Check existing authorization and outstanding human decision points before executing. When the remaining steps are feasible and already authorized, execute them consecutively in the same turn through their existing owners until reaching completion, a genuine blocker, cancellation, or a required stop. Do not stop after a single step just to report progress. An authorized `close-out` or Loom station continues directly to merge or its next required stop. A recommendation or promise to act later does not complete the work.

Stop boundaries:
- This skill grants no new permission for new scope, pushing, merging, spending, deleting, disclosing external data, or waiving verification.
- Follow the owning workflow's consent process and Loom's human decision points; do not duplicate or bypass their checks.
- An explicit advice-only request stays advice-only. Asking for next-action judgment during an active task does not itself revoke prior execution authorization.
- Ask only when a missing goal, fact, preference, or required consent actually blocks execution, and state what the answer changes.
- A completed goal or a request to stop ends the work without creating a new task.

## 3. Recommend when advice-only or stopped

Start in the user's language with one primary path to the end state and why it helps. Give its supporting evidence and the result or decision it resolves. State consequential uncertainty plainly; a suspected cause is not a confirmed cause. Prefer a bounded evidence-gathering step when a missing fact determines which fix works.

Show an alternative only when its consequences or an unresolved preference could change the choice, and say when to pick it. Address user-supplied routes, even if one should be deferred or rejected. When the agreed goal is complete and no grounded obligation remains, recommend stopping; do not manufacture extra optimization, publication, or feature work. Report what actually ran and keep unstarted or failed work explicit. No fixed option count, table, menu, or closing question is required.

## Before claiming completion

Outside a Loom change no station verifies the work, so the same kind of artifact is checked in one session and declared done unchecked in the next. Before telling the user such work is complete, check the finished artifact against the goal: run its minimum check, then claim the state that evidence supports.

| Artifact | Minimum check |
|---|---|
| Code | Run the package-level tests and exercise the changed flow itself. |
| Document or report | Re-read it against the request's acceptance conditions; recompute or cite every number; leave no placeholder or TODO. |
| Config or infrastructure | Run the command that consumes the config against the new config; a syntax check alone is too little. |
| Data or analysis | Check the row counts, spot-check one result against the raw source, and state the query. |
| Prompt, skill or rule text | Execute it once yourself on one real case, following only the written text. Say in the report that no independent reader executed it. |

Check each acceptance condition of the original request against the opened artifact, not from memory. For an artifact type the table omits, apply the intent of the nearest row and say which row. In the completion report, state which checks ran and which were skipped or downgraded, with the reason for each. Report as complete only a state with evidence behind it; otherwise name the state actually reached. These checks are guidance for the agent's own report. They block nothing.

For work that is part of an active Loom change, defer to the station's own verification. It owns completion there, and this section adds no second check. Work outside that change keeps the checks above, even while the change is active.

## Adjacent requests

- Cross-session planning: [roadmap](../roadmap/SKILL.md).
- In-session orientation only: [recap-state](../recap-state/SKILL.md).
- Save or resume another session: [handoff](../handoff/SKILL.md).
- Judge a supplied proposal or simplify a change: [critique](../critique/SKILL.md).
