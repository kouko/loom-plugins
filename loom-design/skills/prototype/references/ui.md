# UI prototype

Use this when choosing among interface layouts or interaction structures, not when the question is primarily a business rule.

- State the question and the task to try. Inspect the target surface and preserve the real context and comparable data wherever possible. Prefer a nearby isolated project route if it can be run without modifying production or touching live state; otherwise create a runnable standalone approximation, and state what context is missing.
- Default to three genuinely different structures (two if only two meaningful alternatives exist, at most five). Vary hierarchy, arrangement or control mechanism rather than colors alone. Preserve the underlying task, data and semantics across variants so differences come from the proposed UI.
- Provide a clearly separate, accessible variant switcher in one artifact. For a routed app use a shareable variant URL when practical; keep switching out of production. Preserve comparable state across switches and offer reset. Use realistic read-only fixtures or stubs, never actual mutations.
- Make each alternative operable for the same representative task. Verify variant selection and the task interaction in each, plus reset or state preservation as relevant. Report the real execution checks and any visual or integration limitations.
- Hand over the artifact with variant names and what to compare. Do not choose on the user's behalf or carry prototype implementation into production without the normal implementation workflow.
