---
name: write-spec
description: |
  Write a design spec from a confirmed intent. Use for a requested spec or a needs-design: yes intent without one.
version: 1.0.0
---

## What this station does

Relative paths in this document are relative to this skill's own directory.

Deliver local documents with actual absolute paths from the active worktree or
external location, including in copyable instructions. For known local Markdown
support, use the document's project-relative path as link text (external files:
basename) and absolute targets; otherwise show full absolute paths. Enclose
targets with spaces in angle brackets: `[doc.md](</worktree name/doc.md>)`. Preserve bundled references, stored
relative paths, quoted examples and incidental filenames.

An intent already exists and the user has already said yes to it. You turn
it into one file — `docs/loom/<change-id>/spec.md` — that says what the
change must do, what you decided and why, and, when there is an interface,
what the user will see. For a product change you read two of its sections
back to the user in plain words and get a yes. High-risk specs then get one
independent pre-build review; routine specs proceed directly to planning.
You never ask the user to grade the spec, and you never plan the work.

## Artifact vocabulary

**Vocabulary you need.** `kind: product` means the user-visible behaviour
of a product changes — what someone using it reads, types, or sees happen;
`kind: engineering` is everything else. A **decision point** is one of the
few places the flow stops for the user: ① at the intent, ② here, ③ at
acceptance. `<change-id>` is `<YYYY-MM-DD>-<slug>`, and the intent file is
`docs/loom/intent/<change-id>.md`.

`loom-code`'s stations consume and check these file formats; this station
is one good way to produce them. The shapes below are not negotiable.

## Station summary

| station | artifact | who decides | checker | checkpoint |
|---|---|---|---|---|
| capture-intent | intent — `docs/loom/intent/<change-id>.md`; `PRINCIPLES.md` and `DESIGN.md` at the repo root are side outputs of the tools it calls | user — decision point ① | `intent.schema`, `intent.product-no-identifiers`, `intent.needs-design-reason`, `intent.needs-design-recompute` | N/A |
| write-spec | spec — `docs/loom/<change-id>/spec.md` | user — decision point ②, product only; agent declares pre-build risk | `intake.confirmed`, `standing.product-principles-reject` | `required`: one independent `spec+adversarial` reviewer, no independent acceptance testing; `not-required`: none |
| write-plan | plan — `docs/loom/<change-id>/plan.md` | agent-decided (runs ① itself when loom-design is absent) | `intake.confirmed`, `intake.confirmed-behavior`, `intake.spec-ready`, `intake.test-case-pair` | a fresh `plan`-lens reviewer checks for a simpler shape before Build; invokes the required spec review only when it authored the spec |
| build | diff — commits on the change branch | agent-decided | task and integration tests; at the end of Build, an independent adversary's committed adversarial programs and the complete package suite, which must pass before hand-off | no formal review during Build; one closing review follows completed functional work |
| closing-review | generated `docs/loom/<change-id>/attestation.json`, plus an acceptance test report when needed | fresh-context reviewers; reviewer count comes from the installed Review policy | reviewers see only content that passed Build's checks; `finalize-review` executes the package suite and adversarial programs again on committed content | branch end, or again only after functional content changes |
| ship | diff / PR — the pushed change branch and its pull request | automatic for canonical intent authorization; one user decision for a legacy intent; merge is separate | `push.contextual-body` and `publish.preconditions`; the verification status is disclosed, not a refusal; no functional replay | before push; publication-only fixes reuse matching evidence |
| maintain | intent — a fresh `docs/loom/intent/<change-id>.md` | agent (dedupe is mechanical) | `intent.schema`, `intent.needs-design-reason`, `intent.needs-design-recompute`, `intent.product-no-identifiers` on a new intent | before hand-off to write-plan |

## What you will be asked, in plain words

This station makes **one** stop, and only for a product change:

1. **"You type ___ and you see ___"** — decision point ②. I read back the
   Requirements and the UI flows in your own words, one sentence per
   operation, led by a table or text diagram when a flow has parallel cases or
   branches, and you say yes or correct me. There is no limit on how many
   sentences; there is a limit on what they may be about.
2. **Any choice that is expensive to undo**, folded into that same message
   as a consequence — never as jargon, never as an extra stop. One already
   asked when your intent was confirmed is not asked again.

