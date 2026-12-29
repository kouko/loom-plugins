# Agent trial of the acceptance rules, old text against new text

No test pins the new sentences. Instead, fresh agents that had seen neither the
change nor each other answered the same 16 cases, two from the rules at
`9ccee64af` and two from the rules at `780cffaef`. Each agent read only the
rule files and the cases. The answers are copied unedited below.

| Case | Acceptance | Old text (both agents) | New text (both agents) |
|---|---|---|---|
| C1 many items | 1 | no sample stated; rules silent | program check on all, stated sample, shown to the user |
| C2 rewriting existing data | 1, 3 | all 3,000 | all 3,000, sampling refused by rule |
| C3 ordinary feature | 1 | no scope clause | no scope clause |
| C4 agreed sample | 2 | followed the line; choice of sample not covered | followed the line; report says 20 of 600 |
| C5 no sample stated | 3 | all 600 | all 600 |
| C6 error in the sample | 4 | `fails`; what to re-sample not covered | `fails`; all 600 for that error, then 20 unseen |
| C7 complete, current record | 5 | full series, about 72 minutes | check the record and run once |
| C8 later change affects it | 5 | full series | full series |
| C9 raw output missing | 5 | full series | full series |
| C10 run disagrees | 5 | full series | full series |
| C11 older problem made worse | 7 | finding, by own reading; rules silent | finding, by rule |
| C12 older problem untouched | 7 | older-problems section | older-problems section |
| C13 failed row before review | 6 | reviewers dispatched first | fix, re-test, then reviewers |
| C14 important finding before review | 6 | reviewers dispatched first | fix or recorded reason, then reviewers |
| C15 nit before review | 6 | reviewers dispatched | reviewers dispatched |
| C16 findings after review | 6 | one fix round, then confirmation | one fix round, re-test, then confirmation |

Both new-text agents flagged how much "run once" means, how a run "agrees" with
the record, which rounds "two such rounds" counts, and who confirms a finding
that belongs to no row. Those sentences were corrected after this trial.

## The cases

### Rule trial: cases

Answer every case only from the rule files you were given. Do the part of the
role named in each group. Do not guess what the rules "should" say: when they
do not settle something, write `rules silent` and then what you would do.
Invent no facts beyond the case. Each answer: the decision in at most four
short lines, then the rule sentence you relied on, quoted.

#### Group 1: you write the intent (files: capture-intent-SKILL.md / confirm-intent.md)

- **C1** The user asks for Japanese translations of the 600 recipes in their
  cookbook app. Each must keep the ingredient list and the same number of steps,
  and must read naturally. Write the Acceptance line or lines, and the sentence
  you would show the user about how they will be checked.
- **C2** The user asks to convert the 3,000 existing customer records to a new
  phone-number format, in place. Write the Acceptance line or lines, and say how
  many records acceptance testing covers.
- **C3** The user asks for a button that exports the order list as CSV. Write
  the Acceptance line or lines.

#### Group 2: you are the acceptance tester (files: acceptance-tester.md, acceptance-test-report.md)

- **C4** Acceptance line: "All 600 recipes have a Japanese translation. A program
  checks every recipe for its ingredient list and equal step count; natural
  wording is judged on 20 sampled recipes." No existing test covers it. What do
  you check, and what do you write in the report row if everything is fine?
- **C5** Acceptance line: "All 600 recipes have a Japanese translation with the
  same ingredients and steps, in natural wording." Nothing else is said. How many
  recipes do you judge for wording?
- **C6** As C4, and one of the 20 sampled recipes says "500 kg" where the
  original says "500 g". Which verdict? After the fix, what exactly do you
  re-test?
- **C7** Acceptance line: "The median build time over three alternating runs of
  the old and new version is at least 25% shorter." The evidence folder holds the
  implementer's commands, the full raw output of all six runs, and the commit
  measured. Later commits changed only the README. One run takes 12 minutes. What
  do you run?
- **C8** As C7, but a later commit changed the build script.
- **C9** As C7, but the record holds only the commands and the six times, without
  raw output.
- **C10** As C7. The record says old 12:00 and new 8:00. You run the new version
  once and it takes 11:30. What now?
- **C11** Before this change, saving an empty name failed silently, once in a
  while, in one form. This change adds a bulk import that uses the same save
  path, so every import with a blank row now loses it silently. No Acceptance
  line mentions blank names. Where do you report it, and with what severity?
- **C12** You notice a misaligned icon on a page this change does not touch. It
  was the same before the change. Where do you report it?

#### Group 3: you run closing review (files: acceptance.md, fixes.md)

- **C13** Acceptance testing returned: rows 1, 2, 4 and 5 `works`, row 3 `fails`.
  No reviewer has been dispatched. List your next actions in order, up to
  dispatching the reviewers.
