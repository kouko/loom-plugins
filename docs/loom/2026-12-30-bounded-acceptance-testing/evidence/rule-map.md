# Rule map — acceptance testing rules, base 9ccee64af to this change

One row per obligation, permission, exception or limit in the base text.

- **kept**: same rule, in the same or shorter words.
- **reworded**: same condition and direction in other words or another place.
- **merged**: the clause is gone; the named surviving text covers it.
- **removed**: the rule is gone. The last column says why: it follows from a
  principle, no harm comes without it, one tester per row makes it unnecessary,
  or it was only an explanation or a pointer.

"Tester" is `loom-code/agents/acceptance-tester.md`: "P1" to "P5" are its
principles and "S1" to "S4" its steps; the opening and the last two sections are
named in words. "Template" is
`loom-code/skills/closing-review/references/acceptance-test-report.md`; its
sections are named by heading, and "Intro" is the text before the report block.

"Acceptance" and "Fixes" are `acceptance.md` and `fixes.md` in
`loom-code/skills/closing-review/references/`; "Closing" is
`loom-code/skills/closing-review/SKILL.md`. "Capture" is
`loom-design/skills/capture-intent/SKILL.md`, and "Confirm" is
`loom-code/skills/write-plan/references/confirm-intent.md`.

`wc -w`, with the added rules included:

| File | Base | Now |
|---|---|---|
| Tester | 1,315 | 871 |
| Template | 1,025 | 843 |
| Acceptance | 774 | 657 |
| Fixes | 265 | 204 |
| Capture | 2,577 | 2,669 |
| Confirm | 1,697 | 1,789 |
| Total | 7,653 | 7,033 |

## acceptance-tester.md

