# Decision point ①: restate and confirm

Loaded by step 3 of `../SKILL.md` when the intent's `status:` is not already
`confirmed`. Relative paths here are relative to this file's directory; step
numbers are that SKILL.md's. `${CLAUDE_PLUGIN_ROOT}` is substituted by Claude
Code; on any other host substitute `<loom-code>`, the directory three levels
above this file.

`kind: product` changes what a user reads, types, or sees happen;
`kind: engineering` covers internal work, tooling, tests, and docs.

**Write down every question you asked.** Keep a running list from this
point (every question put to the user at ①, and at ② if you run it here)
as `{decision_point, text, type}` with `type` one of `what` / `behaviour` /
`done` / `consequence`, for the plan's `## Questions asked` section.

**Keep a carried-details list**: only what the command or screen does or
how it reacts, and only what the user stated or answered with an explicit yes.
A proposal left unanswered, deferred, or answered about something else is
dropped; so are inferred detail and background or usage remarks. Quote the
user's words, or the proposal they said yes to, with nothing added. It never
enters the intent file.

**Earlier decisions.** Look up earlier decisions on the parts the request names,
the way step 5's **Forks you decided yourself** says: one can change the file
list below, and a question about replacing one can join the message. Step 5
covers files found later.

**Expected file list.** Before writing the intent, list the files expected to be
added, modified and deleted, each with its purpose and what this change does in
it. Label it an estimate from the repository's current state; say plainly what
cannot be determined yet, and say so when nothing is deleted. The change's own
records (intent, plan, reviews) count too. Those records, version-only files and
script-generated files may each share one row that names them all. A later
difference in files needs no new confirmation unless the outcome for the user
changes.

