# Steps the user told you to skip

Loaded from `../SKILL.md` once the user has said in plain words to skip a step.

Tell the user in one line which step is skipped, append
`skipped-by-instruction: <step> <YYYY-MM-DD>` to the plan's `## Risks`, or
to the intent's `## Constraints` when plan is absent or skipped, and commit it
(**Branch before the first commit**) before intake and other dependent checks.

Use the confirmed intent when spec or plan is skipped.

- **Skipped spec** waives step 4's creation, carried-detail routing, review and
  behavior-confirmation checks; use intent Acceptance directly.
- **Skipped plan** waives step 5's document, plan check, plan review and
  plan-dependent configuration prompts. Run intake for confirmed-intent and
  non-skipped checks; hand Build intent and retained spec paths, omitted steps
  and bounded implementation scope. Resolve open questions in intent; never
  create a substitute plan.