| # | original rule | original place | now | where it is now, or why it was removed |
|---|---|---|---|---|
| 1 | Dispatched fresh-context by closing-review; builds and runs the change in a clean environment; walks every Acceptance line; writes the report | frontmatter | kept | Tester frontmatter |
| 2 | Never an agent that implemented the change | frontmatter, Role | kept | Tester frontmatter, P1 |
| 3 | Reusable through `subagent_type` | frontmatter | kept | Tester frontmatter |
| 4 | Try the change as its user would and write down what happened | Role | kept | Tester Role, P1 |
| 5 | Do not fix anything | Role | merged | Tester P4 |
| 6 | The report is kept in the user's language (pointer to the charter in `contract/manifest.yaml`) | Given | merged | Tester S3; Template Intro |
| 7 | The template is the report's section list | Given | merged | Tester S3, "The template gives the shape of both"; Template Intro |
| 8 | Inputs: change id, repo, `HEAD`, intent, spec when one exists, template path | Given | kept | Tester, opening |
| 9 | The intent's Acceptance lines are the script | Given | merged | Tester, opening, what a row is |
| 10 | A re-run also gets the earlier report and evidence paths and the fix's commit range | Given | reworded | Tester, opening, "after a fix, what to re-test"; Acceptance "Dispatch" lists the inputs |
| 11 | The station says whether `package-tests` is skipped and `finalize-review` will run | Given | removed | No harm without it: only rows 43 and 44 used it. Skipped steps still reach the user through Template "Steps you told me to skip" |
| 12 | The station hands over every dismissed finding of severity `important` or worse, with its reason | Given | removed | No harm without it: the main agent, who dismissed it, writes it in the report (Acceptance "Fix before review" and "After review") |
| 13 | Given a directory outside the repository, write every file there and return that report path | Given | kept | Tester S3; the path is the `report` field of S4 |
| 14 | A row is one Acceptance line or, for a product change, one UI flow of the retained spec; spec skipped: use the intent | Given | kept | Tester, opening. The skipped-spec clause was removed: there is then no spec to read |
| 15 | By default the rows are all of them | Given | kept | Tester, opening |
| 16 | In a split, judge only your rows and your share; parts outside the share are not untried | Given | removed | One tester per row makes it unnecessary |
| 17 | Share = own rows whole, minus operations left out, plus operations you are named for on each listed row | Given | removed | One tester per row makes it unnecessary |
| 18 | Start from `git worktree add <path> HEAD` or a fresh clone, never a tree someone has worked in | S1 | kept | Tester P1 "a clean copy", S1 |
| 19 | "Tried on" names the exact HEAD tested | S1 | kept | Tester S1 |
| 20 | Follow the project's own setup instructions from its README | S2 | kept | Tester S1 |
| 21 | Setup that does not work is the first finding | S2 | removed | No harm without it: it is a defect, and S4 returns defects as `findings` |
| 22 | The setup check (installs or loads, is usable) happens on every run, re-runs included, even when tests cover every row | S2 | kept | Tester S1 |
| 23 | Say so when any step needs a credential, service or file you lack | S2 | merged | Tester S2, "`not verified`, with the reason" |
| 24 | Never invent a stub and report success | S2 | removed | Follows from P3: a stub in place of the real thing counts as untested, so its row cannot be `works` |
| 25 | After a fix, re-test only the rows it could affect, and the share of each in full | S3 | kept | Tester "After a fix", first table row, which also names every row that failed |
| 26 | In full means every surface the row names in your share | S3 | kept | Tester "After a fix", "everything it names" |
| 27 | On a re-test, a passing covering test counts, and so does trying by hand | S3 | removed | Follows from P3 and P5, which hold on every run |
| 28 | Never re-test only the part the fix touched | S3 | merged | Tester "After a fix", "Re-test in full everything it names", with no row left out; for a part checked by sample, A6 says what "in full" means |
| 29 | Mark every other row `carried over — <one-line reason>` in the Re-run column | S3 | kept | Tester "After a fix"; the column is in Template "What you asked for" |
| 30 | Check each carry-over reason against the fix diff; any doubt means re-testing the share in full | S3 | reworded | Tester "After a fix". The doubt clause follows from "Row that failed, or that the fix could affect", which is re-tested in full |
| 31 | Leave the package suite to `finalize-review`; never run it in full | S4 | kept | Tester S2 |
| 32 | Before trying a row, read the tests that may cover it and compare them with every part it names | S4 | reworded | Tester S2, "Look for tests that cover it and run those, then try the rest yourself" |
| 33 | A skipped test covers nothing | S4 | merged | Tester P3 |
| 34 | A test whose stand-in replaces the part the row names covers nothing of that part | S4 | merged | Tester P3, one sentence for tests and own tries |
| 35 | All parts covered: run only those tests, no second check by hand or script; pass, fail and none-run verdicts | S4 | merged | Tester P5 and the verdict list in S2. A covering test that cannot run no longer ends the row: the tester tries that part |
| 36 | Some parts covered: run those tests, try only the rest; when it is `works`; any test failure is `fails` | S4 | merged | Tester S2 |
| 37 | No part covered: try the whole share as a user would | S4 | merged | Tester S2, "try the rest yourself"; P1 |
| 38 | Reading the code, or a suite run still to come, is not a result | S4 | kept | Tester P3 |
| 39 | A part checked only with a stand-in counts as untested and untried | S4 | kept | Tester P3 |
| 40 | What a stand-in is: mock, stub, fake or simulated run | S4 | kept | Tester P3 |
| 41 | A stand-in for something the row does not name does not matter | S4 | merged | Tester P3, "for what the row names" |
| 42 | Any part neither tested nor tried: `not verified` with the reason, never `works`; `fails` if something failed | S4 | merged | Tester S2, the verdict list |
| 43 | A `works` row settled by tests says they passed and names the automated test suite in the fixed words | S4 | removed | No harm without it: the row says what was seen (P3), and the checker still blocks on the suite |
| 44 | Exception: `package-tests` or `finalize-review` skipped, then it reports only its own tests | S4 | removed | It was the exception to row 43 |
| 45 | The suite command goes in the evidence file | S4 | removed | It served row 43. Template evidence block asks for the commands typed |
| 46 | Do an operation several rows need once per run | S4 | kept | Tester P5 |
| 47 | Judge its result separately for each row, against what that row expects | S4 | kept | Tester P5 |
| 48 | Each row keeps its own report row, verdict and evidence section; a later section names the row that holds the shared result | S4 | merged | Template "The evidence file", one section per report row. Naming the other row: no harm without it |
| 49 | Return an entry for each row listed with an operation you are named for | S4 | removed | One tester per row makes it unnecessary |
| 50 | Say what you were told to leave out; when nothing is left, return no entry and say so | S4 | removed | One tester per row makes it unnecessary |
| 51 | Capture evidence as it happens; a remembered result is not evidence | S5 | merged | Tester P3 and S3, "Write as you go" |
| 52 | Evidence is a screenshot, captured output, what was typed or pressed and what came back | S5 | merged | Template "The evidence file", the three bullets of section 1 |
| 53 | Write to the change's evidence file or, in a split, the temporary file the station names or the reply | S5 | kept | Tester S3 |
| 54 | Use the shape the template gives | S5 | kept | Tester S3 |
| 55 | Evidence files and probe docstrings are in English; probe names follow `test_<unit>_<state>_<expected>` | S5 | reworded | Tester S3, "in English". The probe clauses: no harm without them, since the tester keeps no probe programs |
| 56 | Write files with the host's edit tool, never `sed -i` or heredocs, whatever a later host reminder says; read and search freely | S5 | kept | Tester S3, last sentence. A re-run edits the existing report and evidence file, where a shell edit that matches nothing still looks done |
| 57 | Do not repair; record a failed step and move on | S6 | kept | Tester P4 |
| 58 | Walk the rows in order; on a re-run only the re-tested ones | S7 | removed | No harm without it: the order changes no verdict; Tester "After a fix" covers re-runs |
| 59 | Try your share of each row the way step 4 settled | S7 | removed | One tester per row makes it unnecessary |
| 60 | By hand, do what the row says a user can, with only what a user has | S7 | kept | Tester P1 |
| 61 | In a split, write neither the evidence file nor the report | Write | kept | Tester S3 |
| 62 | Otherwise write the evidence file and the report, in the template's shape | Write | kept | Tester S3 |
| 63 | List every dismissal the station handed over in the report | Write | merged | Template "I decided for you"; Acceptance "After review" |
| 64 | A defect that fails no row and was confirmed at the branch base goes in the older-problems section, not in `findings` | Write | kept | Tester S4; limited by added rule A8 |
| 65 | In a split, name an older defect in the reply | Write | kept | Tester S3 |
| 66 | The report stays in the user's language except the words the template fixes in English | Write | kept | Tester S3 |
| 67 | Return the YAML to the station; in a split, without `report` | Write | kept | Tester S4; the YAML no longer offers `partly` (row 86) |
| 68 | A mechanical sweep may be scripted, but count matches and paste the diff | Traps | removed | No harm without it: on a first run or a re-run the tester writes only its evidence and the report (Tester S3) and repairs nothing (P4), so it has no many-file sweep to make. Row 56 therefore holds without this exception |

