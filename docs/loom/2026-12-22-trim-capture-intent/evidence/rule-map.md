# Rule map: capture-intent before and after

Base: `61e03f236`, `loom-design/skills/capture-intent/`. Line numbers are base
lines. "Kept" means the rule moved or was tightened; "covered" means its own
sentence is gone and the named rule still carries it.

New places: **Entry** = `SKILL.md`; **Interview**, **Product**, **Branch** =
`references/interview.md`, `product.md`, `branch-recovery.md`.
Unchanged files, so not listed row by row: `references/second-vendor.md`,
`references/station-summary.md`, `references/confirmation-ready-template.md`,
`templates/*`.

## SKILL.md, opening and decision points

| Base | Rule | After |
|---|---|---|
| 1-6 | Frontmatter: name, description, version | Entry, unchanged |
| 10 | Paths use the skill's directory | Entry, What this station does |
| 12, 37 | Read the station summary in full first | Entry, same place |
| 14-19 | Document path delivery | Entry, unchanged |
| 21-24 | Ask only until clear; roadmap owns planning; no design, plan or quality judgments | Entry, What this station does |
| 21-23 | Write the file, restate it in the user's words, hand on a confirmed intent | Covered by Entry Steps 2, 4 and 5, and `confirmation-ready-template.md` ("in the user's plain language") |
| 28-33 | `kind:` meanings, change-id form, preserve shapes | Entry, What this station does |
| 41-42 | Give the list when the user asks; legacy intent or changed requirements can add a stop | Entry, Decision points |
| 44-47 | ① is one message: restatement, engineering one-way doors, new principles | Covered by Entry Decision points ① and Step 4 items 1-2, Product "Product principles" |
| 45-46 | Product doors wait for ②, unless no spec is written | Entry, Step 4 item 2; Product "One-way doors and carried details" |
| 48-49 | Vendor question only for `ask` without a direct request | Entry, Step 4 item 3 |
| 50-51 | `suggest` adds no question; write-plan owns the notice | Entry, Step 4 item 3 |
| 52-56 | ② content and location; engineering skips it | Entry, Decision points ② |
| 56-58 | Product with no spec: consequences at ①, questions only for unresolved outcome or authorization | Entry, Step 4 item 2 and its merge gate; Product, last section |
| 59-60 | ③ accept or reject the report | Entry, Decision points ③ |
| 62-65 | Nothing on splitting, review or verification; loom-code alone uses write-plan; Codex authorisation stop | Entry, Decision points |

## SKILL.md, Step 1

| Base | Rule | After |
|---|---|---|
| 69 | Evidence gaps use design-research, then resume | Entry, Step 1 |
| 71-72 | Read the interview; ask only missing fields, otherwise draft | Entry, Step 1 |
| 72 | No question quota | Interview, opening |
| 72 | Problems or outcomes may precede features | Entry, Step 1 |
| 73 | Decision points remain unchanged | Covered by Entry Step 4, "the only stop this station makes" |
| 75-76 | Cover people, workaround, outcomes, constraints, exclusions | Entry, Step 1 with the Step 2 sections |
| 76-77 | Product also covers urgency, alternatives, displaced work | Product, Value case question bank |
| 77-78 | GO or NO-GO with one reason; NO-GO is `status: withdrawn — <reason>`, then stop | Product, Value case question bank |
| 80-84 | Every question is type `what`; nothing needing code to answer; decide and record why | Entry, Step 1 |
| 81-82 | Ask nothing about how it should be built | Covered by Entry Step 1 type `what` and the read-code test |
| 84-85 | Continue until the sections fill without guessing | Entry, Step 1 |
| 89-90 | Problem holds pain, people, consequence; no diagnosis, file list or fix | Entry, Step 2 |
| 90-91 | Missing behaviour, workaround or consequence goes to Open questions, not inferred | Entry, Step 2, Open questions |
| 92-93 | Proposed outcome limits | Entry, Step 2 |
| 94-96 | Acceptance limits | Entry, Step 2 |
| 97-98 | Constraints limits | Entry, Step 2 |
| 99-100 | Value case content for a product | Product, Value case question bank |
| 100-101 | Count each missing answer; other confirmations are not evidence | Product, Value case question bank |
| 101-102 | Omit for obvious engineering value | Entry, Step 2 |
| 103-104 | Out of scope limits | Entry, Step 2 |
| 105-107 | Open questions content; both kinds block; downstream questions go in the hand-off | Entry, Step 2 |
| 109-114 | Tables and Mermaid allowed; Acceptance stays a list; diagrams at intent altitude; no identifiers in a product Problem, node ids included; text diagrams in chat | Entry, Step 2; the ban on UI reactions and state transitions is stated for a diagram in any section |

## SKILL.md, Steps 2 and 3