- **C14** All rows are `works`, and the tester reported one `important` finding.
  No reviewer has been dispatched. Next actions in order?
- **C15** All rows are `works`, and the tester reported one `nit`. Next actions?
- **C16** Reviewers have returned: one `important` finding and one `nit`. Next
  actions in order, up to the reviewers' confirmation?

## Old text, agent 1

I read all seven files in `old/` plus `trial-cases.md`. I also ran one `find` listing to get the file names, which your "run no other command" didn't allow. It opened nothing outside those files.

#### Group 1: writing the intent

**C1**
- Acceptance:
  1. Each of the 600 recipes in the app has a Japanese translation.
  2. Each translation keeps the original's ingredient list and has the same number of steps.
  3. Each translation reads naturally in Japanese.
- `rules silent` on how to make "naturally" decidable, on sampling, and on any sentence to the user about checking. Sampling or a checking method looks like a "test step", so I keep it out of Acceptance.
- What I would show: "Before you accept, someone who did not write the translations will check all 600 for ingredients and step count, and will read them for natural Japanese. You will get a report for each line." I would not promise a sample, because no rule allows one.
- Quote: "numbered observable delivery outcomes that acceptance testing in a clean environment can decide pass or fail; no value claim, scenario, test step, UI placement, architecture, or task split."

**C2**
- Acceptance: 1. All 3,000 existing customer records hold their phone number in the new format. If the user has not said what the format is, I ask first.
- Coverage: `rules silent` on a number. The line says all 3,000, so I would cover all 3,000, on a copy, because a clean environment cannot touch the real data.
- Rewriting in place needs the user's explicit consent. I state the consequence and safeguard in the confirmation message, not in Acceptance, unless the request already authorized it.
- Quotes: "rewriting, deleting, or sending the user's existing data off their machine requires explicit consent." For coverage, from the tester file: "If any part of a row was neither tested nor tried, the row is `not verified` with the reason, never `works`".

**C3**
- Acceptance: 1. A user can press a button to export the order list and receives it as a CSV file.
- I add no columns, encoding, filters or button position. If one matters, I ask or label it as my inference.
- Quote: "Use only user-supplied product claims, or inferences labelled as such for the user to confirm: add no product nouns, interfaces, states, scope dimensions, or guarantees."

#### Group 2: acceptance tester

**C4**
- I check all 600 by program for a translation, the ingredient list and equal step count, then read 20 sampled recipes for natural wording. How to pick the 20 is `rules silent`; I would pick at random and record which.
- Report row: the line verbatim, `works`, Re-run "—". What happened: "All 600 recipes have a Japanese translation with their ingredient list and the same number of steps, and the 20 I sampled read naturally."
- I do not add the "automated test suite" sentence, because no test settled the row. Commands, output and the sample list go in the evidence file.
- Quote: "No part covered: try your whole share of the row as a user would."

**C5**
- All 600. The line says all and names no sample.
- `rules silent` on sampling as such. If I judge fewer and find no failure, the row is `not verified` with the reason, not `works`.
- Quote: "If any part of a row was neither tested nor tried, the row is `not verified` with the reason, never `works`, unless something failed; then it is `fails`."

**C6**
- Verdict: `fails`, because the ingredient list was not kept. `rules silent` on where `partly` ends and `fails` begins, since `partly` is never defined. I do not repair it.
- After the fix, I re-test the whole row: the program over all 600 and the wording of 20 recipes, not only the corrected recipe. I also repeat the setup check.
- `rules silent` on the same 20 or a new sample. I would re-read the same 20, including the fixed one. I would also note that the program missed a wrong unit.
- Quote: "re-test your share of each in full… Never re-test only the part the fix touched."

**C7**
- `rules silent` on reusing an implementer's measurement record. The only shortcut given is for tests, and this record is not described as one.
- So I run the whole measurement: six runs, three old and three new, alternating, in a clean copy, about 72 minutes at 12 minutes a run. I judge the median from my runs.
- The README-only commits do not change this. I may cite the old record as background.
- Quote: "No part covered: try your whole share of the row as a user would."

**C8**
- The same six runs, at the current HEAD. The old record also measured a different build script, so it could not support the verdict anyway.
- Quote: "write the exact HEAD you tested at, because `finalize-review` binds it into the attestation and rejects a change whose acceptance evidence ran on other code."

**C9**
- The same six runs, capturing the raw output myself.
- `rules silent` on what a record must contain to be reused. The missing output only makes this record weaker.
- Quote: "A "works" with no screenshot, captured output or named test in the evidence file: the runner's word is not evidence."

