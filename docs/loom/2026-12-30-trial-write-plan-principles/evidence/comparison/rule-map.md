# Where each rule of the four references goes, and what changed in the main file

Source: write-plan's text at `6989f1d7`. `CP1`-`CP4` are the principles of the new
`confirm-intent.md`, `D1`-`D3` those of the new `one-way-door.md`, `P1`-`P7` those of the
new `SKILL.md`. "Kept" means the rule stays in the same file, shorter. "Dropped" means
nothing carries it, with the reason. The main file's own rules are in `../rule-map.md`;
its changes since the pilot are at the end.

## confirm-intent.md

| Current rule | Carried by |
|---|---|
| Meaning of product and engineering | kept |
| Write down every question asked, with point, type and text | kept, part 1 |
| Carried details: only stated or agreed command or screen behaviour, quoted, outside the intent | kept, part 1; CP1, CP4 |
| Unanswered, deferred or off-topic proposals are dropped | CP4 |
| Look up earlier decisions on the named parts | kept, part 1; P2 |
| Expected file list with purpose; estimate from the current state; unknowns named; own records count | kept, part 1 |
| Say so when nothing is deleted | part 1: the list covers added, modified and deleted files |
| Records, version-only and generated files may share a row | dropped: layout only |
| Later file differences need no new confirmation unless the outcome changes | kept, part 1 |
| Tables and Mermaid allowed in the intent, text diagrams in chat | kept, part 2 |
| Diagrams stay at intent altitude | CP3 |
| Product Problem holds no identifiers | kept, part 2; `intent.product-no-identifiers` |
| Ask only for missing content; no fixed question quota | kept, part 2 |
| Publication and merge permission stay out of intent sections | part 4: written only as the `publication:` line |
| Unknown visible surface without a spec means `needs-design: yes` | kept, part 2 |
| What Problem, Proposed outcome, Acceptance, Constraints, Value case, Open questions hold | kept, part 2; `intent.md` template |
| Out of scope names excluded capability | `intent.md` template |
| Sampling: the line states what is checked and how many; never for money, data or permissions | kept, part 2; its limit to judgement a program cannot make was lost by mistake, see below |
| Acceptance never needs the full suite or CI to pass | kept word for word |
| One author pass; defers behaviour and method; adds nothing | kept, part 2; CP3 |
| An outcome fork needs an explicit answer; intent stays open | kept, part 2 |
| Load the one-way-door file; follow Planning policies | kept, part 3 |
| Mark what the agent added; no inference as the user's words | kept, part 3; CP1 |
| Four kinds of allowed question; never one that needs reading code | CP2 |
| Ask nothing about spec quality, task splitting or verdicts | CP2 |
| One message; no confirmation while required facts are missing | kept, part 3 |
| Only supplied or evidenced facts; do not infer restrictions; do not copy example facts | CP1 |
| Preserve supplied order and conditions; keep it proportionate | order and conditions lost by mistake, see below; dropped "proportionate": empty parts are omitted |
| Avoid paths and mechanism names in the message | CP1 ("plain language"), expected files excepted by the table |
| Purpose, before and after, how it will work, expected files, scope and acceptance, in this order | kept, part 3 |
| Every branch with condition and result; form by depth; comparison never replaces it | kept, part 3 |
| Frame edges aligned on every line | dropped: the visualization skill covers it |
| One-way doors: consequences, pinned choices, consent for existing data, where product questions go | kept, part 3; D2, D3, class (e) |
| Policy questions, principles interview, carried details, in this order | kept, part 3 |
| Two answers with their results; opt-out; stops that remain; the question repeats the decision | kept, part 3 |
| Status, publication and pin writing; only the second answer includes the merge | kept, part 4 |
| A changed intent needs reconfirmation; continuity belongs to closing-review | kept, part 4 |
| Commit on the change branch with the `needs-design:` line in the body | kept, part 4 |
| Run the intent check until it passes | kept, part 4 |
| Rewrite and restate on "no" | kept, part 4 |
| "Rounds are unlimited" | dropped: no limit is stated anywhere, so none applies |