| Base | Rule | After |
|---|---|---|
| 118-120 | Language of each artifact | Entry, Step 2 |
| 122, 124 | Write from the template; originator | Entry, Step 2 |
| 125-126 | `kind:` choice | Covered by the Entry `kind:` definitions |
| 127-138 | `needs-design:` conditions (a) and (b), reason, both kinds, checker recompute | Entry, Step 2 |
| 140-141 | Example line | Entry, Step 2 |
| 143 | `status: open` until confirmation | Entry, Step 2 |
| 144-147 | `- none` when nothing is open; empty section fails | Entry, Step 2 |
| 149-150 | The gate performs the altitude pass | Covered by the Entry Step 4 gate, which states the pass |
| 152-159 | Product Problem in plain words; engineering may name paths | Entry, Step 2 gate |
| 163-166 | Read `PRINCIPLES.md` for a product; what ratified means; interview when it is not | Entry, Step 3 routes; Product "Product principles" |
| 167-168 | Now, same conversation; no separate stop, no question about doing it | Entry, Step 3; Product "Product principles" |
| 168-173 | Open with the translated template line | Product "Product principles"; the sentence stays in `templates/PRINCIPLES-interview.md` |
| 175-177 | Ask until clear, leave `ratified-by:` pending, restate in Step 4 | Product "Product principles" |

## SKILL.md, Step 4

| Base | Rule | After |
|---|---|---|
| 181-182 | One message, one stop | Entry, unchanged |
| 184-185 | Restate once facts are settled; read the template | Entry, item 1 |
| 187-192 | What yes authorizes; merge is separate; opt-out; never hidden or added later | Entry, item 1 |
| 192-194 | `publication:` only after the informed yes; opt-out leaves it absent | Entry, Step 5 item 1 |
| 196-201 | Engineering doors here; product doors, class (e) included, at ②; disclosed here when no spec | Entry, item 2; Product, last section |
| 201 | A later spec does not ask a settled question again | Product, last section |
| 201-206 | Five classes; disclose, not auto-ask; (a) alone or three trade-offs alone need no question | Entry, item 2 |
| 206-208 | Class (e) needs explicit consent without a fork | Entry, item 2 |
| 208-210 | Pinned or authorized by Constraints or `PRINCIPLES.md` (not by Acceptance): do not ask again, restate handling and consequence | Entry, item 2, after class (e) |
| 212-214 | Check: an axis pinned in Acceptance, Constraints or `PRINCIPLES.md` is not asked; comply and name the line | Entry, item 2, check gate |
| 214-221 | Measure, threshold, merge | Entry, item 2 |
| 221-222 | Fold the question in; no extra stop | Covered by Entry Step 4, "one message" and "only stop" |
| 224-228 | Disclose consequences and reasons; recommend one when an outcome is unresolved; no fork states consequence and safeguard | Entry, item 2 |
| 230-234 | Vendor question for `ask`, host-aware native question or fallback | Entry, item 3; wording in `second-vendor.md` |
| 232 | Missing line means `suggest` | Entry, item 3 |
| 235-236 | A direct request authorizes one review; disclose cost, egress, execution | Covered by `second-vendor.md`, `ask` paragraph |
| 237 | A fixed CLI adds no question | Entry, item 3 |
| 239-240 | Principles in the same message, same yes | Product "Product principles" |
| 242-244 | Engineering carried details as a table; empty list shows none | Entry, item 4 |
| 243 | Rows in the user's language | Covered by Entry Step 2, decision-point dialogue language |
| 244 | Same yes, no extra stop | Covered by Entry Step 4, "one message" |
| 244-248 | Product carried details at ②, never here | Entry, item 4 and Decision points ②; Product, last section |
| 250-261 | Complexity check | Entry, item 5, unchanged |
| 263-265 | What questions may ask, and where ② and ③ questions belong | Entry, question list |
| 265-267 | Decide implementation from repo evidence; `user-judgment-leak` | Entry, Step 1 |
| 269-270 | Record each question with its type | Entry, question list |
| 271-272 | No intent section for the list | Entry, "never in the intent" |
| 272-274 | Pass verbatim; receiver writes it to `## Questions asked` | Entry, Step 5 hand-off |
| 276-283 | Carried-details rules: explicit yes, unanswered dropped, no inference or usage context, quote words | Entry, carried-details list |
| 283-284 | List and flows stay outside the intent | Entry, "never in the intent"; Proposed outcome bars scenarios |
| 287 | No `confirmed` without an answer | Entry, Step 4 gate |
| 288-291 | One altitude pass; creates nothing new | Entry, Step 4 gate |
| 293-294 | Authorisation text stays out of sections | Entry, Step 4 gate |
| 294-295 | `publication:` frontmatter holds the authorisation | Covered by Entry Step 5 item 1 and `templates/intent.md` |
| 295-299 | One Constraints exception; direct request details go to JSON | Entry, Step 4 gate |
| 299-300 | Only actual questions in the hand-off | Entry, question list, "and only those" |
| 302-303 | Unknown surface needs `needs-design: yes`; internal files alone do not | Entry, Step 2 |
| 305-306 | Only user-supplied product claims | Entry, Step 2 |
| 306-308 | Open questions content; downstream in the hand-off | Entry, Step 2; the Step 5 hand-off list names them |
| 309 | Altitude pass before confirmation | Entry, Step 4 gate, "Before sending the message" |
| 309-314 | Material fork needs an explicit answer; reopen, stay `open`; `user-decided` versus `agent-decided` | Entry, Step 4 gate |
| 315-317 | Never confirm for the user; rewrite on no; no limit on rounds | Entry, Step 4 gate |
| 321-324 | On yes: status, publication, never derived | Entry, Step 5 item 1 |
| 324-325 | `ratified-by:` on the same yes | Product "Product principles" |
| 326-329 | Pin computed after all frontmatter | Entry, Step 5 item 1 |
| 331-333 | Changes need a new confirmation; byte-based confirmation; `review.bounded-episode` | Entry, Step 5 item 1 |
| 334-337 | Branch before the first commit; type list; reuse | Entry, Step 5 item 2 |
| 337-338 | Branch checked out elsewhere: work there | Entry, Step 5 item 2 routes; Branch |
| 338-340 | Create on the trunk; plain switch when it exists; no `-C`, no reset | Entry, Step 5 item 2 |
| 341-343 | Unrelated branch or detached: no commit, reset, discard or switch (`-c` included) | Entry, Step 5 item 2, "Anything else"; Branch |
| 343-346 | `git worktree add`, with and without `-b` | Branch |
| 346-350 | Move every uncommitted file of this change | Branch |
| 349-351 | `PRINCIPLES.md` as a diff; conflict stops and asks | Branch |
| 351-354 | Commit message; `needs-design:` verbatim in the body | Entry, Step 5 item 3 |
| 356 | write-plan runs the intent check | Entry, Step 5 hand-off |