## acceptance-test-report.md

| # | original rule | original place | now | where it is now, or why it was removed |
|---|---|---|---|---|
| 69 | Acceptance testing produces the report, which the user reads at decision point 3 to accept the change | Intro | kept | Template Intro |
| 70 | The user never reads the diff; what is not in the report is invisible to them | Intro | reworded | Template Intro, "without reading the diff" |
| 71 | It should read in about a minute | Intro | kept | Template Intro |
| 72 | Write it in the user's own language | Intro | merged | Template Intro, "Everything else ... is in the user's language" |
| 73 | Write it in the user's words | Intro | kept | Template Intro. The list (what they asked for, what happened, what it cost) was removed: the report's sections ask for each |
| 74 | Technical terms stay in English | Intro, stated twice | merged | Template Intro, once |
| 75 | No file paths except the line pointing to the evidence file, no function names, no loom vocabulary | Intro | kept | Template Intro |
| 76 | Every section is required | Intro | kept | Template Intro |
| 77 | A section with nothing to say says so in one line | Intro | merged | Template Intro "even with nothing to say", with the "Nothing" line each section gives |
| 78 | The "Tried on" sentence stays in English, starts its line, reaches the sha on that line, appears once | Intro | kept | Template Intro |
| 79 | A Verdict cell holds only one of the four English words | Intro | reworded | Template Intro, with three words (row 86) |
| 80 | Both are plain text: no backticks, no bold, no translation beside a verdict | Intro | kept | Template Intro |
| 81 | Everything else, headings and table headers included, is in the user's language | Intro | kept | Template Intro |
| 82 | The reason for an unfixed important finding is one unbroken plain-text line, the same words as `unfixed` | Intro | kept | Template Intro |
| 83 | How each line was tried, the commands, output and `file:line` go to the evidence file; the report carries the verdicts | Intro | merged | Template, report block's second sentence; "The evidence file"; Intro's ban on paths |
| 84 | Report title, "Tried on" sentence, pointer to the evidence file | report block | kept | Template report block |
| 85 | The table's five columns; the Acceptance line verbatim; one plain sentence for what happened | report block | kept | Template "What you asked for" |
| 86 | Verdict is one of works, partly, not verified, fails | table note | reworded | Template Intro, without `partly`: no rule in the base or now says when to use it, and the verdict list in Tester S2 always gives one of the other three. The checker still accepts it in existing reports |
| 87 | One row per Acceptance line; for a product change, one more per UI flow in the spec | table note | kept | Template table note |
| 88 | Re-run cell: a dash on a first run, "re-tested", or "carried over" with a one-line reason | table note | kept | Template table note |
| 89 | A re-tested row carries no reason | table note | kept | Template table note |
| 90 | The data paragraph is always present; the fixed "Nothing" line; otherwise what changed, whether the old form can be read, where the backup is | data section | kept | Template, same section |
| 91 | List every fork resolved without asking and every important or worse finding dismissed or left unfixed, one bullet each, with the three bullet shapes and the "Nothing" line | "I decided for you" | kept | Template, same section |
| 92 | List every defect found that the change did not cause, one bullet each in plain words: what goes wrong and when | older-problems section | reworded | Template, same section, limited by added rule A8; "what goes wrong" and "when" are in the bullet |
| 93 | The older-problems "Nothing" line | older-problems section | kept | Template, same section |
| 94 | List every changed program, script or hook no automated test runs, one bullet each in plain words, saying what the code does | untested-code section | kept | Template, same section; "what the code does" is in the bullet |
| 95 | A kept attempt to break the change counts as a test | untested-code section | kept | Template, same section |
| 96 | The untested-code "Nothing" line | untested-code section | kept | Template, same section |
| 97 | List every step skipped on instruction, read from the committed lines in the plan's Risks and the intent's Constraints, with the date | skipped-steps section | kept | Template, same section; the date is in the bullet |
| 98 | Describe a skipped step by what it would have done, not its record id | skipped-steps section | kept | Template, same section, with one example instead of three |
| 99 | The skipped-steps "Nothing" line | skipped-steps section | kept | Template, same section |
| 100 | Open questions in the user's terms, each answerable with a sentence, or "Nothing." | last section | kept | Template, same section |
| 101 | The evidence file is plain markdown, never executable, never starting with `#!` | "The evidence file" | kept | Template, same section |
| 102 | One section per report row under the same number, and a dated section for each re-run | "The evidence file" | kept | Template, same section |
| 103 | Shape of the evidence file: how tried, what came back trimmed to what backs the verdict, evidence | evidence block | kept | Template, same section; the empty second-row sample was removed as repetition |
| 104 | A re-tested entry covers every surface the line names | evidence block | merged | Tester "After a fix", "everything it names" |
| 105 | A carried-over reason is checked against the fix | evidence block | kept | Template evidence block; Tester "After a fix" |
| 106 | A "works" without a screenshot, captured output or named test makes the report unusable | "What makes a report unusable" | kept | Template, same section. The base clause that the runner's word is no evidence merged into Tester P3 |
| 107 | A missing data paragraph makes the report unusable, because clean-copy testing cannot show that harm | "What makes a report unusable" | kept | Template, same section |