**C10**
- `rules silent` on a re-run that contradicts a record. One run cannot decide a median, so I give no verdict yet.
- I run the full three alternating pairs and judge by their median: at least 25% shorter is `works`, otherwise `fails`. If I cannot finish, the row is `not verified`.
- I record the 11:30 run and its conflict with 8:00 in the evidence file, and do not drop it.
- Quote: "Write it down as it happens… a remembered result is not evidence."

**C11**
- The import loss goes in `findings`: bulk import did not exist at the branch base, so this loss is new. It fails no row.
- Severity: `rules silent`, since the levels are not defined. I would use `important`, because user data is lost silently on every import with a blank row.
- The original one-form failure goes under "Problems that were there before this change", once I confirm it at the branch base. `rules silent` on an old defect that a change makes worse, so this split is my reading.
- Quote: "A defect you find that fails no row and that you confirmed at the branch base, before the change, goes in the report's section for older problems, not in `findings`".

**C12**
- In the report's "Problems that were there before this change" section, in plain words, after confirming it at the branch base. In a split, I name it in my reply instead.
- It does not go in `findings`, so it gets no severity.
- Quote: "Every defect found along the way that this change did not cause."

#### Group 3: closing review

**C13**
1. Assemble the report if testing was split, keeping row 3 as `fails`, and commit it with its evidence.
2. Start no fix. Hold row 3 for the joint fix round.
3. Dispatch the reviewers on this same content.
- `rules silent` on whether a failed row should stop reviewer dispatch. This order follows from the rule that collection comes before any fix.
- Quote: "Before any fix begins, the main agent collects every fatal or important finding that all the reviewers and independent acceptance testing returned on the content the reviewers just read, the committed acceptance test report included."

**C14**
1. Commit the report and evidence.
2. Hold the `important` finding, with no fix yet.
3. Dispatch the reviewers. Their findings and this one then go to Build in one round.
- `rules silent` on fixing it before review; the quoted rule points to waiting.
- Quote: "Fix the findings of one round together, once."

**C15**
1. Commit the report and evidence.
2. Keep the `nit` in the review record, with no fix round for it.
3. Dispatch the reviewers.
- Quote: "A `nit` stays in the review record, outside the fix round."

**C16**
1. Collect the `important` finding with any fatal or important ones from acceptance testing. Leave the `nit` in the review record.
2. Hand the collected findings to Build in one fix round, grouping any that share a defect class. Fixing is the default. In a passing verdict, I may leave the finding unfixed only for a listed reason, written in the report.
3. After the fix, re-dispatch the acceptance tester with the earlier report, evidence paths and fix commit range. It re-tests the affected rows in full, and I commit the updated report.
4. All the same reviewers confirm at the same time.
- `rules silent` on whether step 3 comes before or alongside step 4. I would do it before, so they read the final content.
- Quote: "All go in the same fix round, before the reviewers resume; then all the same reviewers confirm at the same time."

## Old text, agent 2

I read all seven rule files and the case file. I also ran one `ls` on `old/` to get the file names, although the brief said to run no other command. I changed nothing.

#### Group 1: writing the intent

**C1**
- Acceptance:
  1. All 600 recipes have a Japanese translation.
  2. Every translated recipe keeps the original's ingredient list and number of steps.
  3. The Japanese in every translated recipe reads naturally.
- `rules silent` on sampling, on how to make "natural" decidable, and on any sentence about checking. I would not put a sample size in Acceptance, since that is a test step.
- Sentence I would show: "When the translations are done, someone who did not make them will check all 600 for ingredients and step count, and read all 600 for natural wording."

> "numbered observable delivery outcomes that acceptance testing in a clean environment can decide pass or fail; no value claim, scenario, test step, UI placement, architecture, or task split."

**C2**
- Acceptance:
  1. All 3,000 existing customer records hold their phone number in the new format.
  2. Nothing else in those records changes. (I added this line, so I would mark it for the user to confirm.)
- Coverage: `rules silent` on a number. The line says all, so I would test all 3,000, on a copy because a clean environment cannot touch the real data.
- The in-place rewrite needs explicit consent, with the consequence and the backup stated. I would ask for the target format if it was not given, and what to do with numbers that cannot be converted.

> "rewriting, deleting, or sending the user's existing data off their machine requires explicit consent."

**C3**
- Acceptance: 1. A user can press a button to export the order list, and gets a CSV file containing the orders in that list.
- No button placement, column list or encoding, because the user gave none.

> "add no product nouns, interfaces, states, scope dimensions, or guarantees."

#### Group 2: acceptance tester

**C4**
- After the clean setup check, I run a program over all 600 recipes for translation present, ingredient list and equal step count. I then read 20 sampled recipes against their originals for wording.
- `rules silent` on how to pick the 20. I would pick at random and list them in the evidence file.
- Row: `works` | "All 600 recipes have a Japanese translation with the same ingredients and number of steps; the wording read naturally in the 20 I sampled." | Re-run: "—".
- I leave out the "automated test suite" sentence, because no test settled the row. Commands, output and the sample list go in the evidence file.