Any intent section may use a Markdown table or a Mermaid `flowchart`;
Acceptance stays a numbered list, diagrams stay at intent altitude (no UI
reactions or state transitions beyond the Proposed outcome's flow), a product
Problem holds no identifiers (Mermaid node ids included), and chat shows text
tables or text diagrams, not Mermaid.

<!-- gate: write-plan.no-plan-without-confirmed-intent -->
When this station performs code-only intake, use the same capture boundary:
ask only for missing required-field content, never a fixed intake question
quota; existing decision points remain unchanged.
Keep publication authorisation out of intent sections and in the intent's
`publication:` frontmatter line. Follow Planning policies for authorization
records. Preserve only actual questions for this plan's `## Questions asked`
section.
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
Choose the number for each change, and show the scope in the confirmation
message so the user confirms it with the intent. Never sample when the line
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
Complete the code-only altitude pass before confirmation. A material outcome
or scope fork needs an explicit answer; accepting the restatement is
insufficient; reopen means move it to Open questions, stop confirmation, and
the intent must remain `open`.
<!-- /gate -->

**Before composing the message:**

- Load `one-way-door.md`; it decides what is disclosed and what is asked.
- Follow Planning policies in the entry.
- Mark what you added rather than the user `(agent added - confirm)`, written in
  the user's language, in the table, the flowchart or one short sentence; never
  present an inference as the user's words.
- Follow the existing visualization skill when available.

**Every question in the message must be one of three types, or the
consequence form for an unresolved user outcome or authorization**, and you check the list before
sending:

- what do you want (the restatement),
- what will you see (visible behaviour — product only, and it belongs to
  decision point ②),
- did it work (acceptance — decision point ③),
- or the consequence form for an unresolved user outcome or authorization.

A question that fits none is not the user's decision. If answering requires
reading code, follow repository precedent, decide it yourself, and record the
reason as `agent-decided`.

The closing-review station has a dimension for exactly this, `user-judgment-leak`,
and it returns NEEDS_REVISION when it finds one. Ask nothing about spec
quality, task splitting, or review verdicts.

Compose **one message**. Everything below goes in it, in this order; you do
not stop twice.

1. **The restatement.** Only when required facts are settled; if any are
   missing, continue the existing interview without asking for confirmation.
   Use only supplied or evidenced facts, requirements, boundaries and
   guarantees; do not infer unspecified restrictions from goals or examples. For
   example, "results may differ" does not mean "the method cannot change"; do
   not copy example facts. Preserve supplied ordering and conditions that affect
   acceptance. Keep sections proportionate and avoid repetition. Outside the
   expected files, avoid paths, identifiers, and mechanism names unless needed to
   understand the request.

   Cover what is needed in the user's plain language, in this order, omitting
   empty parts:
   - **Purpose.** Background and current direction, then current problem and
     impact; connect known, necessary project or function context and supplied
     facts: <person> faces <problem>; this change enables <outcome>.
   - **Before and after.** What changes, as a table or text frames; label before
     and expected after inside each frame and align the frame edges on every line.
   - **How it will work.** Whenever the resulting behaviour has a decision or a
     loop, explain the complete logic from start to end, every branch with its
     condition and its result. The before/after comparison never replaces this.
     Two or more levels of decision, or a loop: a text flowchart, split into
     named charts when too long to read, every branch kept; one level: a compact
     table; no branch: skip this part.
   - **Expected files.** The expected file list above, as a table.
   - **Scope and acceptance.**

2. **The engineering one-way doors found so far**, in consequence form, per
   `one-way-door.md`. A pinned user choice is not asked again unless new facts or
   needs are shown to defeat its reason. Ask for an
   unresolved outcome preference only when alternatives materially change what
   the user receives, or for missing authorization. A class (e) action
   on the user's existing data needs explicit consent even when there is no
   fork; when the user already authorized it, do **not** ask again, but restate
   the handling in consequence form in this same message ("this will rewrite
   your ___, I am doing it the way you said: ___"). A product change's
   unresolved outcome or authorization questions are asked at decision point ② of
   the station writing its spec (`write-spec`, or this station, step 4). They are
   asked in this message instead when no spec will be written; a spec written
   later does not ask them again at ②.

3. **Applicable policy questions** from Planning policies. Include only required
   questions, using the specified interface or fallback.

4. **The principles interview**, if step 2 demanded it.

5. **The carried details, `kind: engineering` only.** Show them as a table,
   one row per detail in the user's language, confirmed by the same yes; no
   extra stop. With an empty list, no table appears. A product change shows
   them at decision point ② of the station writing its spec — `write-spec`,
   or this station (step 4). A product change's carried details never appear
   in this message.

6. **What the user is confirming.** This closes the restatement. For the current
   contract, opening the PR automatically is the default. Say explicitly that
   answering yes authorizes a later non-forced push and a Ready PR awaiting merge
   after `closing-review` and the PR-opening checks pass, while merge remains a
   separate decision, and that the user may explicitly opt out before the PR is
   opened. Send this message, then ask for the yes and any choice with the host's
   question tool when it is available; otherwise end the message with that
   question. The question itself states what is being decided and what yes leads
   to, any sampled scope included, because a dialog may hide the message. Write
   `publication: automatic — authorized <date> by <name>` only after that
   informed yes; an opt-out leaves the field absent.

**On "yes":**

1. Write `status: confirmed <date>` into the intent. When the confirmed
   restatement explicitly authorizes automatic publication, also write
   `publication: automatic — authorized <date> by <name>`; never derive it
   from status or prose.
   After all confirmed intent frontmatter, including `publication:`, is written,
   replace the template's `intent_confirmed_sha: <sha7>` with
   `intent_confirmed_sha: <computed-sha>`, using the output of
   `grep -v -e '^status:' -e '^intent_confirmed_sha:' <intent> | git hash-object --stdin`.
   This hashes the confirmed intent excluding its status and pin lines.
   Changes require reconfirmation with matching pin; byte-based
   confirmation does not establish a substantive requirements change;
   closing-review's `review.bounded-episode` owns episode/task continuity.
2. Commit it on the change branch, branching first per SKILL.md's
   **Branch before the first commit** rule. The message is `docs(loom): intent <change-id> confirmed`,
   and its body **must contain the `needs-design:` line verbatim** — the
   checker compares the two strings character for character.
3. Verify: `"${CLAUDE_PLUGIN_ROOT}/scripts/loom-python" --repair intent docs/loom/intent/<change-id>.md`
   Fix what it names and re-run until it exits 0.

**On "no" or a correction:** rewrite the intent, restate again. There is no
limit on rounds here; there is on guessing.