An engineering change is not stopped here at all: everything below the
Requirements is decided by me, with the reason written down, and you can
overturn any of it later. Nothing about how the work is split, reviewed or
verified is ever put to you, at this station or any other.

## Step 1 — Intake

Read the intent's `status:` line. Unless it reads `confirmed <date>`,
**stop**: an intent nobody has agreed to is not yours to spec; send it back
to `loom-design:capture-intent`.

Before Step 2 writes the spec, make HEAD this change's branch as
`loom-design:capture-intent`'s branch rule says — on any move to another
worktree, move every uncommitted file this change produced there first, so
the spec is written on the change branch.

Then read what exists, because each one changes what you write:

- **`PRINCIPLES.md`** — its `## Non-negotiables` are constraints, not
  advice. Use non-negotiables to constrain requirement content and Design
  decisions. Preserve confirmed Acceptance order and mapping when applying
  those constraints. Any Design decision that would breach one is not a
  fork you get to pick — say which line pinned it.
- **`DESIGN.md`** — the vocabulary and components the UI flows are written
  in. Name the components it names; do not invent a second word for a
  thing it already calls something.

For consequential project-domain terms, reuse the meaning settled in the intent and relevant existing glossary. Validate the meaning against current behavior and express edge cases in the requirements or flows that serve the confirmed Acceptance. If definitions conflict or a new outcome choice is needed, surface the conflict; do not silently redefine a term or expand the confirmed intent. Do not create a glossary merely to write a spec.

For a `kind: product` intent, if `PRINCIPLES.md` lacks a
`ratified-by: <name> <date>` line or a `## Non-negotiables` section with at
least three items, **stop** and hand back to `loom-design:capture-intent`;
never write `ratified-by:` yourself. Otherwise a missing standing document
never blocks this station; write from what exists.

## Step 2 — Write the spec

When a behavior or design choice depends on a consequential evidence gap,
identify the pending decision and use `loom-design:design-research` as needed.
Reuse adequate evidence directly; return findings or uncertainty to this spec
without reopening confirmed goals, expanding scope or advancing decision point ②.

Write `docs/loom/<change-id>/spec.md` from `templates/spec-minimal.md`.
Every section is required —
`N/A — <reason>` is an answer, silence is not.

The spec is written in English, and each `REQ-<n>` line is one of the five
EARS forms (`WHEN <trigger>, the <system> shall <response>`, `WHILE
<state>`, `WHERE <feature>`, `IF <condition> THEN`, or the plain `The
<system> shall <response>`), keeping its `→ Acceptance #<n>` suffix;
decision point ② below is still presented to the user in the user's
language, since it is spoken to them rather than read by a checker.

- **`intent: <change-id>@<sha>`** — the sha of the commit that confirmed
  the intent, not of HEAD. It is the version of the ask this spec answers.
- **`pre-build-review: required|not-required — <reason>`** — write
  `required` when the change affects security or privacy, irreversible data,
  a public contract, cross-system architecture, or materially ambiguous
  requirements. Otherwise write `not-required`. This is agent-decided and
  does not create another user stop; the branch-end reviewer recomputes risk
  from the diff independently of this declaration.
- **`## Requirements`** — `REQ-<n> — <name>`, then one sentence of
  obligation ending `→ Acceptance #<n>`. One requirement per Acceptance
  line, in that order; do not merge two. Each must be provable by someone
  who has never seen the change: "the list shows the due date next to each
  task" is provable, "due dates are handled correctly" is not. The
  identifier rules — authored, never renumbered, never reused — are in
  `references/spec-forms.md`. One line of the worked example:

  ```
  REQ-2 — Due date on the list
    The list shows each task's due date beside its title → Acceptance #2
  ```

  Apply the semantic-boundary rules in the confirmation gate below.

- **`## Design decision`** — what you are doing, what you are not, and
  why. Every fork you resolved yourself carries one sentence of reason and
  the tag `agent-decided`; every one-way door the user answered carries
  their answer and the tag `user-decided`. Never shown to the user.
- **`## Alternatives considered`** — what you rejected, one line of reason
  each. A spec with no rejected alternative usually means you found one
  design and stopped.
- **`## Current state evidence`** — five lines, each with a path and an
  anchor in this repo: Forward (where the flow starts today), Reverse (who
  calls it), Error (how it fails today), Data (what shape the data has),
  Boundary (where this change stops). For greenfield, say so on the line —
  `Forward: N/A — nothing exists yet` — rather than deleting it.