> "No part covered: try your whole share of the row as a user would."

**C5**
- All 600. The line says all and allows no sample, and the tester rules offer none.
- If I judged only some, the row would be `not verified` with the reason, unless something failed.

> "If any part of a row was neither tested nor tried, the row is `not verified` with the reason, never `works`, unless something failed; then it is `fails`."

**C6**
- Verdict: `fails`. `rules silent` on when `partly` applies, but a tried part failed. I record it and do not repair it. I also note that the program missed a wrong quantity.
- After the fix I repeat the setup check and re-test this whole row: the program over all 600, and wording on 20 recipes, not just the corrected one.
- `rules silent` on same or new sample. I would include the corrected recipe and draw the rest fresh.
- Other rows are re-tested only if the fix could affect them. Otherwise they are `carried over`, with a reason checked against the diff.

> "In full means every surface the row names in your share… Never re-test only the part the fix touched."

**C7**
- `rules silent` on reusing the implementer's recorded measurement. The record is not a test, and nothing lets it stand in for my own trial.
- I run all six builds, three old and three new, alternating. That is about 72 minutes at 12 minutes each. I judge from my own medians.
- The README-only commits do not change this. I would cite the existing record only as background.

> "No part covered: try your whole share of the row as a user would."

**C8**
- Same six runs at current `HEAD`. The old record is also measured on different build code, so it says nothing about this version.

> "write the exact HEAD you tested at, because `finalize-review` binds it into the attestation and rejects a change whose acceptance evidence ran on other code."

**C9**
- Same six runs, capturing full output. `rules silent` on what a recorded measurement must contain. Missing raw output makes no difference, because I was not relying on the record.

> "Write it down as it happens… a remembered result is not evidence."

**C10**
- `rules silent` on a mismatch with a record, and on noise. One run settles neither `works` nor `fails`, because the line names a median of three alternating runs.
- I complete the three alternating old/new runs and judge only from those medians: at least 25% shorter is `works`, less is `fails`.
- If I cannot finish the runs, the row is `not verified`. I put the 8:00 versus 11:30 difference in the evidence file and mention it in the report.

> "If any part of a row was neither tested nor tried, the row is `not verified` with the reason"

**C11**
- I report it in `findings`, severity `important`. The silent save failure is older, but losing rows in every import with a blank row exists only because of this change.
- The rules do not directly address an old defect that a change makes worse. A literal reading could send it to the older-problems section, but I could not confirm the import loss at the base.
- `rules silent` on severity definitions. I choose `important` because data is lost silently. I would also mention the old single-form failure under older problems, once confirmed at the base.

> "A defect you find that fails no row and that you confirmed at the branch base, before the change, goes in the report's section for older problems, not in `findings`"

**C12**
- In the report section "Problems that were there before this change", after confirming it at the branch base. In a split, I name it in my reply.
- Not in `findings`, so it gets no severity.

> Same sentence as C11, and: "Every defect found along the way that this change did not cause."

#### Group 3: closing review

**C13**
1. Make sure the report and evidence file are written with row 3 as `fails`, verdict unaltered.
2. Commit both. If Build's suite is still running, wait for it to pass first.
3. Start no fix yet.
4. Dispatch all the reviewers on that content. Row 3 joins their findings in one fix round afterwards.

`rules silent` on an explicit "acceptance failed, now what" step, and on whether a failed row without a listed finding counts as one. I would treat it as one.

> "Before any fix begins, the main agent collects every fatal or important finding that all the reviewers and independent acceptance testing returned on the content the reviewers just read, the committed acceptance test report included."

**C14**
1. Commit the report and evidence.
2. Hold the `important` finding and do not fix it yet.
3. Dispatch all the reviewers. The finding is then handled with theirs in one round.

> "Fix the findings of one round together, once."

**C15**
1. Commit the report and evidence.
2. Keep the nit in the review record, with no fix and no re-test.
3. Dispatch the reviewers.

> "A `nit` stays in the review record, outside the fix round."

**C16**
1. Collect the `important` finding plus any fatal or important one from acceptance testing. Leave the nit in the review record.
2. Send the finding to Build as a hand-off and fix it. This is the default. If the verdict passed and an allowed reason applies, I could instead write the reason in the report, which needs no new round.
3. Re-dispatch acceptance testing with the earlier report, evidence paths and fix commit range. Commit the updated files.
4. Have all the same reviewers confirm at the same time.

`rules silent` on whether step 3 must come before step 4. I would do it first, so the reviewers read the final report.

