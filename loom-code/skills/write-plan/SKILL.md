---
name: write-plan
description: |
  Turn a confirmed intent into implementation tasks. Use when an intent needs a plan; also the entry for a new feature or bug-fix request when loom-design is not installed.
version: 1.0.1
---

## What this station does

Turn one intent into `docs/loom/<change-id>/plan.md`: waved tasks with files,
Acceptance ownership, positive and negative or boundary cases, and risk. Do **not**
implement or ask the user to approve task splitting; decide and record why.

**The user's request, however clear, is not a confirmed intent.** Unless `status:`
is already `confirmed`, until the user says yes to step 3's confirmation message change
no file except the intent, its records, and what step 2 tells you to write or correct.

Relative paths here start at this skill's own directory.

Commands below show Claude Code. `<loom-code>` is this plugin's root: on any
other host, the directory two levels above this SKILL.md; substitute it for
`${CLAUDE_PLUGIN_ROOT}` there.
Antigravity CLI, OpenCode: map tool/agent names via
[`references/antigravity-tools.md`](references/antigravity-tools.md),
[`references/opencode-tools.md`](references/opencode-tools.md).
Codex only: follow `references/codex-first-contact.md`.

The default is the full flow: skip a step only when the user tells you to in
plain words (spec, plan, implementer, tdd, or `acceptance-test`,
independent acceptance testing, formerly called "blind run"); then read and
follow `references/skipped-steps.md`. A change that looks narrow is no
reason to skip; finalization decides that.

If the user asks what they will be asked, answer from
`references/decision-points.md`.

Before starting this station, read its Station summary reference in full.

## Station summary

Read `references/station-summary.md` for the station summary.

## Decision boundary

Choose the simplest reversible implementation satisfying the
confirmed specification. Split work into tasks and tests without inventing or
reinterpreting product behaviour; return product gaps for clarification.

## Step 1 — Find the intent

The intent lives at `docs/loom/intent/<change-id>.md`. Look there first; if
the user named a change, match the slug.

**If an intent exists**, read it and go to step 2.

**If none exists**:

- `loom-design` is installed → this is not your station. Tell the user the
  change starts at `capture-intent`, and stop.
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

Run this on **every** change, before decision point ①. Print its WARN lines
to the user **verbatim** — do not summarise, add to or act on them.
`standing.warn` and `standing.silence` are notices; they never block.

Two outcomes do block, `standing.product-principles-reject` and
`standing.second-vendor-valid`. The first is `kind: product` in a repo with no
ratified `PRINCIPLES.md`: follow `references/missing-principles.md`.

On the second, stop and correct the `second-vendor` line in
`docs/loom/KICKOFF-DEFAULTS.md` to a value the message lists, then re-run until
this rule passes. `Codex` clearly means `codex`; when the reviewer meant is
unclear, as with `gpt` or an empty value, ask the user which one.

### Planning policies

Read each policy in full before listing decision points or starting intake.
Follow each at its stated checkpoint, including for absent settings. Apply
its authorization and recordkeeping rules before acting.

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

Pick `<type>` from `feat`, `fix`, `docs`, `refactor`, `test`, `chore` or
`ci`. If already on this change's branch, reuse it. Another worktree has that
branch: work there. Else on the trunk, create it, or if it already exists,
switch to it with `git switch <type>/<change-id>`; never `-C` or reset. On an
unrelated branch or detached HEAD, do not commit: resolve that first, preserve
existing work, no reset, no discard, no `git switch`. There, or
when another worktree has the branch, read and follow
`references/branch-states.md`.

When `status:` is already `confirmed`, skip confirmation:
**Branch before the first commit**, then run
`"${CLAUDE_PLUGIN_ROOT}/scripts/loom-python" --repair intent docs/loom/intent/<change-id>.md` until it exits 0.
Fix `needs-design:` with one new commit quoting the changed line verbatim
in its body.

Otherwise apply Planning policies, read `references/confirm-intent.md` and
`references/confirmation-message.md` in full, and follow both before step 4: once
required facts are settled, your next message to the user is the confirmation
message they describe.

