# Decision point ①: restate and confirm

Relative paths use this file's directory; step numbers are `../SKILL.md`'s.
Claude Code substitutes `${CLAUDE_PLUGIN_ROOT}`; on any other host substitute
`<loom-code>`, the directory three levels above this file.

`kind: product` changes what a user reads, types, or sees happen;
`kind: engineering` covers internal work, tooling, tests, and docs.

**Write down every question you asked**, and only those, at ① and at ② if you run it here,
as `{decision_point, text, type}` with `type` one of `what` / `behaviour` /
`done` / `consequence`, for the plan's `## Questions asked` section.

**Keep a carried-details list**: only what the command or screen does or
how it reacts, and only what the user stated or answered with an explicit yes.
A proposal left unanswered, deferred, or answered about something else is
dropped; so are inferred detail and background or usage remarks. Quote the
user's words, or the proposal they said yes to, with nothing added. It never
enters the intent file.

**Earlier decisions.** Look them up for the parts the request names, as step
5's **Forks you decided yourself** says; a question about replacing one can join
the message.

**Expected file list.** Before writing the intent, list the files expected to be
added, modified and deleted, each with its purpose and change. Label it an
estimate from the repository's current state; say what is unknown and when
nothing is deleted. Include the change's own records (intent, plan, reviews),
version-only files and script-generated files; each kind may share one row naming
all. A later difference needs no new confirmation unless the outcome for the user
changes.