- **`## UI flows`** — every operation and the system's reaction, in the
  user's words. Grammar, the four variants every surface owes, and the
  `N/A` form are in `references/ui-flows.md`. Apply the gate below before
  presenting them.
  For a shared editable diagram, use `loom-workflow:loom-interactive-diagram`.

**Carried details.** Read the carried-details list from `capture-intent`'s
hand-off and record each item in the spec: a visible flow or reaction as a UI
flows line, anything else as a clause on a Requirement line — the two parts
decision point ② shows. That clause goes on the Requirement line of the
Acceptance line the detail serves, never a new REQ. Only an engineering change may put one on a Design
decision line instead. Record only what the list or the intent holds; an agent proposal the user did
not agree to is not recorded. For a product change, decision point ② shows each
of them as part of the read-back, in behaviour words.

Forms: reference `references/spec-forms.md` before reaching for a table, a
state list or a diagram — it says which shape carries which content, and
carries the ten completeness questions the closing-review station's
design-conformance lens will ask you anyway.

## Step 3 — Decision point ②, product changes only

Engineering changes skip this step entirely: no stop, everything
`agent-decided`, reasons written down. For `kind: product`, compose **one**
message.

<!-- gate: write-spec.no-design-decision-shown-to-user -->
**Nothing from `## Design decision` down is ever shown to the user.**
Requirements and UI flows only. Alternatives, evidence and the mechanism
of the change are not theirs to judge, and putting them in the message
turns a behaviour confirmation into a quality review the user cannot do.
<!-- /gate -->

1. **The behaviour, one sentence per operation**, from the UI flows:

   > 你下 ___ 會看到 ___；___ 的情況會 ___。對嗎？
   >
   > (You type ___ and you see ___; when ___ happens it will ___. Is that
   > right?)

   When a flow has parallel cases or branches, lead with a table or a text
   (ASCII) diagram of it, then the per-case sentences. Never put Mermaid in
   this message: a terminal shows it as raw code. A short flow gets the
   sentences only.

   Then the Requirements in the same plain register — what they will be
   able to do, not what the code will contain.

2. **The one-way doors of this change**, in consequence form, in this same
   message. A one-way door is a choice that is expensive or impossible to
   undo. The classes are the same ones `loom-code:write-plan` uses:
   **(a)** hard to swap later — framework, language, database,
   authentication, hosting, package manager; **(b)** creates money or a
   standing obligation — paid services, third-party APIs needing an
   account, infrastructure to maintain; **(c)** limits what the user can do
   in future — data formats, export, platform lock-in; **(d)** sets the
   ceiling on output quality — model, algorithm or data source, when candidates
   differ on an axis the user feels (accuracy, speed, cost per run,
   coverage, privacy); **(e)** an irreversible action on the user's
   existing state — rewriting or deleting their data in place, changing a
   file format with no backup, sending their data off their machine. These
   classes flag consequences to disclose, not automatic user questions.
   Hard to swap later alone does not require a user question. Three or more
   trade-offs alone do not require a user question. Rewriting, deleting, or
   sending the user's existing data off their machine requires explicit consent
   even when there is no fork at all. Class (e) still yields to
   the **check** gate below: when the intent's Constraints or
   `PRINCIPLES.md` already pin how that existing data is handled and authorize
   the action, do **not**
   ask — restate the handling in consequence form inside this same message
   ("this will rewrite your ___, I am doing it the way you said: ___"), so
   the user sees it without being stopped for it. A one-way door, class (e)
   included, already answered at decision point ①, because no spec was going to
   be written then, is not asked again at ②.

   Four gates, in order: **check** the intent's Acceptance and Constraints
   and `PRINCIPLES.md` first — if the choice is already pinned there, do not ask again;
   you pick what complies and say which line pinned it; **measure** first
   when the candidates can be compared quickly on the user's own samples,
   then make the technical choice `agent-decided` and record the reason; **threshold** — for
   class (d), any axis differing by at least 20%, or the presence versus
   absence of money, privacy or coverage flags a consequence, not a question;
   **merge** — only an unresolved user outcome or missing authorization is asked at ②:
   ask when alternatives materially change the user's outcome and the user's
   preference remains unresolved after checking, or when an action requires
   authorization. Fold that question into this message.
   Never open an extra stop.

   For an unresolved user choice, the shape carries no mechanism vocabulary:

   > Option A: from then on it only runs on ___, it costs ___ per month,
   > and swapping it out means rewriting ___. Option B: ___. I suggest A,
   > because ___.

   With no fork — class (e) — the same shape states the consequence and the
   safeguard, as UI flow 4's second sentence does: "this will rewrite your
   ___ into a new format and the old program will not read it; I will keep
   a backup at ___ first. Is that OK?"