## Step 4 — Does this need a spec?

Read the intent's `needs-design:` line. It is `yes` when either holds:

- **(a)** the change touches a surface the user reads or types into — a
  GUI, a TUI, CLI arguments and output, an external API, or a file artifact a
  user or external system depends on — and no
  `DESIGN.md` or ui-flows document already covers that surface; or
- **(b)** the behaviour is multi-state or multi-object, and there is no
  spec for it.

Otherwise it is `no`. The same rule applies to every `kind`.

The checker has the last word on `no`: `intent.needs-design-recompute` blocks
a diff that touches one of this repo's declared interface-surface globs.

**`no`** — When a task's rationale outgrows its Risk line, a carried-details list
is non-empty, or this station already wrote `docs/loom/<change-id>/spec.md`,
read `references/self-written-spec.md` and follow it. Then go to the intake check.

**`yes`, and `docs/loom/<change-id>/spec.md` already exists** — when this
station wrote that spec (`loom-design` absent), read
`references/self-written-spec.md` and finish what it still requires; then go
to the intake check.

**`yes`, spec missing, `loom-design` installed** — hand the change to its
`write-spec` station and stop.

**`yes`, spec missing, `loom-design` not installed** — read
`references/self-written-spec.md` and follow it.

### The intake check — every branch, before writing a plan

```
"${CLAUDE_PLUGIN_ROOT}/scripts/loom-python" --repair intake write-plan <change-id>
```

Only exit 0 means the applicable checks passed; it neither advances the
station nor waives confirmation, review or acceptance. Exit 1 lists
`BLOCK <rule>: <reason>` failures. Exit 2, a crash or malformed output is
no result: recover and rerun. Preserve blockers, and rerun after inputs change.

## Step 5 — Write the plan

Write `docs/loom/<change-id>/plan.md` from `references/plan.md`.

**Task size.** Each task owns coherent Acceptance lines, one module boundary,
declared dependencies, positive plus negative/boundary cases. Split unrelated
behaviour; scenarios stay in the spec; never size by time. Tasks changing
non-test code: Files marks the entry other modules call; case-ids
name behaviour seen there; logic beyond that entry's reach is its own module,
tested at its entry. Load `loom-code:engineering-quality` for standards
consultation on `code-design` before choosing each task's module boundary and entry. Use the host's named
skill loader or its advertised public `SKILL.md` entry, resolved from the
active loom-code installation, not the target repository.
Report an incomplete consultation and stop rather than claiming a complete
plan.

**Architecture.** Read root `ARCHITECTURE.md` before the Task DAG when it
carries `ratified-by: <name> <date>`; unratified drafts are advisory. Place
added or moved files by its rules and cite each rule id in the task's Risk
line (`FP-2`). To break a rule, run loom-design `architecture-design` in
re-design mode with the user before Build; list `ARCHITECTURE.md` and its
guard in Files. An implementer never changes a rule alone.

A task that removes or materially rewrites a function, recognizer, or rule
that already has tests names the existing test file on its Risk line and
states whether the change preserves, widens, or narrows what those tests
cover. Read current tests as the coverage spec before touching protected
code; preserve every exercised case. Passing tests alone cannot establish
this when coverage was dropped.

**Shape.**

- Group tasks into **waves** as dependency and integration boundaries; waves
  do not schedule formal review.
- Unless the user skipped `implementer`, implementer dispatch is mandatory for
  every implementation task.
- Dependencies go on the task line as `after: <ids>`. Independent tasks in one
  wave may run concurrently, but disjoint files alone do not prove independence:
  shared symbols, mirrored code/docs, and producer/consumer pairs stay sequential.
- Each non-memory task line carries `acceptance: <numbers>` naming the intent
  Acceptance lines it owns, each with its Test pair. `intake.test-case-pair`
  blocks empty cases, nonexistent references, and Acceptance lines owned by no
  task. Files limited to docs/release-classed (low-risk docs outside protected parts, change/evidence stores, or plugin-root release metadata) are exempt from the Test pair.