## Added rules

| # | added rule | where |
|---|---|---|
| A1 | A row may name a program check on every item and a number sampled for judgement; do exactly that, without favouring easy items | Tester P2, which also has the sampled items listed in the evidence |
| A2 | Unsampled items are not untried; an error in a sampled item makes the row `fails` | Tester P2, "judge the stated number"; S2, "even one sampled item" |
| A3 | Check every item when no sample is stated, or for money, deleting or rewriting existing data, or permissions, even if one is stated | Tester P2 |
| A4 | "What happened" says how many were sampled out of how many, or that the result rests on the recorded runs plus one new run of each version | Template table note |
| A5 | In a split, the reply carries the sample counts | Tester S3 |
| A6 | When a row is re-tested, "in full" means, for a part checked by sample: run the program check on every item; if a sampled item failed, check all items for that class of error; then judge every sampled item that failed or that the fix changed, plus the row's stated number of items not sampled before, or all that remain if fewer. The rest of the row is re-tested too | Tester "After a fix", the paragraph below the table; the first table row covers the rest of the row |
| A7 | A measurement record may settle a row together with one new run for each version the row compares (one if it compares none), under stated conditions, including the full raw output of every run the row requires; they agree only when each new result is at most 10% below the lowest or above the highest recorded for that version and the new run alone would give the row the same verdict; otherwise measure in full | Tester "Long or repeated measurements" |
| A8 | An older problem this change makes worse, more frequent or newly relevant to its result goes in `findings` with its present severity | Tester S4; Template older-problems section |
| A9 | An implementer who takes such a measurement saves its command, full raw output and measured commit in the change's `evidence/` folder: commit the code, measure that commit, then commit the record, which may be a commit of its own | `loom-code/agents/implementer.md`, Role contract 3 and 6 |
| A10 | While a row is not `works` or an `important` or `fatal` finding is open, dispatch no reviewer: fix all of them in one Build round, re-test the affected rows and the fixed findings, commit the updated report | Acceptance "Fix before review" |
| A11 | Such a round uses no review round; after two fix rounds, or when a fix needs a changed requirement, stop and tell the user what still fails | Acceptance "Fix before review" |
| A12 | A `nit` starts no fix; a finding may be dismissed because evidence shows it is wrong, or left unfixed under the fixes procedure, with the reason in the report, but a failed row cannot be dismissed | Acceptance "Fix before review": a `nit` starts no fix and goes to the review record, and a fix is due for "every failed row" |
| A13 | A `not verified` row no fix can settle keeps its verdict, the user is told what is missing, and review goes on | Acceptance "Fix before review", last table row. An earlier draft's clause on re-testing such a row was dropped: no harm without it, the user is told either way |
| A14 | Problems found while the package suite still runs wait for its end and go to Build with its failures | Acceptance "Assemble" |
| A15 | Problems the re-test finds after a reviewer fix join that round and are fixed before the reviewers confirm, in at most two fix rounds after that one; if any remains, stop and tell the user | Fixes, third paragraph |
| A16 | After a fix, the tester also re-tests each fixed finding the station names, even one belonging to no row | Tester "After a fix"; Acceptance "Dispatch" now hands those findings over |
| A17 | Each row belongs to exactly one tester, and rows that need the same operation go to the same one | Acceptance "Dispatch" |
| A18 | An Acceptance line that covers many items of the same kind says what a program checks on every item and, for judgement a program cannot make, how many items are sampled; this is agreed scope, not a test step | Capture Step 2, "Acceptance"; Confirm, the Acceptance rule inside the gate |
| A19 | Choose the number for each change and show the scope in the confirmation message, so the user confirms it with the intent | Same two places in Capture and Confirm |
| A20 | Never sample a line about money, deleting or rewriting existing data, or permissions; a line that states no sample is checked in full | Same two places in Capture and Confirm; A3 is the tester's side |

