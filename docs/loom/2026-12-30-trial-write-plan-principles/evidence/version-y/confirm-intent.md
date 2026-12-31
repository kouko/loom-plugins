# Decision point ①: restate and confirm

Loaded by step 3 of `../SKILL.md` when the intent is not yet `confirmed`. Relative
paths use this file's directory; `${CLAUDE_PLUGIN_ROOT}` is three levels above it on
hosts that do not substitute it. `kind: product` changes what a user reads, types, or
sees happen; `kind: engineering` is everything else.

## Principles

1. **The user's words, not yours.** Use plain language and only what the user gave or the
   repository shows; never present an inference as the user's words.
2. **Ask only what the user can judge**: the wanted outcome, or the consequence of an
   unresolved outcome or authorization. If answering requires reading code, decide it
   yourself and record the reason as `agent-decided`; asking it is a
   `user-judgment-leak`, which closing-review rejects.
3. **Outcome, not solution.** Behaviour beyond the Proposed outcome's flow defers to spec,
   and method to plan.
4. **Only an explicit yes is a yes**, and only to what the message showed.

## 1. Prepare

Keep two lists outside the intent: every **question asked**, as
`{decision_point, text, type}` with `type` one of `what` / `behaviour` / `done` /
`consequence`, for the plan; and the **carried details**, quoting command or screen
behaviour the user stated or agreed to.

**Earlier decisions.** Look up those on the parts the request names.

**Expected file list.** List the files expected to be added, modified and deleted, each
with its purpose and what changes in it, the change's own records included. Label it an
estimate from the repository's current state and name what is still unknown. A later
difference needs no new confirmation unless the outcome for the user changes.

## 2. Draft the intent

Any intent section may use a Markdown table or a Mermaid `flowchart`; chat shows text
tables or diagrams instead.

<!-- gate: write-plan.no-plan-without-confirmed-intent -->
Ask only for missing required content. Visible effects with an unknown surface and no
spec require `needs-design: yes`.

- Problem holds present pain, who it affects, and the consequence; no diagnosis, fix
  or, for a product, identifiers.
- Proposed outcome holds the wanted capability, how the result behaves, every branch
  with its condition, result and reason (a Mermaid `flowchart` for a loop or nested
  decisions), and the expected file list, and the author pass keeps all of these.
- Acceptance holds a numbered list of observable delivery outcomes; no value claims, test
  steps or implementation. A line covering many items says what a program checks on every
  item and how many are sampled; otherwise all are checked. Never sample money,
  permissions, or deleting or rewriting existing data.
- Constraints are already fixed. A product adds a Value case with GO/NO-GO.
- Open questions holds only unresolved outcome or scope choices.

Acceptance never requires the full test suite or CI to pass: that result may not
exist yet when acceptance is tested. If the user asked for it, record only that
part in Constraints; every other outcome named beside it, such as "no existing
test is lost", gets its own Acceptance line. When the change itself alters test
or CI behaviour, that behaviour stays in Acceptance.

After drafting, make one author pass: **Keep, neutralize, defer, reopen, or delete**. It
adds nothing. An outcome or scope fork needs an explicit answer, not an accepted
restatement: move it to Open questions, and the intent must remain `open`.
<!-- /gate -->

## 3. Compose one message

Read `one-way-door.md` first; it decides what is disclosed and what is asked. Mark what
you added rather than the user `(agent added - confirm)`, in the user's language, in any
flowchart too. Follow the existing visualization skill when available.

Compose **one message**, in this order, omitting empty parts:

1. **The restatement**, once required facts are settled:
   - **Purpose.** Background, problem, impact, what this enables.
   - **Before and after.** A table or labelled text frames.
   - **How it will work.** For a decision or loop, explain the complete logic from start
     to end, every branch with its condition and its result: a text flowchart, or a
     compact table for one level. The before/after comparison never replaces this.
   - **Expected files.** A table.
   - **Scope and acceptance.**

2. **The engineering one-way doors found so far**, as consequences. A choice
   already decided: do not ask again. Ask about an unresolved outcome or missing
   authorization. An action on the user's existing data needs explicit consent; if already
   given, restate what you will do. A product change's questions wait for decision point ②.
   They are asked here instead when no spec will be written.

3. **Applicable policy questions** from Planning policies.

4. **The principles interview**, if step 2 of `../SKILL.md` demanded it.

5. **The carried details, `kind: engineering` only**, as a table. A product change's
   wait for decision point ②.

6. **What the user is confirming.** Offer two answers, each with its result. "Yes" starts
   the work and authorizes a later non-forced push and a Ready PR awaiting merge after
   `closing-review` and the PR-opening checks pass; the user is asked before the merge.
   "Yes, and merge once it passes" also merges without asking again once review,
   acceptance testing and checks pass, so the user sees the acceptance test report after
   the merge. It still stops when an Acceptance condition or flow has not passed, or the
   change affects existing data. Say the user may opt out before the PR is opened. Send
   this message, then ask for the yes and any choice with the host's question tool when
   it is available; otherwise end the message with that question. The question itself
   states what is being decided and what yes leads to, both answers and any sampled scope
   included.

## 4. Act on the answer

**On "yes":**

1. Write `status: confirmed <date>` and, if the message offered it and nobody opted out,
   `publication: automatic — authorized <date> by <name>`. Only the second answer writes
   `automatic, then merge` in place of `automatic`; a plain yes, silence, an unanswered
   dialog, an ambiguous answer or one adding another condition never does. Never derive
   the field from anything else.
2. Set `intent_confirmed_sha:` last, to the output of
   `grep -v -e '^status:' -e '^intent_confirmed_sha:' <intent> | git hash-object --stdin`.
   Changes return `automatic, then merge` to `automatic` until a new second answer, and
   require reconfirmation with matching pin. A byte-based confirmation does not establish
   a substantive requirements change; closing-review's `review.bounded-episode` decides
   that.
3. Commit it on the change branch, per **Branch before the first commit**, as
   `docs(loom): intent <change-id> confirmed`, with the `needs-design:` line verbatim in
   the body.
4. Run `"${CLAUDE_PLUGIN_ROOT}/scripts/loom-python" --repair intent docs/loom/intent/<change-id>.md`
   until it exits 0.

**On "no" or a correction:** rewrite and restate.