Any intent section may use a Markdown table or a Mermaid `flowchart`;
Acceptance stays a numbered list, diagrams stay at intent altitude (no UI
reactions or state transitions beyond the Proposed outcome's flow), a product
Problem holds no identifiers (Mermaid node ids included), and chat shows text
tables or diagrams, not Mermaid.

<!-- gate: write-plan.no-plan-without-confirmed-intent -->
When this station performs code-only intake, use the same capture boundary:
ask only for missing required-field content, never a fixed intake question
quota; existing decision points remain unchanged.
Keep publication and merge authorisation out of intent sections and in the intent's
`publication:` frontmatter line. Follow Planning policies for
authorization records.
Visible effects with an unknown surface and no spec require
`needs-design: yes` with a surface-neutral reason; internal files alone do not.
Problem holds present pain, who it affects, and the consequence, with no
diagnosis or fix; Proposed outcome holds the wanted capability, how the
result behaves, every branch with its condition, result and reason (a Mermaid
`flowchart` for a loop or two or more levels of decision), and the expected
file list, and the author pass keeps all of these;
Acceptance holds each observable delivery outcome, not value, complete
scenarios, UI placement, state transitions, test steps, or implementation.
When one Acceptance line covers many items of the same kind, the line itself
says what a program checks on every item and, for judgement a program cannot
make, how many items are sampled. This states the agreed scope, not a test step.
Choose the number per change and show the scope in the confirmation message.
Never sample when the line
concerns money, deleting or rewriting existing data, or permissions: everything
is checked. A line that states no sample is checked in full.
Constraints are already fixed; product Value case gives beneficiary, urgency,
and GO/NO-GO, while an engineering intent omits obvious value;
Out of scope names excluded capability; Open questions contains only unresolved
outcome or scope choices.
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
Complete it before confirmation. A material outcome
or scope fork needs an explicit answer; accepting the restatement is
insufficient; reopen means move it to Open questions, stop confirmation, and
the intent must remain `open`.
<!-- /gate -->

**Before composing the message:**

- Load `one-way-door.md`; it decides what is disclosed and what is asked.
- Look for other solutions, "do nothing" and "remove it" included, that would
  change the user's result, cost, limits or risk; never invent one.
- Mark what you added rather than the user `(agent added - confirm)`, in the
  user's language, flowchart included; never present an inference as the user's
  words.
- Follow the existing visualization skill when available.

**Check before sending that every question is one of these:**
what do you want (the restatement); what will you see (visible behaviour, product
only, at decision point ②); did it work (acceptance, decision point ③); the
consequence form for an unresolved user outcome or authorization.

A question that fits none is not the user's decision. If answering requires
reading code, follow repository precedent, decide it yourself, and record the
reason as `agent-decided`. Closing-review returns NEEDS_REVISION on such a
`user-judgment-leak`.

Compose **one message**. Everything below goes in it, in this order; you do
not stop twice.

1. **The restatement.** Only when required facts are settled; otherwise continue
   the interview without asking for confirmation. Use only supplied or evidenced
   facts, requirements, boundaries and guarantees; do not infer restrictions
   from goals or examples. Preserve supplied ordering and conditions that affect
   acceptance. Outside the expected files, avoid paths, identifiers and mechanism
   names the user does not need.

   Say each thing once, in plain language; omit empty parts. Keep a small change's
   message near 480 English words: drop examples and exclusions first, never
   assumptions.

   Fill this skeleton in the user's language (現狀、目標、差距、原因、解決方案). Headings
   keep the label and state the point ("Goal: one click exports every order");
   add no others before Effects. Table cells hold one or two short sentences;
   details add only what they lack.

   Flow: for a decision or loop, explain the complete logic from start to end,
   every branch with its condition and result, as a text flowchart for a loop or
   2+ levels (split when long), otherwise a compact table. The before/after
   comparison never replaces this.

   ```text
   <what the user gets> <count of Effects rows to decide, the final yes excluded>

   |Today|…|
   |Goal|…|
   |Gap|…|
   |Cause|…|
   |Solution|…|

   **Today: <point>**
   <who is affected, how often, workaround>
   **Goal: <point>**
   <numbered, checkable done-when list; exclusions the user may not expect>
   **Gap: <point>**
   <if behaviour changes, one concrete example before and after; several
   differences: table marking each removed, changed or added>
   **Cause: <point>**
   <evidence, or a labelled guess and whether the solution holds if wrong;
   assumptions about the user's situation they can judge without reading code,
   and what happens if wrong; entirely new: why it cannot be done today, merged
   with an identical gap>
   **Solution: <point>**
   <flow; what you added; at most two rejected solutions>
   |Not chosen|You would get|Why not|

   **Effects to decide**
   <item 2>
   ```

2. **The engineering one-way doors found so far**, in consequence form, in
   one table with other consequences the user did not mention, each with a
   recommendation. A pinned user choice is not asked again unless new facts or
   needs are shown to defeat its reason. Ask for an
   unresolved outcome preference only when alternatives materially change what
   the user receives, or for missing authorization. A class (e) action
   on the user's existing data needs explicit consent even when there is no
   fork; when the user already authorized it, do **not** ask again, but restate
   the handling as a consequence here ("this will rewrite
   your ___, I am doing it the way you said: ___"). A product change's
   unresolved outcome or authorization questions are asked at decision point ② of
   the station writing its spec (`write-spec`, or this station, step 4). They are
   asked here instead when no spec will be written; a spec written
   later does not ask them again at ②.

3. **Expected files.** The list above, as a table.

4. **Applicable policy questions** that Planning policies require, by the
   specified interface or fallback; then the principles interview, if step 2
   demanded it.

5. **The carried details, `kind: engineering` only.** Show those not already in
   the message as a table in the user's language, confirmed by the same yes; the
   list itself stays complete. A product change's carried details appear only
   at that decision point ②.

6. **What the user is confirming.** This closes the restatement. For the current
   contract, opening the PR automatically is the default. Offer two answers in
   plain words, each with its result. "Yes" starts the work and authorizes a
   later non-forced push and a Ready PR awaiting merge after `closing-review` and
   the PR-opening checks pass; the user is asked before the merge. "Yes, and
   merge once it passes" also merges without asking again once review, acceptance
   testing and checks pass, so the user sees the acceptance test report after the
   merge. It still stops when an Acceptance condition or flow has not passed, or
   the change affects existing data. Say the user may opt out before
   the PR is opened. Send this message, then ask for the yes and any choice with
   the host's question tool when it is available; otherwise end the message with
   that question. The question itself states what is being decided and what yes
   leads to, both answers and any sampled scope included, because a dialog may
   hide the message.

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
   and its body **must contain the `needs-design:` line verbatim**, which
   the checker compares.
3. Verify: `"${CLAUDE_PLUGIN_ROOT}/scripts/loom-python" --repair intent docs/loom/intent/<change-id>.md`
   Fix what it names and re-run until it exits 0.

**On "no" or a correction:** rewrite the intent, restate again. Rounds are
unlimited; guessing is not.
