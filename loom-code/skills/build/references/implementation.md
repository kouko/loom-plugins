# Implement a task

If an unresolved factual premise or repeated failed attempt could change an
implementation decision, consider `loom-code:engineering-research`.
Bring its retained record and evidence or uncertainty back to the
owning task; preserve Build's scope and authorization. This optional handoff
does not replace tests, advance user decisions or make routine lookups a new
prerequisite.

Unless `tdd` is skipped by the user's plain-words instruction — a skip that
covers only code written before the flow began
(the consulted `baseline`, Code-first backfill) — for every behavior change:

1. Write the smallest failing test and run it to observe RED.
2. Implement the minimum change and run it to GREEN.
3. Refactor only while the focused suite stays green.

Unless `implementer` is skipped, implementer dispatch is mandatory for every
implementation task, and the main agent must not substitute itself as
implementer. Scheduling
multiple implementers concurrently is optional and used only for genuinely
independent file sets; no dispatch ledger is created. An implementation agent never acts as its own closing
reviewer.

**When obeying an earlier decision, the plan's included, needs a detour, a special
case or a duplicate**, whether an implementer reports it or the main agent sees it,
the main agent re-evaluates that decision before the work goes on: does its
recorded reason still hold, and would that reason still lead to this choice today,
knowing the present need? Preferring another approach is no reason to replace.

- **Reason gone, or defeated by new evidence** → the present need wins. Update the
  plan or task handoff, have the old way replaced completely, never keep both, and
  tell the user.
- **Ask the user before replacing**, even when the reason is gone, if it would
  change their outcome, visible behaviour or a confirmed requirement; weaken a
  safeguard; or spend money, send data outside, be irreversible or loosen
  authorization.
- **Reason holds** → keep it, extending it a little if needed, and say so. If no
  reason was recorded, say that and keep it unless new evidence is against it.