## acceptance.md and fixes.md

| # | original rule | original place | now | where it is now, or why it was removed |
|---|---|---|---|---|
| 108 | Run acceptance testing on every change, except for the user's recorded skip and the checker's narrow-change rule | acceptance, first paragraph | kept | Acceptance "Decide" |
| 109 | Never omit it on your own judgement, even when tests already cover every line | acceptance, first paragraph | merged | Acceptance "Decide", "every change, with two exceptions"; Closing §1, "skip a step only when the user tells you to" |
| 110 | Ask the checker about the narrow-change rule unless the skip is recorded or a report is committed | acceptance, checker paragraph | kept | Acceptance "Decide" |
| 111 | The input JSON, its place outside the repository, the command, and reading only the listed results | acceptance, checker paragraph | kept | Acceptance "Decide" |
| 112 | `finalize.acceptance` listed: run testing | acceptance, checker list | kept | Acceptance "Decide" |
| 113 | `finalize.delta` or `finalize.digest` listed, cannot run, or skipped: run testing | acceptance, checker list | kept | Acceptance "Decide", which names `finalize-review` as what cannot run or is skipped. The reason (exemption is unproven) was removed as explanation |
| 114 | None listed: no report is required, go to §4 | acceptance, checker list | reworded | Acceptance "Decide", "go to §4" |
| 115 | On every dispatch, tell the tester whether `package-tests` or `finalize-review` is skipped | acceptance, dispatch inputs | removed | No harm without it: see row 11 |
| 116 | Hand over every dismissed finding of severity `important` or worse | acceptance, dispatch inputs | removed | No harm without it: see row 12 |
| 117 | After a fix, also pass the earlier report and evidence paths and the fix's commit range | acceptance, dispatch inputs | kept | Acceptance "Dispatch" |
| 118 | The tester's steps 3 and 4 govern what is re-tested and how a row is tried | acceptance, dispatch inputs | removed | A pointer; the tester's own file states the rules |
| 119 | Start testing while Build's package suite still runs | acceptance, suite paragraph | kept | Acceptance "Dispatch", last paragraph |
| 120 | Until the suite ends, write nothing in the worktree, commit nothing, do not move HEAD; testers get a directory outside the repository | acceptance, suite paragraph | kept | Acceptance "Dispatch", last paragraph |
| 121 | When the suite passes, place the files at the canonical paths and commit them | acceptance, suite paragraph | kept | Acceptance "Assemble" |
| 122 | On any other end, return the change to Build, keep the files, and re-test against them after the fix | acceptance, suite paragraph | reworded | Acceptance "Assemble". Keeping the files follows from "Dispatch", which hands the earlier report and evidence to the re-test |
| 123 | Re-test in the same way when a later trunk sync changes the content | acceptance, suite paragraph | kept | Acceptance "Assemble" |
| 124 | Settle the split and the shared operations before any dispatch | acceptance, split paragraph | removed | No harm without it: Acceptance "Dispatch" states the split first |
| 125 | Independent lines: split by default across parallel fresh-context testers in the same turn | acceptance, split paragraph | kept | Acceptance "Dispatch", for the rows that share no operation |
| 126 | A per-line tester returns its results or writes a separate temporary file, never the two canonical files | acceptance, split paragraph | merged | Acceptance "Dispatch", "its own temporary file", and "Assemble", one writer; Tester S3 |
| 127 | For a shared operation, name one tester, give it every row that needs it, and count it as assigned to each | acceptance, shared-operation paragraph | removed | One tester per row makes it unnecessary; replaced by A17 |
| 128 | That tester judges its own rows whole and returns an entry for each other row, judged only on what the row expects from the operation | acceptance, shared-operation paragraph | removed | One tester per row makes it unnecessary |
| 129 | Tell the other testers which operation to leave out | acceptance, shared-operation paragraph | removed | One tester per row makes it unnecessary |
| 130 | Dispatch the tester fresh-context, never an agent that touched the change, with the report format | acceptance, dispatch paragraph | kept | Acceptance "Dispatch" |
| 131 | A tester that is not one of a split writes the report and evidence itself | acceptance, dispatch paragraph | kept | Acceptance "Assemble", "the only tester" |
| 132 | Only one assembler, a fresh-context tester or the orchestrator, writes the two canonical files | acceptance, dispatch paragraph | kept | Acceptance "Assemble" |
| 133 | An assembling orchestrator copies verdicts and evidence verbatim | acceptance, dispatch paragraph | kept | Acceptance "Assemble" |
| 134 | Exception: a row with several entries takes the lowest verdict, in the given order, and keeps all evidence | acceptance, dispatch paragraph | removed | One tester per row makes it unnecessary |
| 135 | No entry and no word that nothing was left: `not verified`, unless another entry is `fails` | acceptance, dispatch paragraph | reworded | Acceptance "Assemble": a row nobody returned goes to a new tester once, and is `not verified` if it still has no result; one tester per row makes the rest unnecessary |
| 136 | Commit the report and evidence before `finalize-review`, which reads the tested commit from the "Tried on" line | acceptance, commit paragraph | kept | Acceptance "Assemble"; Closing §3 also puts the commit before the first reviewers |
| 137 | Later valid edits to the report or directly under `evidence/` keep the digest; files in subdirectories change it | acceptance, commit paragraph | removed | No harm without it: `convergence.md` says publication-only edits do not change the digest, and the checker refuses an attestation that no longer matches |
| 138 | Complete the report once the reviewers have returned | acceptance, completion paragraph | kept | Acceptance "After review" |
| 139 | Do so before the final review input or, with finalization skipped, before Ship | acceptance, completion paragraph | merged | `finalization.md`, "For the final input, first complete the committed report"; Closing "Handoff" for skipped finalization |
| 140 | Add each dismissed or unfixed finding of severity `important` or worse, with its reason | acceptance, completion paragraph | kept | Acceptance "After review" |
| 141 | Add each older defect a reviewer, a tester or Build's adversarial step reported in any round | acceptance, completion paragraph | kept | Acceptance "After review" |
| 142 | Add each changed program, script or hook that no suite test and no kept adversarial case runs | acceptance, completion paragraph | kept | Acceptance "After review" |
| 143 | Find those files by reading the tests, without a coverage tool, also when `package-tests` is `none` or skipped | acceptance, completion paragraph | reworded | Acceptance "After review", "found by reading the tests"; the other clauses follow from it |
| 144 | Those files do not block the change | acceptance, completion paragraph | kept | Acceptance "After review", "it blocks nothing" |
| 145 | Commit that edit; it changes no Acceptance verdict | acceptance, completion paragraph | kept | Acceptance "After review" |
| 146 | With no report, tell the user the same items in the conversation before Ship, in plain words | acceptance, completion paragraph | kept | Acceptance "After review" |
| 147 | `acceptance-test` skipped: tell the user before Ship every step skipped by instruction, from the committed lines, by what it would have done | acceptance, last paragraph | kept | Acceptance "After review" |
| 148 | Do not describe a skipped step by its record id | acceptance, last paragraph | merged | Acceptance "After review", same sentence as row 147, "what each ... step would have done, in plain words" |
| 149 | Fix the findings of one round together, once | fixes, first paragraph | kept | Fixes, first paragraph |
| 150 | Before any fix, collect every fatal or important finding all the reviewers returned on the content they read | fixes, first paragraph | kept | Fixes, first paragraph |
| 151 | Collect the acceptance testing's findings and the committed report with them | fixes, first paragraph | reworded | Changed by A10 and A15: Acceptance "Fix before review" settles them before dispatch; after a fix they join the round, Fixes, third paragraph |
| 152 | A `nit` stays in the review record, outside the fix round | fixes, first paragraph | kept | Fixes, first paragraph |
| 153 | Findings of one defect class, named from the findings' words, go as one hand-off naming every instance; others separately | fixes, second paragraph | kept | Fixes, second paragraph |
| 154 | All hand-offs go in the same fix round, before the reviewers resume | fixes, second paragraph | merged | Fixes, first paragraph, "Fix them together, once"; third paragraph, "before all the same reviewers confirm together" |
| 155 | All the same reviewers then confirm at the same time | fixes, second paragraph | kept | Fixes, third paragraph |
| 156 | A passing verdict does not settle its important finding; take one of two ways | fixes, lone-finding section | kept | Fixes, same section |
| 157 | Default: fix it through Build, within the episode's rounds | fixes, lone-finding section | kept | Fixes, same section |
| 158 | Or leave it unfixed with the reason in the report, only when the fix costs more than the harm, is outside the confirmed scope, or the finding is rebutted and still held | fixes, lone-finding section | kept | Fixes, same section |
| 159 | A rebutted finding still held counts as left unfixed; the rebuttal is the reason | fixes, lone-finding section | kept | Fixes, same section |
| 160 | Give the same text as `unfixed` | fixes, lone-finding section | merged | `finalization.md`, "the reason copied word for word from that report" |
| 161 | Writing the reason needs no new round | fixes, lone-finding section | merged | `convergence.md`, "publication-only edits do not change it"; `refusal.md`, first paragraph |
| 162 | No report because of the narrow-change rule: run §3 first to produce one | fixes, last paragraph | kept | Fixes, last paragraph |
| 163 | Acceptance testing skipped by the user: fix the finding, since no report can hold a reason | fixes, last paragraph | kept | Fixes, last paragraph. The reason was removed as explanation |

