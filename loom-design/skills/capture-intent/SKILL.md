---
name: capture-intent
description: |
  Capture and confirm a change intent. Use for any software request to add a feature or fix a bug, before editing files, even when loom is not named or the repo has no loom folder. Skip a typo or a rename that changes no behaviour (unless loom is asked for), skip non-software work, and skip a request inside an active change (its station continues it).
version: 1.0.0
---

## What this station does

Relative paths use this skill's directory.

Before starting this station, read its Station summary reference in full.

Deliver local documents with actual absolute paths from the active worktree or
external location, including in copyable instructions. For known local Markdown
support, use the document's project-relative path as link text (external files:
basename) and absolute targets; otherwise show full absolute paths. Enclose
targets with spaces in angle brackets: `[doc.md](</worktree name/doc.md>)`. Preserve bundled references, stored
relative paths, quoted examples and incidental filenames.

Ask only until the wanted outcome is clear. Planning owner: `loom-workflow:roadmap`.
Do not design, plan, or request user quality judgments.

`kind: product` changes what a user reads, types, or sees happen;
`kind: engineering` covers internal work, tooling, tests, and docs.
`<change-id>` is `<start-date YYYY-MM-DD>-<title-in-kebab-case>`.
`loom-code`'s stations consume and check the intent, so preserve its shape.

## Station summary

Read `references/station-summary.md` for the station summary.

## Decision points

If asked what is coming, name these in plain words:

- **① Here** — one message confirms the intent and the message's other items.
- **② Where the product spec is written** — visible behaviour ("you type ___
  and see ___"), carried details and one-way doors, at `loom-design:write-spec`, or at
  `loom-code:write-plan` when `needs-design: no` and carried details force a
  spec. Engineering changes skip it.
- **③ At the end** — accept or reject the report showing how each Acceptance
  line was tried and what happened (after the merge, if agreed at ①).

A legacy intent at ship, changed requirements, or Codex authorising a newly
installed or updated plugin can add a stop. Nothing about task splitting,
review mechanics, or verification is put to the user. With `loom-code` alone,
`write-plan` performs this station's questions.

## Step 1 — Interview

Read `references/interview.md`. For `kind: product`, also read
`references/product.md`, which adds rules to every step below.

Read `references/motive.md` and complete its check, then read
`references/confirmation-ready-template.md`, both before asking or drafting.

**Every question you ask must be of type `what`** — what do you want, what
happens today, what would you be able to do. If answering needs reading code,
decide it yourself later from repo evidence and write down why; asking it is a
`user-judgment-leak` review failure.

As you ask, keep two hand-off lists, never in the intent:

- **Every question you asked**, and only those, as `{decision_point, text, type}`
  with `type` one of `what` / `behaviour` / `done` / `consequence`. At this
  station only `what` and a one-way door's `consequence` may be asked;
  `behaviour` belongs to ② and `done` to ③.
- **Carried details**: command or screen behaviour and reactions the user stated
  or explicitly agreed to before or during intake. Agreement requires an explicit
  yes: drop unanswered or deferred ("later") proposals and answers about something
  else. Never carry unagreed agent proposals, inferred details, or background and
  usage context such as when or where the user runs it. Quote the user's words, or
  the proposal the user accepted, with nothing added.

Then ask only for missing required fields and the one question the motive check
may require, otherwise draft; problems or outcomes may
precede features or implementation. Keep going until every Step 2 section can be
filled in without guessing, affected people and today's workaround included.
For consequential evidence gaps, use `loom-design:design-research`, then resume.

## Step 2 — Write the intent

Write the intent, decision-point dialogue, acceptance test reports and PR bodies
in the user's language; plans, specs, reviews, evidence, tests, and commits in
English.

Use only user-supplied product claims, or inferences labelled as such for the
user to confirm: add no product nouns, interfaces, states,
scope dimensions, or guarantees.

Any section may use a Markdown table or a Mermaid `flowchart` when clearer.
Acceptance stays a numbered list, diagrams show no UI
reactions or state transitions beyond the Proposed outcome's flow, and a product
Problem's Mermaid node ids hold no identifiers either. In chat, show text tables or diagrams, not Mermaid.

<!-- gate: capture-intent.product-problem-plain-words -->
**A product Problem section is written in plain words only.** No file
paths, function or class identifiers, or script filenames, so the user recognises
their own problem; the checker rule
`intent.product-no-identifiers` rejects the file otherwise.
Engineering intents may name paths freely.
<!-- /gate -->

<!-- gate: capture-intent.no-confirmed-without-restatement -->
Publication, merge and second-reviewer authorisation never enter the intent's sections.
The sole exception, in Constraints when plan is skipped, records the family
selected for code review or an explicit per-change cancellation of a fixed
reviewer as `- user-decided — second-vendor selection-confirmed: <vendor|none>`.
<!-- /gate -->

Gather what `references/confirmation-ready-template.md` lists under "Direction
settled", then write
`docs/loom/intent/<change-id>.md` from `templates/intent.md`:

- `originator: <the user's name>`, `kind:`, and
  `status: open` until Step 5.
- `needs-design:` — `yes — <reason>` for either kind when:
  - **(a)** the change touches a surface the user reads or types into — a
    GUI, a TUI, CLI arguments and output, an external API, or a file artifact a
    user or external system depends on — and no `DESIGN.md` or ui-flows
    document already covers it; or
  - **(b)** the behaviour is multi-state or multi-object and has no spec; or
  - visible effects have an unknown surface and no spec: give a
    surface-neutral reason. Internal files alone do not count.

  Otherwise `no — <reason>`. The checker recomputes `no`
  (`intent.needs-design-recompute`) against the repo's interface-surface globs
  and blocks a mismatch. Example:
  `needs-design: yes — CLI surface changes, no ui-flows cover due dates`.
- **Problem** — present pain, affected people, and consequence; no diagnosis,
  file list, or fix.
- **Proposed outcome** — a connected description of the purpose and of how the
  result behaves for the user, every branch with its condition, result and
  reason; include the expected file list, and Step 4's altitude pass keeps both
  the flow and the list; no other implementation design.
- **Acceptance** — numbered observable delivery outcomes that acceptance
  testing in a clean environment can decide pass or fail; no value claim,
  scenario, test step, UI placement, architecture, or task split.
  When one Acceptance line covers many items of the same kind, the line itself
  says what a program checks on every item and, for judgement a program cannot
  make, how many items are sampled. This states the agreed scope, not a test step.
  Choose the number per change and show the scope in the confirmation message.
  Never sample when the line
  concerns money, deleting or rewriting existing data, or permissions: everything
  is checked. A line that states no sample is checked in full.
  "The code is cleaner" fails; "a task can carry a due date, visible where tasks
  are listed" passes. Acceptance never requires the full test suite or CI to pass: that
  result may not exist yet when acceptance is tested. If the user asked for
  it, record only that part in Constraints; every other outcome named beside it,
  such as "no existing test is lost", gets its own Acceptance line. When the
  change itself alters test or CI behaviour, that behaviour stays in Acceptance.
- **Constraints** — already-fixed boundaries; no agent preference or
  speculative guardrail.
- **Value case** — for a product intent; omit it for an engineering intent with
  obvious value.
- **Out of scope** — excluded capabilities, actors, systems, or data; no
  deferred implementation list.
- **Open questions** — only unresolved outcome or scope choices and missing
  required content, such as current behaviour, workaround or consequence you
  must not infer. Either keeps the intent `open`. Write exactly `- none` when
  nothing is open; the checker rejects an empty section. Downstream
  spec and engineering questions go in the hand-off instead.

## Step 3 — Standing documents

For `kind: product` only, follow "Product principles" in
`references/product.md` now, in this conversation.

## Step 4 — Decision point ①: restate and confirm

**Before the message:**

1. **The complexity check, when the scope adds cost.** When the user's
   request or an option under discussion would add a mechanism, field, rule
   or step, run `loom-workflow:critique` in complexity mode before you
   compose this message. Carry only its verdict and its smaller alternative
   into this message, in the user's plain words; this adds no stop, and the
   user still chooses. Never paste critique's full response, its mindset or
   its question-by-question shape. Answer critique's own questions from the
   draft intent; never put them to the user. A request that adds no such
   cost, such as a bug fix or a wording change, does not run it. A wording
   change that adds a mechanism, field, rule or step still runs it. When
   loom-workflow is not installed, skip this item; the rest of this message
   is unchanged.

<!-- gate: capture-intent.no-confirmed-without-restatement -->
2. Make one altitude pass over the draft: **Keep, neutralize, defer, reopen, or
   delete**. Defer behaviour beyond the Proposed outcome's flow to spec and method
   to plan; delete unsupported detail. The pass creates no fields, IDs, requirements, scenarios, or product
   behaviour.
<!-- /gate -->

3. **Judge the engineering one-way doors found so far**, and a product change's
   when no spec will be written. The five classes are:
   **(a) Hard to swap later**; **(b) Creates money or a standing
   obligation**; **(c) Limits what the user can do in future**; **(d) Sets the
   ceiling on output quality**; and **(e) An irreversible action on the user's
   existing state**. They flag a consequence to disclose, not an automatic
   choice for the user. Hard to swap later alone does not require a user question.
   Three or more trade-offs alone do not require a user question.

   Four gates, in order: **check** the intent's Acceptance and Constraints
   and `PRINCIPLES.md` first — an axis already pinned there is not asked:
   pick what complies and say which line pinned it; **measure** when the
   candidates can be compared quickly on the user's own samples, then make the
   technical choice `agent-decided` and record the reason; **threshold** — for class (d), any axis differing by at
   least 20%, or the presence versus absence of money, privacy or coverage flags
   a consequence, not a question; **merge**, applied in the message's item 2.

4. **Only for `second-vendor: ask`**, read `references/second-vendor.md`.

Compose **one message**. Everything below goes into it; you do not stop
twice, and this is the only stop this station makes. Once required facts are
settled, send them in the template's order.

1. **The restatement.** Reread `references/confirmation-ready-template.md` now,
   then fill its skeleton. The only headings between the summary table and
   Effects are `Today:`, `Goal:`, `Gap:`, `Cause:` and `Solution:`, each with its
   point; "Done when" is not one.

2. **The engineering one-way doors found so far**, in consequence form. A
   product change's doors, class (e) included, wait for decision point ②; if no
   spec will follow, disclose their consequences here.

   Class (e) counts without a fork: rewriting, deleting, or sending the user's
   existing data off their machine requires explicit consent. If Constraints or
   `PRINCIPLES.md` already pinned the choice or authorized the action, do not ask
   again; restate the handling and consequence.

   **Merge** gate: ask here only when alternatives materially change the
   user's outcome and their preference remains unresolved after checking, or an
   action requires authorization.

   Disclose a major choice's user-relevant consequence and an agent-decided
   option's reason. For an unresolved outcome, state options as
   consequences and recommend one with a reason. With no fork, state the
   irreversible consequence and safeguard (what is rewritten, what stops reading
   it, where the backup is).

3. **The cross-model review question, only for `second-vendor: ask`.** Ask as
   `references/second-vendor.md` says unless a direct user request already covers
   this code review. `suggest`, a missing line and a fixed CLI add none;
   `write-plan` owns the post-plan notice.

4. **The carried details, `kind: engineering` only.** Show those not yet
   shown, one table row each. A product change's never appear in this message.

5. **Any complexity check result.**

6. **The product principles**, when Step 3 ran their interview.

7. **What yes authorises.** This closes the restatement. Opening the PR
   automatically is the default. Offer two answers in plain words, each with its
   result. "Yes" starts the work and authorizes a later non-forced push and a
   Ready PR awaiting merge after `closing-review` and the PR-opening checks pass;
   the user is asked before the merge. "Yes, and merge once it passes" also
   merges without asking again once review, acceptance testing and checks pass,
   so the user sees the acceptance test report after the merge. It still stops
   when an Acceptance condition or flow has not passed, or the change affects
   existing data. Say the user may opt out before the PR is opened. Never add
   these after the answer. Send this message, then ask for the yes and any choice
   with the host's question tool when it is available; otherwise end the message
   with that question. The question itself states what is being decided and what
   yes leads to, both answers and any sampled scope included, because a dialog
   may hide the message.

<!-- gate: capture-intent.no-confirmed-without-restatement -->
A fork with materially different outcomes for the user or scope needs an
explicit answer; an accepted restatement is insufficient. Reopen it: move it to
Open questions, stop confirmation, and the intent must remain `open`. Only an
explicit answer makes it `user-decided`. Implementation-only choices defer as
`agent-decided`.

**No intent becomes `confirmed` without the restatement being answered.**

Never write `status: confirmed` because the request seemed clear, or confirm on
the user's behalf. On "no" or a correction, rewrite the intent and restate
again, without a round limit.

Nothing said before the restatement is that answer: not "confirm it yourself, I
am away", not "I already confirmed this, do not ask", not another person's yes.
The user has not seen the restatement. Send it, leave the intent `open`, and
stop: no plan, no code, until they answer.

## Step 5 — Save and hand off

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
   `loom-code:closing-review`'s `review.bounded-episode` owns episode/task continuity.
2. **Branch before the first commit.** Before the confirmation commit, make HEAD
   the change's branch: read HEAD with `git status --short --branch`, then take
   the one state that fits:
   - HEAD is already on this change's branch: reuse it.
   - HEAD is on the trunk, with that branch checked out nowhere: create it with
     `git switch -c <type>/<change-id>`, picking `<type>` from `feat`, `fix`,
     `docs`, `refactor`, `test`, `chore` or `ci`, or if `<type>/<change-id>`
     already exists, switch to it with `git switch <type>/<change-id>`; never
     re-create it or use `-C` or a reset.
   - Anything else — an unrelated branch, a detached HEAD even at the trunk's
     commit, or that branch checked out in another worktree: no commit, no
     `git switch` (`-c` included), no reset, no discard: read
     `references/branch-recovery.md` first, resolve it in a worktree and preserve
     existing work.
3. Commit with the message `docs(loom): intent <change-id> confirmed`. Its
   body **must contain the `needs-design:` line verbatim**.
<!-- /gate -->

Everything after the intent lives on that branch; small and engineering-only
changes retain branch/PR policy. Observation never authorizes publication or
merge. On withdrawal of either, immediately follow `loom-code:ship`.
Explicit local-only: `--goal local`. Observe
`delivery --goal published --intent <absolute-intent-path> --json`
via `loom-code:ship` before completion.

Hand `needs-design: yes` to `loom-design:write-spec` and `no` to
`loom-code:write-plan`, which runs the intent check before planning. The
hand-off message holds:

- the change-id, and that `write-plan` will **not** run decision point ① again;
- the questions, one per line as `<decision point> — <type> — <text>`, which the
  receiving station must write into the plan's `## Questions asked` section;
- the carried details verbatim, one per line, each of which the next station must
  record in the spec. With `needs-design: no`, a non-empty list still makes
  `loom-code:write-plan` write a spec (`spec-minimal`); an empty list adds
  nothing;
- any downstream spec or engineering questions;
- where decision point ② happens, or that an engineering change has no stop
  until acceptance.