**Every question in this message must be one of three types, or the
consequence form for an unresolved user outcome or authorization**: what do
you want, what will you see (this station's own type), did it work. A
question fitting none of them is a question the user cannot answer —
"should the state live in the store or the component?" is not a behaviour
question however it is phrased. The closing-review station has a dimension
for exactly this, `user-judgment-leak`, and returns NEEDS_REVISION when it
finds one.

A technical choice that surfaces **after** this message: check existing
decisions, project evidence, tests, and applicable external sources; decide
from evidence, record the reason as `agent-decided`, and disclose material
consequences in the acceptance test report at decision point ③. Ask for an
unresolved user outcome or missing authorization when needed; continue
independent work while awaiting the answer. For classes (b), (c) and (e),
when authorization is missing, take a zero-obligation, reversible option that
touches no existing data if it meets the user's outcome. Record
`agent-decided — not authorised, took the conservative option`. If none
does, ask for the missing preference or authorization. A committing option
needs prior authorization.

<!-- gate: write-spec.product-visible-behaviour-confirmed-before-review -->
Before presenting the behaviour, preserve the exact count, order, and
`→ Acceptance #<n>` mapping from the confirmed intent. A continuing observable result may use temporal
language: keep the original action as the `WHEN` trigger and put subsequent
effects in its response. Do not invent a named state, lifecycle, storage, or
persistence mechanism to explain it.

Treat the intent's Out of scope as not designed, not implemented, and not
verified in this change. Do not promote Out of scope into a claim that the
capability does not exist, is prohibited, irreversible, or one-way.

Do not invent an interface, control, or status presentation the confirmed
intent did not authorise. When it authorises a surface, still give it the four
variants `references/ui-flows.md` requires where they apply; when a variant's content is
unsupplied, write it as an Open question for decision point ② instead of
inventing it.

**A product spec does not reach a required review or planning before the
user has confirmed its visible behaviour.** On "yes", write

```
confirmed-behavior: <date> @<spec sha7>
```

into the spec frontmatter, where `<spec sha7>` is the first seven
characters of `git hash-object docs/loom/<change-id>/spec.md` **run after
the spec's last edit and before writing this line** — it pins which text
the user actually said yes to, so a later edit is visibly a different
spec. On a correction, rewrite the spec, present it again, and recompute
the hash — there is no limit on rounds, and you never write that line on
the user's behalf.
<!-- /gate -->

**Record every question you asked**, as `{decision_point, text, type}` with
`type` one of `what` / `behaviour` / `done` / `consequence`. The spec has
no section for this list and inventing one would put a second schema next
to the contract's. The canonical carrier is the plan's `## Questions asked`
section. Carry the list forward **verbatim in your hand-off message** in step
4, together with anything `capture-intent` handed you, and say it belongs in
that section.

## Step 4 — Commit, conditionally review, hand off

1. Commit the spec with the message `docs(loom): spec <change-id>`.
2. If `pre-build-review: required`, dispatch one fresh-context
   **`loom-code:reviewer`** yourself with lens `spec+adversarial`, the
   spec commit's parent (`<spec-commit>^`) as `reviewed_sha`, and the intent
   and spec as ground truth. You are not the reviewer; do not dispatch an acceptance tester, a
   separate adversary, or `finalize-review`. If it returns NEEDS_REVISION,
   close each finding, commit, and send only those fixes back to that
   reviewer.
   If it passes, continue.
3. If `pre-build-review: not-required`, do not create a formal spec review;
   continue directly. This declaration never changes branch-end reviewer
   requirements.
4. Hand the change to **`loom-code:write-plan`**, naming the change-id and
   pasting the question list. For `kind: product`, report the user's
   confirmation at decision point ②. For `kind: engineering`, report the
   engineering exemption from decision point ②. In both cases, say that
   decision point ② is not to be run again, and that the plan itself is
   agent-decided — the user is not asked to approve it. The next stop the
   user sees is acceptance.