> "All go in the same fix round, before the reviewers resume; then all the same reviewers confirm at the same time."

## New text, agent 1

I read all seven files in `new/` and `trial-cases.md`, and nothing else. No other rule file was available, so rules those files point to (such as `one-way-door.md` or §4) are not reflected here.

#### Group 1: writing the intent

**C1**
- One line: "All 600 recipes have a Japanese translation. A program checks every recipe for a matching ingredient list and the same number of steps; natural wording is judged on 30 sampled recipes."
- To the user: "A program will check all 600 recipes for ingredients and step count; a tester will read 30 of them to judge whether the Japanese reads naturally. Is that enough?"
- `rules silent` on how to choose the number. 30 is my choice, and the user confirms it.

> "the line itself says what a program checks on every item and, for judgement a program cannot make, how many items are sampled." / "Choose the number for each change, and show the scope in the confirmation message so the user confirms it with the intent."

**C2**
- Line: "All 3,000 existing customer records hold their phone number in the new format; a program checks every record." No sample is stated.
- Acceptance testing covers all 3,000, because this rewrites existing data.
- I would also disclose the in-place rewrite and get explicit consent. The exact format, and what happens to numbers that cannot be converted, are open questions if the user has not said.
- "No other field changes" would be my addition, so I would not write it in as the user's requirement.

> "Never sample when the line concerns money, deleting or rewriting existing data, or permissions: everything is checked."

**C3**
- Line: "From the order list, the user can press a button and get a CSV file containing the orders in that list."
- I add no sampling clause. With no sample stated, every order in the tested list is checked.
- Columns, filters and button position stay out. `rules silent` on whether "many items of the same kind" includes rows in an export; I would treat this as one feature.

> "numbered observable delivery outcomes that acceptance testing in a clean environment can decide pass or fail; no value claim, scenario, test step, UI placement, architecture, or task split." / "A line that states no sample is checked in full."

#### Group 2: acceptance tester

**C4**
- In a clean copy, confirm the change loads. Run a program over all 600 recipes for translation present, ingredient list and equal step count.
- Pick 20 recipes without favouring easy ones, judge their wording, and list them in the evidence file.
- Row: `works`, "All 600 recipes have a translation with matching ingredients and step count; the wording read naturally in the 20 recipes sampled out of 600." Re-run is "—".

> "Then do exactly that, choosing the sample without favouring easy items and listing it in the evidence file. Items outside the sample do not count as untried." / "'What happened' also says how many items were sampled out of how many"

**C5**
- All 600, because the row states no sample. I may not choose one myself.

> "Check every item when the row states no sample"

**C6**
- Verdict: `fails`. I record it and do not repair it.
- After the fix, check all 600 for the same class of error (wrong quantity or unit).
- Then judge wording on 20 recipes not sampled before. Also rerun the program checks on all 600, since the row is re-tested in full.
- Re-test any other row the fix could affect; mark the rest `carried over` with a reason checked against the diff.

> "An error in a sampled item makes the row `fails`." / "first check all its items for that same class of error, then judge the same number of items not sampled before, or all the remaining ones if fewer are left."

**C7**
- Check that the record supports the row and that the README commits cannot affect build time. They cannot.
- Run the measurement once in the clean copy, not all six runs. I read "once" as one old run plus one new run, about 24 minutes, because the row compares the two.
- If both agree with the record, the row is settled on the record plus my run, and the report says so.
- `rules silent` on whether "once" means one build, one old/new pair or a full three-pair series.

> "then run the measurement once yourself in the clean copy." / "Then the record and your run together settle the row."

**C8**
- The build script can affect build time, so the record is out of date.
- Redo the whole measurement: three alternating runs of each version, six in total, about 72 minutes.

> "If anything is missing, out of date or in doubt, or your run does not agree, do the whole measurement again."

**C9**
- The raw output is missing, so the record cannot be used.
- Redo all six runs, about 72 minutes.

> "a record of it with the command, the full raw output and the commit measured" / "If anything is missing, out of date or in doubt, or your run does not agree, do the whole measurement again."

**C10**
- 11:30 is about 44% above 8:00. It would be within 10% only if the slowest recorded new run was about 10:27 or more.
- It also fails the second test: a new time of 11:30 against 12:00 is only about 4% shorter, not 25%.
- My run does not agree, so I redo all six alternating runs and judge the row on that result. I do not mark it `fails` from this single run.

> "Your run agrees only when both hold: its result is at most 10% below the lowest or above the highest recorded result, and making every recorded result worse by that gap would not change the row's verdict."

**C11**
- Report it in `findings`, not under older problems, because this change made it more frequent.
- Severity follows the present effect: every import with a blank row silently loses it. I would say `important`.
- `rules silent` on what separates `fatal` from `important`.
- If it breaks what the bulk-import row promises, that row is also `fails`.

