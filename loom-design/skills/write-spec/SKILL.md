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

Read `references/station-summary.md` for the station summary.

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

<!-- gate: write-spec.product-visible-behaviour-confirmed-before-review -->
Apply the semantic-boundary rules in this block, for an engineering spec too.

Preserve the exact count, order, and `→ Acceptance #<n>` mapping from the
confirmed intent. A continuing observable result may use temporal language:
keep the original action as the `WHEN` trigger and put subsequent effects in
its response. Do not invent a named state, lifecycle, storage, or persistence
mechanism to explain it.

Treat the intent's Out of scope as not designed, not implemented, and not
verified in this change. Do not promote Out of scope into a claim that the
capability does not exist, is prohibited, irreversible, or one-way.

Do not invent an interface, control, or status presentation the confirmed
intent did not authorise. When it authorises a surface, still give it the four
variants `references/ui-flows.md` requires where they apply; when a variant's content is
unsupplied, mark an `Open question:` on its UI flows line instead of
inventing it. Settle it from existing evidence first. For an engineering spec,
which skips decision point ②, settle missing variant content from evidence.
<!-- /gate -->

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
  identifier rules — authored, contiguous from 1 — are in
  `references/spec-forms.md`. One line of the worked example:

  ```
  REQ-2 — Due date on the list
    WHEN the user opens the list, the app shall show each task's due date
    beside its title → Acceptance #2
  ```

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
  `N/A` form are in `references/ui-flows.md`.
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
carries ten completeness questions for checking your own spec.

## Step 3 — Decision point ②, product changes only

This station makes **one** stop, and only for a product change; the user is
asked once more only if the review changes the spec they confirmed. Nothing
about how the work is split, reviewed or verified is ever put to the user, at
this station or any other.

Engineering changes skip this step entirely: no stop, everything below the
Requirements `agent-decided`, reasons written down, and the user can overturn
any of it later.

For `kind: product`, read `references/product-confirmation.md` in full and
follow it before Step 4.

<!-- gate: write-spec.product-visible-behaviour-confirmed-before-review -->
**A product spec does not reach a required review or planning before the
user has confirmed its visible behaviour.**
<!-- /gate -->

## Step 4 — Commit, conditionally review, hand off

**Record every question you asked**, as `{decision_point, text, type}` with
`type` one of `what` / `behaviour` / `done` / `consequence`. The spec has
no section for this list and inventing one would put a second schema next
to the contract's. The canonical carrier is the plan's `## Questions asked`
section. Carry the list forward **verbatim in your hand-off message** in item 4
below, together with anything `capture-intent` handed you, and say it belongs
in that section.

1. Commit the spec with the message `docs(loom): spec <change-id>`.
2. If `pre-build-review: required`, dispatch one fresh-context
   **`loom-code:reviewer`** yourself with lens `spec+adversarial`, the
   spec commit's parent (`<spec-commit>^`) as `reviewed_sha`, and the intent
   and spec as ground truth. You are not the reviewer; do not dispatch an acceptance tester, a
   separate adversary, or `finalize-review`. If it returns NEEDS_REVISION,
   close each finding, commit, and send only those fixes back to that
   reviewer.
   Once it passes, present a product spec changed since its confirmation
   once more, as in Step 3, and commit the new confirmation line on "yes".
   If the user corrects it, have that reviewer pass the correction before you
   present it again. An unchanged spec keeps its confirmation; continue.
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
