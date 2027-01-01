# Decision point ①: restate and confirm

Relative paths use this file's directory; step numbers are `../SKILL.md`'s.
Claude Code substitutes `${CLAUDE_PLUGIN_ROOT}`; on any other host use the
directory three levels above this file.

`kind: product` changes what a user reads, types, or sees happen;
`kind: engineering` covers internal work, tooling, tests, docs.

**Write down exactly the questions you asked** at ①, and at ② if run here, as
`{decision_point, text, type}`, `type` being `what`, `behaviour`, `done` or
`consequence`, for the plan's `## Questions asked`.

**Keep a carried-details list**: only how the command or screen behaves
or reacts, and only what the user stated or answered with an explicit yes.
A proposal left unanswered, deferred, or answered about something else is
dropped; so are background or usage remarks. Quote the
user's words, or the proposal they accepted, adding nothing. Never in
the intent file.

**Earlier decisions.** Look them up for the parts the request names, per step
5's **Forks you decided yourself**.

**Expected file list.** Before writing the intent, make it per
`confirmation-message.md`.

Any intent section may use a Markdown table or a Mermaid `flowchart`;
Acceptance stays a numbered list, diagrams show no UI
reactions or state transitions beyond the Proposed outcome's flow, a product
Problem holds no identifiers (Mermaid node ids included), and chat shows text
tables or diagrams, not Mermaid.

<!-- gate: write-plan.no-plan-without-confirmed-intent -->
When this station performs code-only intake, use the same capture boundary:
ask only for missing required-field content, never a fixed quota.
Publication and merge authorisation go only in the intent's `publication:`
frontmatter line.
Visible effects with an unknown surface and no spec require
`needs-design: yes` with a surface-neutral reason; internal files alone do not.
Proposed outcome holds the wanted capability, how the
result behaves, every branch with its condition, result and reason (a Mermaid
`flowchart` for a loop or 2+ levels of decision), and the expected
file list, and the author pass keeps all of these;
Acceptance holds observable delivery outcomes, not value,
scenarios, UI placement, state transitions, test steps, or implementation.
When one Acceptance line covers many items of the same kind, it
says what a program checks on every item and, for judgement a program cannot
make, how many items are sampled. Choose the number per change.
Never sample when the line
concerns money, deleting or rewriting existing data, or permissions. A line
stating no sample is checked in full.
Problem, Constraints, Value case and Out of scope follow `intent.md`; Open
questions contains only unresolved outcome or scope choices.
Acceptance never requires the full test suite or CI to pass: that result may not
exist yet when acceptance is tested. If the user asked for it, record only that
part in Constraints; every other outcome named beside it, such as "no existing
test is lost", gets its own Acceptance line. When the change itself alters test
or CI behaviour, that behaviour stays in Acceptance.
After drafting, make one author pass: **Keep,
neutralize, defer, reopen, or delete**. Behaviour beyond the
Proposed outcome's flow defers to spec, method to plan, and unsupported detail
is deleted. This pass creates no field, ID,
requirement, scenario, product behaviour, or review loop.
A material outcome
or scope fork needs an explicit answer; accepting the restatement is
insufficient; reopen means move it to Open questions, stop confirmation, and
the intent must remain `open`.
<!-- /gate -->

**Before composing:**

- Load `one-way-door.md`; it decides what is disclosed and asked.
- Find approaches for the form's Not chosen row.
- Mark what you added rather than the user `(agent added - confirm)`, in the
  user's language, flowchart included; never present an inference as the user's
  words.
- Follow the existing visualization skill when available.

**Before sending, check every question** asks what the user wants,
what they will see (product only, at ②), whether it worked (at ③), or, in the
consequence form, an unresolved user outcome or authorization. Decide anything
else yourself.

Compose **one message** of everything below, in order; never stop twice.

1. **The restatement.** Use only supplied or evidenced facts, requirements,
   boundaries and guarantees; never infer restrictions from goals or examples.
   Preserve supplied ordering and conditions affecting acceptance. Outside the
   expected files, avoid unneeded paths, identifiers and mechanism names.

   Read `confirmation-message.md` now and copy its form.

2. **The engineering one-way doors found so far**, in consequence form. Class
   (e) needs explicit consent even with no fork. When a choice is pinned or an
   action already authorized, do **not** ask again (exception: `one-way-door.md`
   gate 1), but restate the handling as a consequence. A product change's
   unresolved outcome or authorization questions are asked at ②, or here when no
   spec will be written.

3. **Expected files.**

4. **Policy questions** Planning policies require; then the principles
   interview, if step 2 demanded it.

5. **The carried details, `kind: engineering` only.** Show those no part above
   states in any wording, in a table, under the same yes; none left, no table.
   Keep the list complete. A product change's appear only at ②.

6. **What the user is confirming.** Opening the PR automatically is the default.
   Offer two plain-word answers, each with its result. "Yes" starts the work and
   authorizes a later non-forced push and a Ready PR awaiting merge after
   `closing-review` and the PR-opening checks pass; the user is asked before the
   merge. "Yes, and merge once it passes" also merges without asking again once
   review, acceptance testing and checks pass, so the user sees the acceptance
   test report after the merge. It still stops when an Acceptance condition or
   flow has not passed, or the change affects existing data. Say the user may
   opt out before the PR opens. Send this message, then ask for the yes and any
   choice with the host's question tool when it is available; otherwise end the
   message with that question. The question itself states what is being decided
   and what yes leads to, both answers and any sampled scope included, because a
   dialog may hide the message.

**On "yes":**

1. Write `status: confirmed <date>` into the intent. When the confirmed
   restatement explicitly authorizes automatic publication, also write
   `publication: automatic — authorized <date> by <name>`, absent after an
   opt-out. Only the second answer writes `automatic, then merge` in place of
   `automatic`; a plain yes, silence, an unanswered dialog, an ambiguous
   answer or one adding another condition, such as a colleague's look, never does. Never
   derive the field from anything else. Set `intent_confirmed_sha:` last, to the output of
   `grep -v -e '^status:' -e '^intent_confirmed_sha:' <intent> | git hash-object --stdin`.
   Changes return `automatic, then merge` to `automatic` until a new second
   answer, and require reconfirmation with matching pin; byte-based
   confirmation does not establish a substantive requirements change;
   closing-review's `review.bounded-episode` owns episode/task continuity.
2. Commit it on the change branch, branching first per SKILL.md's
   **Branch before the first commit** rule. The message is `docs(loom): intent <change-id> confirmed`,
   its body **must contain the `needs-design:` line verbatim**.
3. Verify: `"${CLAUDE_PLUGIN_ROOT}/scripts/loom-python" --repair intent docs/loom/intent/<change-id>.md`
   Fix and re-run until it exits 0.

**On "no" or a correction:** rewrite the intent, restate again. No round
limit; never guess.