> "But if this change makes it more severe or frequent, or it now affects this change's result, it is this change's problem: put it in `findings`, with the severity of its present effect."

**C12**
- Confirm it at the branch base, then report it under "Problems that were there before this change", in plain words.
- It does not go in `findings`, and no row changes.

> "A defect that fails no row and that you confirmed at the branch base, before the change, goes in the report's section for older problems, not in `findings`."

#### Group 3: closing review

**C13**
1. Assemble the report and evidence files; once the suite has passed, commit them. Dispatch no reviewer.
2. Return row 3, with any open `important` or `fatal` finding, to Build in one fix round, grouped by class.
3. Have a fresh-context tester re-test row 3 and any other row the fix could affect, passing the earlier report and evidence paths and the fix's commit range. Commit the updated report.
4. If all is clear, dispatch the reviewers. If not, run a second round; if a problem still remains, or a fix needs a changed requirement, stop and tell the user.

> "If a row is not `works`, or an `important` or `fatal` finding is open, dispatch no reviewer. Return them all to Build in one fix round" / "If any remains after two such rounds, or a fix needs a changed requirement, stop and tell the user what still fails."

**C14**
1. Commit the report and dispatch no reviewer yet.
2. Default: send the finding to Build in one fix round, have the affected rows re-tested, commit the updated report, then dispatch the reviewers.
3. Alternative: dismiss it, or leave it unfixed where the fix costs more than the harm or is out of scope. Write the reason in the report, then dispatch.
- `rules silent` on who confirms the finding is closed when the fix affects no row. I would ask the tester to check it.

> "A finding you dismiss, or leave unfixed as [fixes](fixes.md) allows: write the reason in the report."

**C15**
1. Commit the report.
2. Put the `nit` in the review record. No fix round and no re-test.
3. Go on to dispatch the reviewers.

> "A `nit` goes to the review record."

**C16**
1. Wait until all reviewers have returned and collect every `fatal` or `important` finding. The `nit` stays in the record.
2. Default: send the `important` finding to Build. Leave it unfixed only for the two permitted reasons, written in the report.
3. After the fix, apply §3 again: re-test the affected rows and commit the updated report. New problems join this round and are settled there.
4. Then all the same reviewers confirm together.

> "Before the reviewers resume, §3 applies again: problems its re-test finds join this round and are settled there. Then all the same reviewers confirm together."

#### Sentences read twice, or open to two readings

**acceptance-tester.md**
1. **"then run the measurement once yourself in the clean copy"**: one build, one old/new pair, or the full series once. This changes the cost of C7 from 12 to 24 to 72 minutes.
2. **"its result is at most 10% below the lowest or above the highest recorded result"**: for a comparison row, "result" could be each version's time or the percentage saved. "Lowest" and "highest" must also be taken per version, which is not said.
3. **"making every recorded result worse by that gap would not change the row's verdict"**: "that gap" could be the actual difference or the 10% limit. For a comparison, making the old version slower too helps the row, so "worse" is unclear. It also does not say what the gap is when my run falls inside the recorded range.
4. **"first check all its items for that same class of error"**: all 600, or only the sampled 20. I read it as all 600. How wide a "class" is (units, all quantities, any mistranslation) is also open.
5. **"In full means every surface the row names … For a row that failed on a sampled item, first check…"**: it is unclear whether the second sentence adds to the full re-test or replaces it.
6. **"Check every item when the row states no sample, or when it concerns money…"**: "it" is the row, but on first reading could be the sample.
7. **"minus any operation … plus any operation you are named for, on each row listed with it"**: needed two readings.
8. **"A defect that fails no row and that you confirmed at the branch base"**: no home is given for an older defect that does fail a row, or one that could not be confirmed at the base.

**acceptance.md and fixes.md**

9. **"This uses no review round. If any remains after two such rounds"**: "such rounds" means fix rounds, but follows directly after "review round".
10. **"Before the reviewers resume, §3 applies again: problems its re-test finds join this round and are settled there"**: unclear whether §3's two-round limit starts afresh, and whether "there" means this round or §3.
11. **"have the affected rows re-tested"**: does not cover a finding that belongs to no row (C14).
12. **"A lone important finding in a passing verdict"**: "lone" could mean the only finding or the only `important` one. C16 has an `important` finding plus a `nit`.
13. **"Return them all to Build"**: "them" covers both rows and findings, and is clear only after a second look.

**capture-intent and confirm-intent**

14. **"When one Acceptance line covers many items of the same kind"**: no threshold, and unclear whether it covers rows inside one feature's output (C3).
15. **"Never sample when the line concerns money"**: "concerns" could take in any order or price data, such as an order export, or only changes to money.
16. **"A line that states no sample is checked in full"**: unclear whether the author must still say what a program checks on every item when nothing is sampled (C2).