## one-way-door.md

| Current rule | Carried by |
|---|---|
| Definition; a class flags a consequence, not a question | kept, opening |
| Check decisions, evidence, tests and sources, measure, then decide and record | D1 |
| Three or more trade-offs alone need no question | D1 |
| Outside sources do not give the user's preference or permission | D3 |
| A pinned choice is not asked again; new facts reopen only an earlier user decision | D3 |
| Disclose each major consequence even without a question | D2 |
| Ask only for an unresolved outcome or missing permission | D3 |
| Classes (a), (b), (c) | kept word for word |
| Class (d): 20% on something the user feels, or money or privacy | kept, shorter |
| Class (d): internal differences do not count | carried by "something the user feels" |
| Class (d): presence against absence of coverage | carried by coverage in the list of what the user feels |
| No mechanism vocabulary in door questions | CP1, plain language; the two example sentences |
| Class (e): consent for rewriting, deleting or sending data, even without a fork | kept, shorter |
| Acceptance testing never touches existing data | dropped: a statement about another station, not a rule here |
| Merge questions into ① or ②; not asked twice | kept |
| Continue independent work while waiting | main, step 6 |
| Two example sentences | kept, shorter |
| `user-decided` and `agent-decided` records, in the spec's Design decision section | D1, D3; P7; the section is named by the `spec-minimal.md` template |
| Later choices go to the acceptance report's "I decided for you" | kept |
| Classes (b), (c), (e) without permission: conservative option or ask | main, step 5 gate, kept word for word |

## self-written-spec.md

| Current rule | Carried by |
|---|---|
| When to write it | kept; "rationale outgrows its Risk line" dropped, see `../rule-map.md` |
| No spec for an empty list | kept: written only when details exist |
| Engineering spec has no `confirmed-behavior:` line | kept: "Confirm, product only" |
| UI flows `N/A` without visible detail; `intent:` line | `spec-minimal.md` template |
| Agent decides `pre-build-review`; when it is required | kept |
| One requirement per Acceptance line; where a carried detail goes | kept |
| An engineering detail may sit on a Design decision line | dropped: an optional second place |
| One line telling the user what loom-design adds | kept |
| Review packet, must pass, same reviewer for fixes | kept; `dispatch-profile.md` |
| No acceptance testing, adversary or finalize-review at this point | dropped: only a reviewer is named |
| Not required: go on; missing declaration blocks | `intake.spec-ready` |
| Table or text diagram first, no Mermaid; full message, then the question | kept |
| Open-ended questions stay plain text | dropped: a question tool takes choices only |
| Gate on `confirmed-behavior:` | kept; its last sentence, engineering skips it, is the heading "product only" |

## no-intent-interview.md

| Current rule | Carried by |
|---|---|
| A feature or fix request goes to the interview | kept, 1 |
| Offer the template to such a user only when asked | kept, 1: only other requests get it |
| Other requests: hand over the template and stop unless they describe it | kept, 1 |
| Interview questions | kept, 2 |
| Step 3's confirmation runs as this interview | replaced: write the file, return to step 2, step 3 sends the one message |
| Intent-writing rules; `- none`; change-id form; user never writes the file | kept, 3 |

## Main file, changes since the pilot text

| Change | Reason |
|---|---|
| Planning policies moved from step 2 to step 3 | used first in step 3 and after the plan |
| Step 1 no longer sends the reader to step 2's policies | reading order |
| P7 names a ratified rule and use outside the repository | the pilot text had lost both; the current step 5 asks before replacing a decision on them |
| The one-commit fix of `needs-design:` | step 3 names that commit; quoting the line in its body is in `confirm-intent.md` for a new intent, and `intent.needs-design-reason` blocks a mismatch |
| Shorter wording in the opening, P2, P4, P5, P7, steps 1, 2, 4, 5 and 6 | no rule removed on purpose; see the next section |

