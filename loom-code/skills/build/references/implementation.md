# Implement a task

If an unresolved factual premise or repeated failed attempt could change an
implementation decision, consider `loom-code:engineering-research`.
Bring its retained record and evidence or uncertainty back to the
owning task; preserve Build's scope and authorization. This optional handoff
does not replace tests, advance user decisions or make routine lookups a new
prerequisite.

Unless `implementer` is skipped, implementer dispatch is mandatory for every
implementation task, and the main agent must not substitute itself as
implementer. Before dispatching a wave or batch, identify which tasks have
genuinely independent file sets or independent read-only research scopes, and
default to dispatching them in parallel in the same turn. Keep tasks with
overlapping files, shared symbols, mirrored code/docs, or producer/consumer
dependencies sequential. Parallel implementers sharing one worktree must not commit
concurrently; use isolated worktrees or serialize commits via the orchestrator.
No dispatch ledger is created. An implementation agent never acts
as its own closing reviewer.

Unless `tdd` is skipped by the user's plain-words instruction — a skip that
covers only code written before the flow began
(the consulted `baseline`, Code-first backfill) — for every behavior change:

1. Write the smallest failing test and run it to observe RED.
2. Implement the minimum change and run it to GREEN.
3. Refactor only while the focused suite stays green.

**When obeying an earlier decision, the plan's included, needs a detour, a special
case or a duplicate**, the main agent re-evaluates it before that work goes on,
whoever noticed: does its recorded reason still hold, and would it still lead to
this choice today, knowing the present need? Preferring another approach is not a
no.

- **Either answer is no, or new evidence defeats the reason** → the present need
  wins. Update the plan or task handoff: move every caller and existing data over,
  then remove the old way; never keep both. Tell the user.
- **Ask the user before any replacement** that would change their outcome, visible
  behaviour, anything used outside this repository, a confirmed requirement or a
  ratified rule; weaken a safeguard; or spend money, send data outside, be
  irreversible or loosen authorization.
- **Both are yes** → keep it, extending it a little if needed, and say so in the
  handoff. With no recorded reason, say so and keep it unless new evidence is against
  it.