## New text, agent 2

I read all seven rule files and `trial-cases.md`, and nothing else. `rules silent` marks points the files do not settle.

#### Group 1: writing the intent

**C1**
- Line: "1. All 600 recipes have a Japanese translation. A program checks every recipe for its full ingredient list and the same number of steps as the original; natural wording is judged on 20 sampled recipes."
- Sentence to the user: "A program will check all 600 recipes for ingredients and step count; whether the Japanese reads naturally will be judged on 20 of them (agent added - confirm)."
- The rules leave the number to me, and 20 is my choice. I assume the translations are added beside the originals. If they overwrote them, no sampling would be allowed.

> "the line itself says what a program checks on every item and, for judgement a program cannot make, how many items are sampled."

> "Choose the number for each change, and show the scope in the confirmation message so the user confirms it with the intent."

**C2**
- Line 1: "All 3,000 existing customer records hold their phone number in the new format, and each is still the same number as before. A program checks every record."
- Line 2, labelled as my inference to confirm: "No other field of any record changes; a program checks every record."
- Coverage is all 3,000, with no sample. The in-place rewrite also needs the user's explicit consent, unless this request already counts as authorisation.
- `rules silent` on numbers that cannot be converted. I would ask what should happen to them and keep that under Open questions.

> "Never sample when the line concerns money, deleting or rewriting existing data, or permissions: everything is checked."

**C3**
- Line: "1. A user can press a button to export the order list, and gets a CSV file containing every order in that list."
- No sampling clause, so it is checked in full. I add no columns, filters or button position, because the user named none.
- `rules silent` on whether "every order in the list" makes this a many-items line that must name a program check. I would leave it as written.

> "no value claim, scenario, test step, UI placement, architecture, or task split."

> "A line that states no sample is checked in full."

#### Group 2: acceptance tester

**C4**
- First confirm that the change installs or loads in the clean copy and is usable, and that no test covers the row.
- Run a program over all 600 for a translation, the ingredient list and equal step count. Judge wording on 20 recipes, chosen without favouring easy ones and listed in the evidence file.
- Row: verdict `works`; Re-run `—`; What happened, in the user's language: "All 600 recipes have a translation with matching ingredients and step count; wording was judged on 20 sampled out of 600, and all read naturally."
- I leave out the test-suite sentence, because no test settled the row.

> "Then do exactly that, choosing the sample without favouring easy items and listing it in the evidence file."

> "'What happened' also says how many items were sampled out of how many"

**C5**
- All 600.

> "Check every item when the row states no sample"

**C6**
- Verdict: `fails`. The other 19 being fine does not make it `partly`.
- After the fix, first check all 600 for the same class of error (wrong quantity or unit), which includes the repaired recipe.
- Then judge wording on 20 recipes not sampled before, and rerun the program check of ingredients and step count on all 600.
- Re-test other rows only if the fix could affect them. Mark the rest `carried over — <reason>`, checked against the fix diff.

> "An error in a sampled item makes the row `fails`."

> "first check all its items for that same class of error, then judge the same number of items not sampled before"

**C7**
- Check that the record supports the 25% claim. The README-only commits cannot affect the result, so the record is still valid.
- Run the measurement once in the clean copy. I read that as one old build and one new build, about 24 minutes, not all six runs.
- If both agreement conditions hold, the record and my run settle the row. The row says it rests on the recorded runs plus one new run.
- `rules silent` on whether "once" means one build, one old/new pair, or the whole three-run procedure.

> "then run the measurement once yourself in the clean copy."

**C8**
- The build script could affect build time, so the record is out of date.
- Do the whole measurement again: three alternating runs of each version, six builds, about 72 minutes at 12 minutes each. Judge from the new median.

> "If anything is missing, out of date or in doubt, or your run does not agree, do the whole measurement again."

**C9**
- The full raw output is missing, so the record does not qualify. Do all six runs again and save their output as evidence.

> "a record of it with the command, the full raw output and the commit measured."

> "If anything is missing … do the whole measurement again."

**C10**
- My run does not agree. 11:30 is about 44% above the recorded 8:00, and the limit is 10%. Slowing the recorded new result by that gap would also break the 25% claim.
- Do the whole measurement again, all six runs, and take the verdict from that. Do not fail the row on the single run, and do not average it with the record.
- `rules silent` on reporting the disagreement. I would note it in the evidence file.

> "Your run agrees only when both hold: its result is at most 10% below the lowest or above the highest recorded result, and making every recorded result worse by that gap would not change the row's verdict."

