---
name: write-plan
description: |
  Turn a confirmed intent into implementation tasks. Use when an intent needs a plan; also the entry for a new feature or bug-fix request when loom-design is not installed.
version: 1.0.1
---

## What this station does

Turn one confirmed intent into the smallest `docs/loom/<change-id>/plan.md`
that delivers every Acceptance line. Do **not** implement here.

Relative paths start at this skill's directory. `<loom-code>` is this plugin's
root: `${CLAUDE_PLUGIN_ROOT}` on Claude Code, otherwise two levels above this
file. Other hosts: [`references/antigravity-tools.md`](references/antigravity-tools.md),
[`references/opencode-tools.md`](references/opencode-tools.md),
`references/codex-first-contact.md`.

The default is the full flow: skip a step only when the user tells you to in
plain words (spec, plan, implementer, tdd, or `acceptance-test`,
independent acceptance testing, formerly called "blind run"); then follow
`references/skipped-steps.md`.

If the user asks what they will be asked, answer from
`references/decision-points.md`.

Before starting this station, read its Station summary reference in full.

## Station summary

Read `references/station-summary.md` for the station summary.

## Decision boundary

Implementation choices are yours. Product behaviour is the user's.

## Principles

1. **Confirmed first.** Plan only what the user confirmed. Return product gaps
   to intent work; do not invent or reinterpret behaviour.
2. **Look before deciding.** Read the code, callers, tests and past decisions
   behind each part you change. Write what you found, not what you expect. Keep
   a past decision while its reason holds; otherwise replace it everywhere and
   leave no second way.
3. **Smallest reversible shape.** Prefer removing or extending over adding.
4. **One task, one boundary.** A task owns whole Acceptance lines and one module.
   Files marks the entry other modules call, and its cases name behaviour seen
   there. Order tasks only where one needs another's result; shared symbols and
   mirrored copies count.
5. **Tests name behaviour.** Give each owned Acceptance line a case that passes
   and one that is refused or sits on the edge. Reuse existing cases. When a
   rewritten part has tests, say whether their coverage is kept, widened or
   narrowed.
6. **Every copy counts.** Search for each caller, mirrored file, registry, pinned
   text, version and document that must move with the change, and list it.
7. **Decide, record, disclose.** Decide the technical choice yourself and record
   it with its reason as `agent-decided`; record the user's answers as
   `user-decided`. Tell the user what a choice changes for them. Ask only about
   an unresolved or changed outcome, a weaker safeguard, missing consent, or a
   consequence that is hard to undo.

## Step 1 — Find the intent

Read `docs/loom/intent/<change-id>.md`. **If none exists**:

- `loom-design` is installed → tell the user the change starts at
  `capture-intent`, and stop.
- `loom-design` is not installed → after reading step 2's Planning policies, read
  `references/no-intent-interview.md` and follow it with `references/intent.md`.

<!-- gate: write-plan.no-plan-without-confirmed-intent -->
**No plan is written without a confirmed intent.** If `status:` is not
`confirmed <date>` by the end of step 3, you stop; you do not draft a plan
"provisionally" and you do not confirm on the user's behalf.
<!-- /gate -->

## Step 2 — Standing documents

```
"${CLAUDE_PLUGIN_ROOT}/scripts/loom-python" --repair standing docs/loom/intent/<change-id>.md
```

Run this on every change and show its WARN lines to the user verbatim; they
never block. Two outcomes do block, `standing.product-principles-reject` and
`standing.second-vendor-valid`. On the first, follow
`references/missing-principles.md`. On the second, stop and correct the line in
`docs/loom/KICKOFF-DEFAULTS.md` to a value the message lists, then re-run until
it passes. When the reviewer meant is unclear, ask the user which one.

### Planning policies

Read each in full now, and follow it at the checkpoint it states.

| Setting | Procedure |
|---|---|
| second-vendor | [Review policy](references/second-vendor.md) |
| docs-lint | [Documentation checks](references/docs-lint.md) |

## Step 3 — Decision point ①: restate and confirm

**Branch before the first commit.** Before this station's first commit
(intent confirmation, `needs-design:` fix, `skipped-by-instruction`
line or plan), make HEAD the change's branch:

```
git switch -c <type>/<change-id>
```

Pick `<type>` from `feat`, `fix`, `docs`, `refactor`, `test`, `chore` or `ci`.
If already on this change's branch, reuse it. Else on the trunk, create it, or
if it already exists, switch to it with `git switch <type>/<change-id>`; never
`-C` or reset. On an unrelated branch or detached HEAD, do not commit: resolve
that first, preserve existing work, no reset, no discard, no `git switch`. There,
or when another worktree has the branch, read and follow
`references/branch-states.md`.

When `status:` is already `confirmed`, skip confirmation:
**Branch before the first commit**, then run
`"${CLAUDE_PLUGIN_ROOT}/scripts/loom-python" --repair intent docs/loom/intent/<change-id>.md` until it exits 0.
Otherwise apply Planning policies, read `references/confirm-intent.md` and follow
it fully before step 4.

## Step 4 — Does this need a spec?

Follow the intent's `needs-design:` line. It is `yes` when the change touches a
surface the user reads or types into that no `DESIGN.md` or ui-flows document
covers, or has multi-state or multi-object behaviour with no spec. The checker
recomputes a `no`.

**`no`** — When a detail the user stated needs a home, or this station already
wrote `docs/loom/<change-id>/spec.md`, read `references/self-written-spec.md` and
follow it.

**`yes`, and `docs/loom/<change-id>/spec.md` already exists** — when this station
wrote it, read `references/self-written-spec.md` and finish what it requires.

**`yes`, spec missing, `loom-design` installed** — hand the change to its
`write-spec` station and stop.

**`yes`, spec missing, `loom-design` not installed** — read
`references/self-written-spec.md` and follow it.

### The intake check — every branch, before writing a plan

```
"${CLAUDE_PLUGIN_ROOT}/scripts/loom-python" --repair intake write-plan <change-id>
```

Only exit 0 passes. Exit 1 lists what to fix; any other result is no result:
recover and rerun.

## Step 5 — Write the plan

Write `docs/loom/<change-id>/plan.md` from `references/plan.md` by the
principles above, in English. The `artifacts.plan.charter` row sets what Files,
Test and Risk hold and their word caps; print it with
`"${CLAUDE_PLUGIN_ROOT}/scripts/loom-python" --repair charter`.

**Task size.** Load `loom-code:engineering-quality` for standards consultation on
`code-design` before choosing each task's module boundary and entry. Files marks
the entry other modules call. Every implementation task goes to an implementer.

**Architecture.** When root `ARCHITECTURE.md` carries `ratified-by: <name> <date>`,
place files by its rules and cite each rule id in the task's Risk line. Only the
user can change a rule, through loom-design `architecture-design`.

<!-- gate: write-plan.post-decision-conservative-default -->
**After the decision point, classes (b), (c) and (e) have no free
default.** For those three classes in `references/one-way-door.md` — money
or a standing obligation, a limit on what the user can do later, and any
irreversible action on the user's existing data — when authorization is
missing, take a zero-obligation, reversible option that touches no existing
data if it meets the user's outcome. Record it as `agent-decided — not
authorised, took the conservative option`. Choosing a committing option
without authorization is never allowed. If no viable conservative option
meets the user outcome, ask for the missing preference or authorization.
<!-- /gate -->

**Simplicity check.** After the draft exists, follow
[`references/plan-simplicity.md`](references/plan-simplicity.md).

Then both must pass before the plan is committed:

```
"${CLAUDE_PLUGIN_ROOT}/scripts/loom-python" --repair plan docs/loom/<change-id>/plan.md
"${CLAUDE_PLUGIN_ROOT}/scripts/loom-python" --repair intake write-plan <change-id>
```

After both checks pass, apply the post-plan instructions in Planning policies.

## Step 6 — Commit and hand off

Commit the plan (**Branch before the first commit**) with the message
`docs(loom): plan <change-id>`. When the plan is committed and required checks
pass, call `loom-code:build` in the same turn. A progress report naming Build does
not complete the hand-off. A failed check or unresolved user decision blocks
dependent work; continue independent work while resolving it.