## capture-intent/SKILL.md

Only rules on writing Acceptance lines or on how acceptance is decided are
mapped; rules on other subjects, or on the intent as a whole, are outside this
map. Outside the mapped rules the diff changes nothing; it adds A18 to A20 and
re-wraps the lines after them.

| # | original rule | original place | now | where it is now, or why it was removed |
|---|---|---|---|---|
| 164 | Acceptance stays a numbered list, even where a section may use a table or a flowchart | Step 2, tables and diagrams | kept | Capture, same place |
| 165 | Acceptance holds numbered observable delivery outcomes that testing in a clean environment can decide pass or fail | Step 2, "Acceptance" | kept | Capture, same place |
| 166 | No value claim, scenario, test step, UI placement, architecture or task split | Step 2, "Acceptance" | kept | Capture, same place; A18 says a stated sample is not a test step |
| 167 | One example that fails and one that passes | Step 2, "Acceptance" | kept | Capture, same place, now after A18 to A20 |
| 168 | Acceptance never requires the full test suite or CI to pass, since that result may not exist yet | Step 2, "Acceptance" | kept | Capture, same place |
| 169 | If the user asked for it, record only that part in Constraints | Step 2, "Acceptance" | kept | Capture, same place |
| 170 | Every other outcome named beside it gets its own Acceptance line | Step 2, "Acceptance" | kept | Capture, same place |
| 171 | When the change itself alters test or CI behaviour, that behaviour stays in Acceptance | Step 2, "Acceptance" | kept | Capture, same place |
| 172 | At the end the user accepts or rejects the report, which shows how each Acceptance line was tried and what happened | Decision points, ③ | kept | Capture, same place |
| 173 | Nothing about verification is put to the user | Decision points | kept | Capture, same place; A19 shows the agreed scope as part of the Acceptance line |
| 174 | A `done` question belongs to decision point ③ and is not asked at this station | Step 1, hand-off lists | kept | Capture, same place |
| 175 | Acceptance test reports use the user's language | Step 2, first paragraph | kept | Capture, same place |
| 176 | The hand-off says that an engineering change has no stop until acceptance | Step 5, hand-off message | kept | Capture, same place |

