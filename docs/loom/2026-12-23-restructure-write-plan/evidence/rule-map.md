# Rule map — write-plan, base 63debcf91 to this change

Each row is one clause of the base text. "Kept" means same words, or shorter
words with the same condition and direction, at the named place. "Carried" means
the clause itself is gone and the named surviving rule does its work.
Files are under `loom-code/skills/write-plan/`; a bare `*.md` name is in
`references/`. "S1" to "S6" are the steps of `SKILL.md`; "Intro" is "What this
station does".

## Word counts per route

`len(text.split())`, frontmatter included, each file read in full. Every route
reads `SKILL.md`, station-summary, docs-lint, second-vendor, plan,
plan-simplicity and dispatch-profile, plus the file of its setting. Rows are a
confirmed intent that needs no spec, unless they say otherwise; "alone" adds
no-intent-interview, intent, confirm-intent and one-way-door. On first use the
settings template is opened as well; the base embedded it. Not counted: files
only some runs open (spec, rare states, skipped steps, an opt-in's selection).

| Route | Base | Now | Change |
|---|---|---|---|
| `suggest`, Claude Code | 6010 | 4291 | -28.6% |
| `suggest`, first use, settings template opened | 6010 | 4472 | -25.6% |
| `suggest`, Codex (adds codex-first-contact) | 6214 | 4495 | -27.7% |
| `suggest`, OpenCode (adds opencode-tools) | 6347 | 4628 | -27.1% |
| `suggest`, Antigravity CLI (adds antigravity-tools) | 6637 | 4918 | -25.9% |
| `ask`, Claude Code | 6010 | 4472 | -25.6% |
| fixed CLI, Claude Code | 6010 | 4122 | -31.4% |
| loom-code alone, no intent, `suggest` | 8434 | 6739 | -20.1% |
| all Markdown files of the skill | 10681 | 10233 | -4.2% |

## SKILL.md

### What this station does, Decision boundary

| Base clause | Now |
|---|---|
| Relative paths are relative to this skill's directory | Kept, Intro |
| Before starting, read the Station summary reference in full | Kept, last line of Intro; loom-design's tests fix this sentence and the section below in all three stations |
| Turn one intent into `plan.md`: waves, files, Acceptance ownership, cases, risk | Kept, Intro |
| Do not implement; do not ask the user to approve task splitting; decide and record why | Kept, Intro |
| Decision boundary: simplest reversible implementation; no invented or reinterpreted product behaviour; return product gaps | Kept, same section |

### Workflow setup

| Base clause | Now |
|---|---|
| With loom-design installed, capture-intent already confirmed the intent | Carried: S1 (installed and no intent: not this station) and S3 (already confirmed: skip) |
| Otherwise run that confirmation yourself in step 3 | Carried: S3 "Otherwise … read `confirm-intent.md` and follow it fully" |
| Commands show Claude Code; `<loom-code>` is the plugin root, two levels above; substitute it | Kept, Intro |
| `${CLAUDE_PLUGIN_ROOT}` is not a general skill-shell variable elsewhere | Reason only; carried by "substitute it … there", Intro |
| Antigravity CLI, OpenCode tool maps | Kept, Intro |
| Branch before the first commit; which commits; `git switch -c` | Kept, S3 |
| `<type>` list; reuse this change's branch; another worktree has it: work there | Kept, S3 |
| On the trunk create it, or switch if it exists; never `-C` or reset | Kept, S3 |
| Unrelated branch or detached HEAD: do not commit, resolve first, preserve work, no reset, no discard, no `git switch` | Kept, S3 |
| Resolve with a new worktree, with or without `-b` | branch-states.md |
| On any move to another worktree, move every uncommitted file of this change | branch-states.md; S3 sends both states there |
| Full flow by default; skip only on the user's plain words; the list; "blind run" name | Kept, Intro |
| Looks narrow is no reason to skip; finalization decides | Kept, Intro |
| Tell the user in one line; append `skipped-by-instruction`; Risks or Constraints; commit before dependent checks | skipped-steps.md |

### Artifact vocabulary

| Base clause | Now |
|---|---|
| Use the confirmed intent when spec or plan is skipped | skipped-steps.md |
| Skipped spec waives creation, carried-detail routing, review, behavior confirmation; use Acceptance directly | skipped-steps.md |
| Record instructions before intake | skipped-steps.md ("before intake and other dependent checks") |
| Skipped plan waives document, plan check, plan review, plan-dependent prompts | skipped-steps.md |
| Run intake for confirmed-intent and non-skipped checks; what to hand Build | skipped-steps.md |
| Resolve open questions in intent; never create a substitute plan | skipped-steps.md |
| Meaning of `kind: product` and `kind: engineering` | confirm-intent.md, whose rules apply when an intent is written and read whenever one is not yet confirmed; a confirmed intent already states its kind |
| Form of `<change-id>` | no-intent-interview.md, the only route here that creates one |

### Station summary, What you will be asked

| Base clause | Now |
|---|---|
| Read `references/station-summary.md` for the station summary | Kept, own section right after that sentence |
| If asked, give the complete decision-point list | Kept: Intro trigger and decision-points.md |
| Codex plugin-install authorisation is not a work decision | decision-points.md |
| ①: restate; merge questions ② skips, policy questions, principles interview | decision-points.md; procedure in confirm-intent.md items 1 to 4 (unchanged) |
| ②: only a product spec you write; what to confirm; not what ① asked | decision-points.md; procedure in self-written-spec.md |
| Ask nothing about plan structure; record agent decisions with reasons | decision-points.md; also Intro and S5 "Forks" |
| ③: accept or reject per Acceptance line | decision-points.md |

### Planning policies, Codex only

| Base clause | Now |
|---|---|
| Read each policy in full before listing decision points or starting intake | Kept, S2, and S1 puts that reading before the no-intent interview; second-vendor.md names when each setting's own file is read |
| Follow each at its checkpoint, including absent settings; apply authorization and recordkeeping rules first | Kept, S2 |
| Table: second-vendor, docs-lint | Kept, S2 |
| Codex only: read and follow `codex-first-contact.md` | Kept, Intro |

### Steps 1 to 3

| Base clause | Now |
|---|---|
| Where the intent lives; look first; match the slug | Kept, S1 |
| Exists: read, go to step 2. None and installed: capture-intent, stop. None and absent: interview | Kept, S1 |
| "there are two cases" | Heading words; carried by the two bullets |
| Gate: no plan without a confirmed intent; stop; not provisionally; not on the user's behalf | Kept, S1 |
| The checker enforces the same rule at step 4 (`intake.confirmed`), so an early plan cannot ship | Reason only; carried by the S4 intake check and the station summary row, which names `intake.confirmed` |
| Standing command, every change, before ① | Kept, S2 |
| Print WARN lines verbatim; do not summarise, add to, act on; notices never block | Kept, S2 |
| `standing.product-principles-reject` blocks a product change with no ratified `PRINCIPLES.md` | Kept, S2 |
| Meaning of ratified | missing-principles.md |
| Absent loom-design: interview in the same conversation as step 3, first line, write, restate, `ratified-by:` | missing-principles.md |
| Installed: hand to `product-principles` | missing-principles.md |
| Already confirmed: skip, branch, run `intent` until 0, fix `needs-design:` with one quoting commit | Kept, S3 |
| Otherwise policies, then confirm-intent.md fully before step 4 | Kept, S3 |
| In one message, ending with the confirmation commit | Carried: confirm-intent.md, "Compose **one message**" and "On yes" item 2, read at this point |
| Step 5 writes the question list kept per that reference | Carried: S5 "Questions asked … the list you kept from step 3" |

### Step 4

| Base clause | Now |
|---|---|
| Use `spec-minimal.md` for a self-written spec | Carried: self-written-spec.md, second paragraph |
| Before dispatching any reviewer, follow `dispatch-profile.md` | self-written-spec.md (spec review) and plan-simplicity.md (plan review), the only two reviewers dispatched here |
| `yes` conditions (a) and (b); otherwise `no`; same for every `kind` | Kept, S4 |
| No last word on `no`: recomputed against interface-surface globs; a touching diff is blocked | Kept, S4, shorter |
| `no`: go to step 5; when to write a spec anyway | Kept, S4 |
| `yes` with spec; `yes` missing and installed; `yes` missing and absent | Kept, S4 |
| Intake check, both branches, every time, before writing a plan | Kept, S4 heading ("every branch, before writing a plan") |
| Exit 0 means applicable checks passed; only exit 0 establishes readiness; waives nothing | Kept, S4, one sentence |
| Exit 1 lists `BLOCK`; exit 2, crash, malformed: no result, recover and rerun | Kept, S4 |
| `intake.confirmed` stops before later checks | Checker behaviour; carried by "rerun after inputs change" |
| Preserve blockers; rerun after inputs change | Kept, S4 |

### Step 5

| Base clause | Now |
|---|---|
| Write `plan.md` from the template | Kept |
| Task size paragraph, whole | Kept, same words |
| Architecture: ratified file only, drafts advisory, rule ids on Risk, breaking a rule, implementer never alone | Kept, same words |
| With no `ARCHITECTURE.md` the check does not apply | Carried: "when it carries `ratified-by:`" |
| Removing or rewriting tested code: name the test, state coverage, preserve every case | Kept, same words |
| Waves are dependency and integration boundaries; do not schedule formal review | Kept |
| After tasks and package tests, Build goes once to the `branch-end` review | Carried: station-summary.md, build and closing-review rows |
| Implementer dispatch is mandatory unless skipped by the user | Kept; "plain words" is stated once, Intro |
| Scheduling several implementers concurrently is optional | Carried: "Independent tasks in one wave may run concurrently" |
| Task ids `W<n>-<nn>`, stable once written | Carried: plan.md template, Task DAG ("each task gets a stable ID", `<W0-01>`), read at the start of S5 |
| `after:`; disjoint files do not prove independence; what stays sequential | Kept |
| `acceptance:`; what `intake.test-case-pair` blocks; docs and release exemption | Kept; "otherwise it applies" is carried by the exemption being the only one |
| Form of the Test pair, one per referenced number | Carried: plan.md template, Test line (`A<n> positive: …; negative\|boundary: …`, "one pair per referenced Acceptance"); S5 keeps "each with its Test pair" |
| Three fields; caps from `artifacts.plan.charter`; the charter command | Kept |
| Locate and reuse existing cases; case-ids need no new files; name the defect first; real RED | Kept |
| Keep within field caps and pair grammar | Carried: the charter sentence and the Test pair bullet |
| Keep the plan useful; no plan-history ledger | Kept |
| English for plan and evidence; user's words verbatim; restatement in the user's language | Kept |
| `needs-design: no`: plan opens with Current State Evidence, five lines, path and anchor | Carried: plan.md template, first section |
| With a spec: section lives there, cite it, Risk points at the REQ id | Kept |
| Questions asked: step 3 list and ② questions; one line each | Kept; the line's form is in the plan.md template |
| Open questions exactly `- none` before Build; else back to intent | Kept |
| A closing Risks section for plan-wide risks | Carried: plan.md template, last section, "<plan-wide risk>" |
| Without a spec, Risks holds `user-decided` lines | Kept |
| "because with no spec there is no `## Design decision`" | Reason only; dropped |
| Carry forward applicable records per Planning policies | Kept |
| Simplicity check: follow plan-simplicity.md after the draft | Kept |
| Planned filenames cannot establish a narrow change | Carried: plan-simplicity.md, same sentence |
| Both commands before commit; the earlier intake pass is no substitute | Kept |
| After both checks pass, post-plan instructions | Kept; for `suggest` that is second-vendor-suggest.md |
| Forks: one-line reason on the task; check evidence; decide; `agent-decided` | Kept, one sentence |
| Disclose material consequences; ask a late outcome or authorization when needed | Kept |
| Continue independent work while awaiting the answer | Carried: S6 "continue independent work while resolving it" |
| List agent decisions for the report at ③ | Kept, in the same sentence as the record |
| engineering-research for an unresolved fact; advances no decision point | Kept |
| Gate: conservative default for classes (b), (c), (e) | Kept, same words, now closed with `<!-- /gate -->` |

### Step 6

| Base clause | Now |
|---|---|
| Commit the plan, branch rule, message | Kept |
| Hand to `loom-code:build` | Carried: "call `loom-code:build` in the same turn" |
| Build dispatches one implementer per task, runs tests, calls closing-review once | Carried: S5 implementer rule and station-summary.md, build row |
| Same turn; a progress report is no hand-off; a failed check or open decision blocks; continue independent work | Kept |

## references/second-vendor.md

| Base clause | Now |
|---|---|
| Read this entire policy before probing or invoking the resolver | Kept: this file and the setting's file, both in full |
| List only an unanswered `ask` choice that meets the conditions; fixed and `suggest` add no question | Kept, second-vendor.md |
| Keep review authorization out of intent content except the skipped-plan record | Kept, second-vendor.md |
| Keep the user's verbatim request in the dispatch record, outside the machine line | Kept, second-vendor.md and second-vendor-record.md |
| `## Second vendor` block | Kept, byte for byte |
| Counts only when the selected model's provider family differs; the three family values | Kept |
| CLI names, or an installed CLI, do not establish it; `agy` runs several families | Kept, one sentence |
| `selection-confirmed` holds the family | second-vendor-record.md, "`<vendor>` is …" |
| Detect with `command -v` and `--version` exit 0; three executors; what counts; nothing else does | Kept |
| zsh alias output: do not parse; never `which` | Kept |
| No network discovery, probe or outside review before recorded consent | Kept |
| `agy` without evidence as `{executor: "agy"}`; other candidates' three fields after checking family | Kept |
| `availability-unverified`: describe a possible family, say it is unverified, continue | second-vendor-suggest.md (the resolver returns it only for `suggest`) |
| The notice selects no vendor and authorizes no execution | second-vendor-suggest.md, first paragraph |
| `host_vendor` is the model family; exclude the same family; do not guess | Kept |
| The policy picks canonical family, executor and model order | Script behaviour; carried by "Treat the JSON result as the decision" |
| Which fields identify the candidate | `notice_*` kept, Policy invocation; `effective_*`, returned only after an opt-in, second-vendor-record.md |
| Do not install or authenticate CLIs | Kept |
| Absent line: initialize without a question; its text; missing file; one line for this key | Kept, first paragraph |
| Plugin root on Claude Code and on other hosts | Kept, first paragraph |
| Probe only eligible CLIs; the exact JSON keys; the command | Kept |
| JSON is the decision; render three fields; never reclassify or add a reason | Kept |
| Defaults template (embedded copy) | Replaced by a pointer to `contract/templates/KICKOFF-DEFAULTS.md`, which has the same text |

### `suggest`, now second-vendor-suggest.md

| Base clause | Now |
|---|---|
| Run only after Risk lines and both checks; `{signal, anchors}`; no execution authorization | Kept |
| `availability`, `recommendation`: what to say; continue without waiting | Kept |
| No listener, reminder or opt-in state; only a reply before Closing Review authorizes | Kept |
| Opt-in for `availability-unverified`: record, reevaluate, bounded discovery, no plan line | second-vendor-record.md, same words; second-vendor-suggest.md sends an opt-in reply there before any discovery or selection |
| Identify the model, verify family, reevaluate under the same approval; when to ask again; no eligible model | second-vendor-record.md, same words |
| Notice table: language, shape, two blank lines, headings, cell content | Kept, same words |
| Only on `selection-confirmed`: record it | second-vendor-record.md, before the record |
| Line, place, commit before Closing Review; skipped plan; later plan; checker order | second-vendor-record.md |
| `<vendor>` is the family; executor and model stay in the execution record | second-vendor-record.md |
| `plan-maintained` authorizes the edit; a result record, not a question | second-vendor-record.md |
| Late reply: `next-change-only`; no reply: no second vendor | Kept |

### `ask` and fixed

| Base clause | Now |
|---|---|
| `## second-vendor: ask`, all four paragraphs | second-vendor-ask.md, same words; "the separate machine line above" is now a link to the selection record, and the last sentence links it too |
| `## Fixed CLI`, whole | second-vendor-fixed.md, same words |

## references/self-written-spec.md

Only two edits: the dispatch-profile pointer moved in from S4, and the
`write-plan.product-spec-needs-confirmed-behavior` gate is closed after its
last rule. No clause was removed.

## references/docs-lint.md

| Base clause | Now |
|---|---|
| The line declares a repo's own prose linter; closing-review trusts it | Kept, shorter |
| "instead of raising style findings itself"; declared: none; `none`: capped at `nit` | Kept as the two outcomes in brackets |
| Never installs a docs linter; never asks on first contact; absent means `none`; no detection step | Kept |
| "the way there is for `package-tests:`" | Comparison only; dropped |

## references/confirm-intent.md, references/no-intent-interview.md

Additions only: the `kind` meanings and the `<change-id>` form moved in from S1.

## Unmapped clauses

None found.