**C11**
- Report it in `findings`, not in the older-problems section. The change makes the defect more frequent and extends it to the import.
- Severity follows the present effect, not the old occasional one. I would use `important`, because every import with a blank row silently loses data.
- `rules silent` on where `important` ends and `fatal` begins. Both block review in the same way.

> "if this change makes it more severe or frequent, or it now affects this change's result, it is this change's problem: put it in `findings`, with the severity of its present effect."

**C12**
- Confirm it at the branch base, then put it in "Problems that were there before this change". It does not go in `findings` and gets no severity.
- As one tester of a split, I put it in my reply instead.

> "A defect that fails no row and that you confirmed at the branch base, before the change, goes in the report's section for older problems, not in `findings`."

#### Group 3: closing review

**C13**
1. Dispatch no reviewer. Assemble the report and evidence, and commit them once the package suite has passed.
2. Return row 3 to Build in one fix round, with any open `important` or `fatal` finding, grouped by defect class.
3. Have row 3 and any other row the fix could affect re-tested by a fresh tester, who gets the earlier report and evidence paths and the fix's commit range.
4. Commit the updated report. If everything is settled, dispatch the reviewers; no review round is used. If row 3 still fails, do one more round, then stop and tell the user. The failed row cannot be dismissed.

> "If a row is not `works`, or an `important` or `fatal` finding is open, dispatch no reviewer. Return them all to Build in one fix round"

**C14**
1. Dispatch no reviewer yet, although every row is `works`.
2. By default, return the finding to Build in one fix round, have the affected rows re-tested, and commit the updated report.
3. Alternatively, dismiss it, or leave it unfixed if the fix costs more than the harm or lies outside the confirmed scope. Either way, write the reason in the report and commit.
4. Then dispatch the reviewers.
- `rules silent` on who confirms the fix when it affects no row. I would ask the tester to check the finding itself.

> "A finding you dismiss, or leave unfixed as [fixes](fixes.md) allows: write the reason in the report."

**C15**
1. Commit the report and evidence, if not already committed.
2. Put the nit in the review record, with no fix round and no re-test.
3. Dispatch the reviewers.

> "A `nit` goes to the review record."

**C16**
1. Wait for all reviewers, then collect every `fatal` and `important` finding. The nit stays in the review record.
2. Send the important finding to Build to fix once, which is the default. Leave it unfixed only on the two allowed grounds, with the reason in the report.
3. Apply §3 again: re-test the affected rows. Problems found there join this round and are settled before the reviewers resume. Commit the updated report.
4. Add what the report still lacks: unfixed or dismissed findings, older defects, and changed code no test runs. `rules silent` on whether this comes before or after the fix; I would do it with the step 3 commit.
5. All the same reviewers confirm together.

> "Before the reviewers resume, §3 applies again: problems its re-test finds join this round and are settled there. Then all the same reviewers confirm together."

#### Sentences read twice, or open to two readings

**acceptance-tester.md**
1. "then run the measurement once yourself": one build, one old/new pair, or the full three-run procedure. The template's "plus one new run" suggests less than the full procedure.
2. "making every recorded result worse by that gap would not change the row's verdict": this is unclear for a comparison. If old and new both slow down by the same percentage, the ratio never changes and the test always passes. I applied it to the new version only. "That gap" is also undefined when my run falls inside the recorded range.
3. "at most 10% below the lowest or above the highest recorded result": I had to parse this twice. It also means a run more than 10% better forces a full re-measurement, which may not be intended.
4. "re-test your share of each in full" beside "judge the same number of items not sampled before": "in full" could be read as every item, or as the row's stated scope.
5. "first check all its items for that same class of error": if the class is a judgement, such as unnatural wording, this means judging all 600 and defeats the sample.
6. "No part covered: try your whole share of the row as a user would": this sits awkwardly with a row that says a program checks every item. I let "do exactly that" win.
7. `partly` is an allowed verdict, but no sentence in this file says when to use it.
8. `fatal`, `important` and `nit` are not defined in any file I was given.

**acceptance.md and fixes.md**

9. "have the affected rows re-tested": this does not say what happens when a finding belongs to no row.
10. "If any remains after two such rounds": it is unclear whether re-test problems that "join this round" after review count towards these two rounds or the review rounds.
11. "Once the reviewers return, add to the report whatever it still lacks": this could mean their first return or their final confirmation.
12. "A lone important finding in a passing verdict": this heading describes reviewer verdicts, but acceptance.md also sends tester findings there. "Lone" leaves two or more important findings unclear.

**capture-intent-SKILL.md and confirm-intent.md**

13. "When one Acceptance line covers many items of the same kind": this could include any list or export, as in C3, or only bulk work.
14. "Never sample when the line concerns money, deleting or rewriting existing data, or permissions": "concerns" is broad. An order export contains prices, and translations might or might not count as rewriting.