## confirm-intent.md

The same limits apply. Outside the mapped rules the diff changes nothing; it
adds A18 to A20, and the `;` before them became a full stop.

| # | original rule | original place | now | where it is now, or why it was removed |
|---|---|---|---|---|
| 177 | Acceptance stays a numbered list, even where a section may use a table or a flowchart | paragraph before the gate | kept | Confirm, same place |
| 178 | Acceptance holds each observable delivery outcome | gate, section contents | kept | Confirm, same place |
| 179 | Not value, complete scenarios, UI placement, state transitions, test steps or implementation | gate, section contents | kept | Confirm, same place; A18 says a stated sample is not a test step |
| 180 | Acceptance never requires the full test suite or CI to pass, since that result may not exist yet | gate, after the section contents | kept | Confirm, same place |
| 181 | If the user asked for it, record only that part in Constraints | gate, after the section contents | kept | Confirm, same place |
| 182 | Every other outcome named beside it gets its own Acceptance line | gate, after the section contents | kept | Confirm, same place |
| 183 | When the change itself alters test or CI behaviour, that behaviour stays in Acceptance | gate, after the section contents | kept | Confirm, same place |
| 184 | Whether it worked is an allowed question type, and it belongs to decision point ③ | question types | kept | Confirm, same place |
| 185 | The restatement preserves supplied ordering and conditions that affect acceptance | message item 1 | kept | Confirm, same place |
| 186 | The restatement covers scope and acceptance, last in its order | message item 1 | kept | Confirm, same place |
