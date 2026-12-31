# Where each current rule goes

Source: `loom-code/skills/write-plan/SKILL.md` at `6989f1d7`, top to bottom.
`P1`-`P7` are the principles in `principles.md`; "main" means the sentence stays in
the new main file; other names are files under `references/` or checker rules.
"Dropped" means nothing carries it, with the reason.

## Opening and Decision boundary

| Current rule | Carried by |
|---|---|
| Turn one intent into a plan; do not implement | main, opening |
| Do not ask the user to approve task splitting | P7 |
| Host differences for paths and tool names | main, opening |
| Full flow by default; skip only when told in plain words | main, opening; `skipped-steps.md` |
| A narrow-looking change is no reason to skip | main ("only when the user tells you to") |
| Answer "what will I be asked" from the reference | main, opening |
| Read the station summary first | main |
| Simplest reversible implementation | P3 |
| Do not invent product behaviour; return gaps | P1 |

## Step 1 — Find the intent

| Current rule | Carried by |
|---|---|
| Intent path; match the slug a user names | main; slug matching dropped: the path form is enough |
| No intent, loom-design installed: send to capture-intent, stop | main |
| No intent, loom-design absent: interview | main; `no-intent-interview.md` |
| No plan without a confirmed intent; never confirm for the user | main, gate kept word for word |

## Step 2 — Standing documents

| Current rule | Carried by |
|---|---|
| Run the standing check on every change, WARN lines shown verbatim | main |
| WARN lines never block | main |
| Missing ratified principles for a product change blocks | main; `standing.product-principles-reject`; `missing-principles.md` |
| Invalid second-vendor value: correct, re-run, ask when unclear | main; `standing.second-vendor-valid` |
| Examples of clear and unclear reviewer names | dropped: examples only, the checker lists valid values |
| Read both planning policies in full and follow their checkpoints | main |
| Apply their authorization and record rules, absent settings included | `second-vendor.md`, `docs-lint.md` |

## Step 3 — Restate and confirm

| Current rule | Carried by |
|---|---|
| Branch before the first commit; typed names; reuse, create or switch | main |
| Never `-C`, reset or discard; unrelated branch or detached HEAD | main; `branch-states.md` |
| Branch checked out in another worktree | main; `branch-states.md` |
| Already confirmed: skip confirmation, run the intent check | main |
| Fix `needs-design:` in one commit quoting the line | `confirm-intent.md` |
| Otherwise follow the confirmation procedure | main; `confirm-intent.md` |

## Step 4 — Does this need a spec

| Current rule | Carried by |
|---|---|
| Definition of `yes`: uncovered user surface, or multi-state behaviour | main, shortened; the list of surfaces was lost by mistake, see `comparison/rule-map.md` |
| Checker recomputes `no` | main; `intent.needs-design-recompute` |
| Four branches and their references | main, shortened |
| Write a spec when a task's rationale outgrows its Risk line | dropped: `plan.field-caps` already forces the text to be short |
| Intake check before planning; only exit 0 passes | main |
| Intake advances nothing and waives nothing | dropped: no step claims that it does |

## Step 5 — Write the plan

| Current rule | Carried by |
|---|---|
| Task owns whole Acceptance lines and one module | P4 |
| Positive plus negative or boundary case per Acceptance line | P5; `intake.test-case-pair` |
| Declared dependencies; shared symbols and mirrors stay in order | P4; mirrors lost by mistake, see `comparison/rule-map.md` |
| Never size by time | dropped: P4 already sizes a task by its boundary and Acceptance lines |
| Scenarios stay in the spec | the charter row, which names what a plan must not hold |
| Files marks the entry other modules call; cases name behaviour there | P4; main, Task size |
| Logic the entry cannot reach is its own module, tested at its own entry | `engineering-quality`, `code-design-standard.md` |
| Load `code-design` before choosing boundaries | main, Task size |
| Report an incomplete consultation and stop | `engineering-quality` skill |
| Ratified ARCHITECTURE.md placed by its rules, id on the Risk line | main, Architecture |
| Only the user can change an architecture rule | main, Architecture |
| Rewritten part with tests: name the coverage effect | P5; naming the test file and preserving every case were lost by mistake, see `comparison/rule-map.md` |
| Read current tests as the coverage spec | P2, P5 |
| Waves are integration boundaries, not review points | lost by mistake; see `comparison/rule-map.md` |
| Every implementation task goes to an implementer | main, Task size |
| `after:` and `acceptance:` on the task line | `plan.md` template; `intake.test-case-pair` |
| Release and docs-only tasks need no Test pair | `intake.test-case-pair` |
| Files, Test and Risk contents and caps | main, charter row; `plan.field-caps` |
| Reuse existing cases before adding one | P5 |
| Name the defect a new permanent case detects | `engineering-quality`, `tests-standard.md` |
| Failing test before the fix | Build's implementation procedure |
| Plan and evidence in English, user's words verbatim | main and `plan.md` template for the plan; Build's `SKILL.md` for evidence notes |
| With a spec, evidence stays there | `plan.md` template |
| Questions asked section; open questions exactly `- none` | `plan.md` template; intent checks |
| User answers recorded as `user-decided` | P7 |
| Look up existing decisions, tests and evidence first | P2; saying which are kept or replaced was lost by mistake, see `comparison/rule-map.md` |
| Keep a past decision while its reason holds; replace fully, never both | P2 |
| How to search history (`git log` forms, git-memory) | dropped: a method, not an outcome; P2 states the outcome |
| Unknown reason: say so and keep the decision | P2 ("write what you found") and "keep while its reason holds" |
| Ask before replacing one that changes outcome or weakens a safeguard | P7 |
| Decide technical choices, record as `agent-decided` | P7 |
| Tell the user the consequences | P7 |
| Consider engineering-research for an unresolved fact | dropped here: the session guidance already names it |
| Classes (b), (c), (e) have no free default without consent | main, gate kept word for word |
| Simplicity check after the draft | main; `plan-simplicity.md`; the checker blocks an empty section |
| Both checks pass before the commit | main |
| Post-plan instructions of the policies | main |

## Step 6 — Commit and hand off

| Current rule | Carried by |
|---|---|
| Commit message, on the change branch | main |
| Call Build in the same turn; a report is no hand-off | main |
| Failed check or open user decision blocks dependent work only | main |

New in the principles, not stated as a rule in the current file: **P6**, search for
every copy that must move with the change. The current file relies on the task fields
for this. It addresses needed files that shipped December plans left out (`score.py --real`).

## Existing tests

Every test file that mentions write-plan was run with `principles.md` in place of the
main file before the first trial run: 980 passed, the same number as with the current
file. No test has to be moved, changed or dropped to adopt the text.