## Rules lost by mistake

Acceptance testing found 17 of these 27 after the runs; a second rule-by-rule comparison of
all five files found eight more, and closing review the last two. Version `y` does not hold them and no row above or
in `../rule-map.md` said so. Some are one condition of a rule whose main part `y` keeps. None
was dropped for a reason: each was missed while shortening the text. All runs of `y` therefore ran without them. A later version would have
to restore each one or give a reason for dropping it.

| Current rule | Where |
|---|---|
| Keep the plan useful when implementation changes; no separate plan-history ledger | `SKILL.md`, step 5 |
| If obeying an earlier decision needs a detour, special case or duplicate, re-evaluate it first | `SKILL.md`, step 5 |
| To break an architecture rule, list `ARCHITECTURE.md` and its guard in Files | `SKILL.md`, step 5 |
| Waves do not schedule formal review | `SKILL.md`, step 5 |
| Internal files alone do not require `needs-design: yes` | `confirm-intent.md` |
| Keep the prose short; an engineering intent normally needs a few lines | `no-intent-interview.md` |
| Do not summarise, add to or act on the WARN lines (`y` keeps only "verbatim") | `SKILL.md`, step 2 |
| Preserve blockers, and rerun the intake check after inputs change | `SKILL.md`, step 4 |
| With a spec, each task's Risk line points at the Design decision by REQ id instead of restating it | `SKILL.md`, step 5 |
| Cite the line that pins a choice | `one-way-door.md`, gate 1 |
| What counts as a user surface (screens, command arguments and output, an external API, a file others depend on), and that the test is the same for every `kind` | `SKILL.md`, step 4 |
| Load a named skill through the host's loader or from the active installation, not from the target repository | `SKILL.md`, step 5 |
| A rewritten part's existing test file is named on the Risk line, every case it exercises is preserved, and passing tests alone do not prove that | `SKILL.md`, step 5 |
| Different files alone do not prove that two tasks are independent; mirrored code and documents stay in order | `SKILL.md`, step 5 |
| A question about replacing an earlier decision can join the confirmation message | `confirm-intent.md` |
| The reason given with `needs-design: yes` for an unknown surface names no surface | `confirm-intent.md` |
| Split a flowchart that is too long to read into named charts, every branch kept | `confirm-intent.md` |
| The interview writes the intent from the `intent.md` template | `SKILL.md`, step 1 |
| With no spec, the plan's Risks section holds each user answer as one `user-decided` line (P7 keeps the label, not the place) | `SKILL.md`, step 5 |
| Planned case-ids do not require new permanent test functions or files | `SKILL.md`, step 5 |
| The restatement stays in the user's language while the plan is in English | `SKILL.md`, step 5 |
| An architecture rule is changed with the user before Build | `SKILL.md`, step 5 |
| Choose the number of sampled items for each change | `confirm-intent.md` |
| Preserve the supplied order and the conditions that affect acceptance | `confirm-intent.md` |
| After a failed spec review, close each finding, commit, and send only those fixes back (`y` keeps only "the same reviewer checks fixes") | `self-written-spec.md` |
| Sample only for judgement a program cannot make | `confirm-intent.md` |
| Say in Current State Evidence or on the Risk line which earlier decisions are kept or replaced and why, or that none was found (`y` keeps only "write what you found") | `SKILL.md`, step 5 |

## Existing tests

All 1,004 tests in files that mention these texts were run with version `y` in place.
Two need an edit if it is adopted:

- `test_ship_bundles_current_risk_guidance` compares the five classes with ship's own
  copy. Ship's copy gets the same shorter classes; the test stays.
- `test_intakeReferences_holdMovedRules_bodyDoesNot` pins "run step 3's
  restate-and-confirm as a short interview instead", a jump forward. The pinned sentence
  changes to the new step 3 and 4 of the interview; its order check stays.