- Each task carries three one-line fields -- Files, Test and Risk -- whose
  content kinds and word caps `artifacts.plan.charter` sets (rendered by
  `"${CLAUDE_PLUGIN_ROOT}/scripts/loom-python" --repair charter`). In Test,
  first locate existing cases and their paths. Reuse sufficient coverage;
  planned case-ids do not require new permanent functions or files. Before
  adding or extending a permanent case, name the distinct defect or untested
  behaviour it detects. Changed executable behaviour still needs a real RED
  before its fix. Keep the plan useful when implementation changes; no separate
  plan-history ledger.

**Sections.**

Write `plan.md`, Current State Evidence and every evidence note in English.
Questions asked copies the user's words verbatim; the decision point ①
restatement stays in the user's language.

- With a spec, **Current State Evidence** lives there, the plan cites
  the spec, and each task's Risk line points at the spec's Design decision by
  REQ id rather than restating the reasoning.
- A **Questions asked** section carrying the list you kept from step 3 and
  every question you asked at decision point ② in step 4, one line
  each. The intent's `## Open questions` must be exactly `- none` before Build;
  unresolved choices go back to intent work.
- With no spec, **Risks** also holds the answers to outcome or authorization questions: one
  `user-decided — <what they chose and why>` line each. Carry forward applicable
  records per Planning policies.

**Forks you decided yourself.** For every such fork, and before changing any
existing part:

1. **Look up.** Check existing decisions, project evidence, tests, and applicable
   external sources. Search decisions by changed file, or by topic for a new part
   or a cross-file choice. Search past research notes by topic in
   `docs/loom/research/` and `docs/loom/*/research/*`, with English words too: many
   are in English. Open each note that may bear on the change; a file name is not
   enough. Notes may be outdated: first check each finding that bears on the change
   against the present code or a current outside source. In the plan, give the note's
   path, base choices on findings that still hold, and say what changed in outdated
   ones. One you cannot verify may serve only as an assumption: mark it unverified and
   say how it will be checked. With no folder or related note, carry on.
2. **Judge** each earlier decision per `loom-workflow:git-memory`. One whose reason
   no longer leads to this choice yields to the present need: move every caller and
   existing data over, then remove the old way; never keep both. Otherwise keep it.
   If obeying one needs a detour, special case or duplicate, re-evaluate it first.
   Without loom-workflow, read in full the relevant commits from
   `git log --follow --oneline -n 20 -- <file>` (folder: no `--follow`) or
   `git log -i --grep=<word> --oneline -n 20`; if a reason is unknown, say so and
   keep the decision unless new evidence is against it. Ask before a replacement
   that changes the user's outcome, visible behaviour, anything used outside this
   repository, a confirmed requirement or a ratified rule, weakens a safeguard, or
   needs authorization; otherwise replace, then tell the user.
3. **Decide the technical choice** and record it with its reason in one line on
   its task, as `agent-decided`, for the acceptance test report at decision
   point ③. In Current State Evidence or the task's Risk line, say which decisions
   are kept or replaced and why, or that none was found.
4. **Disclose** material user consequences even when no question is needed. Ask
   about late unresolved user outcomes or missing authorization.

When an unresolved fact could change that choice, consider
`loom-code:engineering-research`; it returns evidence or uncertainty to
this plan and advances no user decision point.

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

Then run both before committing the plan, reading results as in step 4; its
intake pass cannot substitute for this one:

```
"${CLAUDE_PLUGIN_ROOT}/scripts/loom-python" --repair plan docs/loom/<change-id>/plan.md
"${CLAUDE_PLUGIN_ROOT}/scripts/loom-python" --repair intake write-plan <change-id>
```

After both checks pass, apply the post-plan instructions in Planning policies.

## Step 6 — Commit and hand off

Commit the plan (**Branch before the first commit**) with the message `docs(loom): plan <change-id>`.
When the plan is committed and required checks pass, call `loom-code:build`
in the same turn. A progress report naming Build does not complete the
hand-off. A failed check or unresolved user decision blocks dependent work;
continue independent work while resolving it.
