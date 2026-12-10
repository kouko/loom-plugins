---
name: prototype
description: |
  Decide whether an interactive prototype is needed before implementation; explore unresolved UI workflows or business rules when hands-on evidence can change a decision, or build a concept prototype to judge whether an idea is worth pursuing.
---

# Prototype

A prototype is disposable code for answering a design question, not a production change.

## Decide whether to prototype first

Start with the decision, not the artifact. Recommend a prototype when all three hold:

- A consequential behavior or design choice remains unresolved. State the decision and plausible alternatives; a vague problem needs clarification first. Whether a new idea is worth pursuing counts as such a decision.
- Operating the alternatives reveals something that source inspection, a static example, decision table or ordinary test cannot expose as cheaply. Look for interacting states, order-dependent actions, recovery paths or an interface task that requires trying different interaction structures. Complexity alone is not enough.
- A small isolated experiment can answer that question without prematurely building production functionality. Name the operation to try and what observation would change the decision.

Otherwise prefer the cheaper adequate method: inspect current behavior, compare static examples, measure technical feasibility, clarify the desired outcome, or implement and test an already decided change through the normal Loom workflow. Do not recommend a prototype simply because a feature has a UI, contains uncertainty, or touches several components. A technical benchmark answers feasibility, not necessarily a product-design question. If the user explicitly asks for a runnable prototype, provide one within scope and point out a simpler option if it would suffice; do not silently substitute a different task.

State the recommendation (prototype now or not), the unresolved question, and why interaction would or would not add useful evidence. When useful but not requested, propose the smallest experiment as a design exploration option rather than adding a mandatory station. Do not build it as a routine prerequisite to an implementation request.

## Choose the artifact

- Does a rule or sequence of actions produce the intended state? Read `references/logic.md`.
- Which interface structure or interaction best supports the task? Read `references/ui.md`.
- Is a new idea worth pursuing? Read `references/concept.md` for a quick throwaway concept prototype.

Resolve consequential ambiguity about the outcome, not routine implementation choices. State any assumptions and distinguish existing behavior (inspect its source) from proposed alternatives.

## Shared procedure

1. State the question visibly and what the user can learn by interacting. Use the relevant project context and domain vocabulary; make unknowns and fixture limitations explicit.
2. Isolate the experiment from production code, live mutations and persistent state. Use in-memory fixtures or read-only data. Do not introduce dependencies or services unless needed for the question. Use an existing isolated project surface when appropriate; otherwise a standalone artifact is fine.
3. Provide a runnable artifact with a single obvious way to start, reset or switch as appropriate. Keep the relevant state and differences visible. Verify the artifact starts and exercise the interactions needed to answer the question; distinguish actual checks from unverified appearance or integration.
4. Deliver the artifact path, question, what to try and limits. Record the answer and rationale only after the user has actually supplied a choice or evidence resolves the stated question. Keep alternatives as local evidence when useful; do not infer acceptance from a working demo.

This is an optional capability, not a required Loom station. Design research can identify the question; its output and the prototype can inform the existing specification process. A prototype does not confirm intent, approve a specification, satisfy production acceptance, or authorize promotion, publication or a source change. Any subsequent production implementation follows the ordinary Loom workflow and tests. Avoid prototype polish unrelated to the question.