## SKILL.md, Step 5

| Base | Rule | After |
|---|---|---|
| 361-362 | Everything after lives on the branch; small changes keep the policy | Entry, Step 5 |
| 363-364 | Observation authorizes nothing; withdrawal removes `publication:`, commit first | Entry, Step 5 |
| 365-367 | `--goal local`; delivery observation | Entry, Step 5 |
| 369-372 | Route by `needs-design:` | Entry, Step 5 |
| 374-377 | Change-id and questions in the hand-off | Entry, Step 5 |
| 379-383 | Carried details verbatim; forced `spec-minimal`; empty list adds nothing | Entry, Step 5 |
| 385-387 | write-plan does not repeat ① | Entry, Step 5 |
| 387-391 | Say where ② happens; engineering has no further stop | Entry, Step 5; the place is defined in Decision points ② |

## references/interview.md

| Base | Rule | After |
|---|---|---|
| 3-7 | Only type `what`; the others belong to later stations | Covered by Entry Step 1 and the question list |
| 9-11 | One question at a time; reject aspirations, ask for an example | Interview, opening |
| 13-16 | Gap-driven; stop when fields fill; no fixed count | Interview, opening; Entry, Step 1 |
| 20 | Domain terminology | Interview, Domain terminology |
| 20 | Do not ask the user to choose implementation details | Covered by Entry Step 1, type `what` |
| 24-40 | New idea: definition, offer, exception, returning result | Interview, New idea |
| 39-40 | Other requests get no offer | Interview, New idea definition, "get no offer" |
| 42-53 | Engineering questions 1-6 | Interview, Engineering question bank |
| 55-70 | Product questions 1-10 | Product, Product question bank |
| 72-84 | Value questions 1-3, GO rules, preserved reasoning | Product, Value case question bank |
| 88-93 | Engineering pair | Interview, Engineering question bank |
| 90-91 | Decide a design fork yourself and note the reason | Covered by Entry Step 1, "decide it yourself later" |
| 95-106 | Product and value pairs | Product |
| 110-113 | Acceptance decidable in a clean environment; failing and passing example | Entry, Step 2, Acceptance |
| 114-116 | No scenarios, UI placement, transitions or steps | Entry, Step 2, Acceptance and Proposed outcome |
| 118-119 | Keep the list of questions with types while asking | Interview, opening; format in Entry, question list |

## Unmapped, listed openly

No rule was found without a new place or a covering rule. These non-rule
sentences are gone:

- Base 274: "Unrecorded questions make the flow look quieter than it is" (reason).
- Base 330: the prose explanation of what the hash excludes; the command and the
  comment in `templates/intent.md` show it.
- Base 153: the comment explaining what `gate:` markers are.
- Base 114, 353-354 and 386-387: the reasons after "not Mermaid" (a terminal shows
  raw code), "verbatim" (the checker compares character for character) and
  "write-plan will not run ① again" (`status:` is already `confirmed`).
- Interview 7: "they are listed nowhere in this file, on purpose".

Placement change to check: the save steps moved from Step 4 to Step 5. The gate
`capture-intent.no-confirmed-without-restatement` still spans them. Base 302-308
(unknown surface, product claims, Open questions) moved from that gate to Step 2,
so those lines no longer sit inside gate markers.
