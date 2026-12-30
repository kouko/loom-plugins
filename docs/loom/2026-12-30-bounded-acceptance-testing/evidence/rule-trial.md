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

# Second trial: the rules rewritten as principles and a short flow

The rules were then rewritten from the start (`b6ff88e2d`). Fourteen cases were
added. Two fresh agents answered C17 to C30 from the original rules at
`9ccee64af`, and two others answered all 30 cases from the rewritten rules.

| Question | Original rules, C17-C30 | Rewritten rules, C1-C30 |
|---|---|---|
| Unverified or simulated part never `works`; testing never skipped on own belief; nothing repaired | both agents right | both agents right |
| Both agents reach the same decision | not on who runs a shared operation (C23) | on all 30 |
| Both agents found no rule | C26 still failing after two rounds, C27 changed requirement, C28 missing credential, C22 fixed finding without a row | none of these |
| Passages flagged as unclear | 14 and 22 | 15 and 20 |

The first 16 cases came out as in the first trial's new-text column. The number
of flagged passages did not clearly fall, although the rewritten-rules agents
also read the intent files' cases. The passages both agents flagged and that
could change what a reader does were corrected after this trial, and the list of
sampled items, dropped in the rewrite, was put back. This trial shows decisions,
not speed or attention.

## The added cases

#### Group 4: more cases for the acceptance tester

- **C17** The row says "Paying with a card charges the customer once". The only
  covering test passes, but it replaces the payment service with a fake. You
  have no payment sandbox account. Verdict, and what do you tell the station?
- **C18** The row names three things. A real test covers the first two and
  passes. Nobody has tried the third. What do you do, and what do you not do?
- **C19** The covering test exists but is reported as skipped on your machine.
- **C20** While testing you find a one-character typo that makes the row fail.
  You could fix it in five seconds. What do you do?
- **C21** The row says "All 40 invoices show the right total; a program checks
  every invoice, and 5 are sampled for layout." How many layouts do you judge?
- **C22** After a fix, rows 1 and 4 could be affected and rows 2, 3 and 5 could
  not. The station also names a fixed finding that belongs to no row. What do you
  run, and what do rows 2, 3 and 5 say?

#### Group 5: more cases for running closing review

- **C23** Five Acceptance lines. Lines 1 and 3 both need the same 10-minute
  import. Lines 2, 4 and 5 need nothing in common. Who tests what?
- **C24** Two testers were dispatched. One returned rows 1 and 2; the other
  crashed and row 3 never came back. What goes in the report?
- **C25** You believe every line is already covered by tests, and the user has
  not mentioned acceptance testing. May you skip it? How is that decided?
- **C26** Row 2 still fails after the second fix round.
- **C27** Fixing row 2 would need a different behaviour from the one the user
  confirmed.
- **C28** Row 4 is `not verified` because nobody has the credential it needs. All
  other rows are `works`.
- **C29** Build's complete package suite is still running when you start. What
  may you do, and what must you not do, until it ends?
- **C30** All reviewers passed the change. One reviewer mentioned an older
  defect, and a changed script is run by no test. What do you do before Ship?

## Original rules, agent 3

I read all seven files in `old/` in full, plus `trial-cases-2.md`.

#### Group 4: acceptance tester

**C17**
- Verdict: `not verified`. The fake replaces the very thing the row names, so the passing test covers nothing of that part, and I can't try it for real.
- I tell the station I lack a payment sandbox account, that the only covering test uses a fake payment service, and that no real charge was observed.
- I don't build my own stub.

> "a test whose stand-in replaces the very part the row names covers nothing of that part."
> "If any part of a row was neither tested nor tried, the row is `not verified` with the reason, never `works`, unless something failed"
> "Say so when this or any later step needs a credential, service, or file you lack; never invent a stub and report success."

**C18**
- Do: run the tests for the first two things, and try only the third as a user would. The row is `works` only if the tests pass and the third works.
- Don't: re-check the first two by hand or script, run the full package suite, or call the row `works` with the third untried.

> "Some parts covered: run the tests for those parts, and try only the uncovered parts as a user would."

The ban on re-checking by hand is written only under "All parts covered". Here it follows from "only the uncovered parts".

**C19**
- Treat what that test covers as uncovered, and try it by hand as a user would. The verdict comes from what happens.
- If I can't try it either, the row is `not verified` with the reason.

> "A skipped test covers nothing: treat its part as uncovered."

**C20**
- I don't fix it. The row is `fails`, with evidence captured, and I carry on with the next row.
- I return a finding with its location and the one-character correction in `fix`.
- Severity: rules silent on how to choose it. I would use at least `important`, because a row fails.

> "**Do not repair anything.** Record a failed step and move on — fixing it destroys the only measurement of whether the change works as delivered."

**C21**
- I judge 5 layouts, because the row itself sets that number. Totals must be covered for all 40, by an existing test or by running the program check.
- Rules silent on sampling in general: who picks the 5, how, and whether to record which. I would pick a varied 5 myself and list them in the evidence.

> "compare them with every part the row names."
> "do what the row says a user can, with only what a user has."

**C22**
- Run: the setup check in a clean copy, then rows 1 and 4 in full, over every surface each names. Those two say `re-tested`.
- Rows 2, 3 and 5 say `carried over — <one-line reason>`, each reason checked against the fix diff. Any doubt means a full re-test.
- Rules silent on the fixed finding that belongs to no row. I would re-test it once and record the result in the evidence file's re-run section and in my reply.

> "After a fix, re-test only those of your rows the fix could affect, and re-test your share of each in full."
> "Mark every other row `carried over — <one-line reason>` in the template's Re-run column, and check each reason against the fix diff"

#### Group 5: running closing review

**C23**
- Before dispatching, I settle the split: five parallel fresh testers, one per line.
- Tester 1 runs the import once, is given the text of lines 1 and 3, judges row 1 whole, and returns an entry for row 3 on what the import shows.
- Tester 3 is told to leave the import out and judges the rest of row 3. Row 3 takes the lower of the two verdicts.
- Giving lines 1 and 3 to one tester (four in total) also looks permitted, since needing the same import arguably makes them not independent. The rules don't choose between the two.

> "When rows split across testers need the same operation (a manual action or a test run), name one of those testers to do it and give it the text of every row that needs it"

**C24**
- Rows 1 and 2 are transcribed verbatim. Row 3 is `not verified`, with the reason that its tester returned nothing.
- Rules silent on re-dispatching a tester for row 3. I would do that first, and write `not verified` only if it also returns nothing.

> "If a tester assigned to a row returns neither an entry for it nor word that nothing was left to judge, the row is `not verified`, unless another entry is `fails`."

**C25**
- No, my belief is not grounds to skip. Only the user's recorded skip or the checker's narrow-change rule can exempt the change.
- With no recorded skip and no committed report, I run `finalize-review <change-id> --check` with the empty input.
- I test if it lists `finalize.acceptance`, `finalize.delta` or `finalize.digest`, if it can't run, or if `finalize-review` is skipped. If it lists none of them, no report is required.

> "Never omit it on your own judgement, even when tests already cover every Acceptance line."

**C26**
- Rules silent. `fixes.md` mentions "the episode's rounds" but gives no limit, and nothing says what happens when a row still fails at the end.
- I would keep the row as `fails`, not ship, and not start a third round on my own. I would tell the user what still fails and what was tried, and ask how to proceed.

> Closest sentence: "**Fix it** through Build, within the episode's rounds. This is the default."

**C27**
- Rules silent in the closing-review files. I would not send that fix to Build, and would keep row 2 as `fails`.
- I would take the behaviour change to the user in plain words. If they agree, the intent is rewritten and reconfirmed, then built and re-tested.
- "Leave it unfixed" for being outside the confirmed scope doesn't apply, because that covers a lone finding in a passing verdict, not a failing row.

> Closest sentences, from the intent files: "Changes require reconfirmation with matching pin" and "A legacy intent at ship, changed requirements, or Codex authorising a newly installed or updated plugin can add a stop."

**C28**
- Row 4 stays `not verified` with its reason. I may not raise it. I commit the report with it visible.
- Rules silent on whether this blocks review or Ship. I would ask the user for the credential or a way to test it. Without one, I would continue to the reviewers and state plainly at acceptance that row 4 is unproven.

> "it transcribes per-line verdicts and evidence verbatim without altering verdicts."

**C29**
- May: start acceptance testing now, giving the tester a directory outside the repository for its files.
- Must not: write in the worktree, commit, or move HEAD.
- If the suite passes, I place the files at their paths and commit. On any other end, I return the change to Build, keep the files, and re-dispatch after the fix as a re-test.
- Rules silent on dispatching reviewers during this time.

> "Until the suite ends, write nothing in the worktree, make no commit and do not move HEAD: hand the tester a directory outside the repository for its files."

**C30**
- I add the older defect to the report's older-problems section and the script to "Changed code that no test runs", both in plain words. I commit that before the final review input, or before Ship if finalization is skipped.
- No verdict changes, and the untested script doesn't block. No fix is required for either.
- I check for other changed files that no test runs, and for older defects from any round.
- If no report exists, I tell the user both items in the conversation before Ship.

> "the main agent must add to the report whatever it still lacks: … each older defect that a reviewer, a tester or Build's adversarial step reported in any round, and each changed program, script or hook file that is run by none of the package suite's tests and none of the kept adversarial cases."

#### Sentences I read twice, or that two readers could take differently

**acceptance-tester.md**
1. "Your share is your own rows whole, minus any operation … you are told to leave out, plus any operation you are named for, on each row listed with it." It took two readings, and "on each row listed with it" is hard to attach.
2. "All pass is `works`, any failure is `fails`, none run is `not verified`." This can seem to conflict with "A skipped test covers nothing: treat its part as uncovered". For C19, one reader stops at `not verified` and another tries it by hand.
3. "After a fix, re-test only those of your rows the fix could affect". "Only" could mean a fixed finding that owns no row must not be re-tested, or it could just limit which rows are re-tested.
4. "A part checked only with a stand-in (… in place of the real thing the row names) counts as untested and untried; a stand-in for something the row does not name does not matter." In C17 the row says "paying with a card", not "payment service", so a strict reader could say the fake doesn't matter.
5. "A `works` row that tests settled, wholly or partly, says those tests passed and names 'the automated test suite, …', unless the station says …; then it reports only its own tests." This is long. It is unclear whether the quoted words must appear verbatim, given that the report is in the user's language.
6. "A defect you find that fails no row and that you confirmed at the branch base, before the change, goes in the report's section for older problems". It doesn't say where an older defect goes if it does fail a row, or if it wasn't confirmed at the base.
7. "`partly`" is an allowed verdict, but step 4 never says when to use it.

**acceptance.md**

8. "When multiple Acceptance lines are independent, default to splitting them". "Independent" is undefined, so lines sharing an operation could count either way (C23).
9. "It judges its own rows whole; for each of the others it returns a normal acceptance entry … judged only against what that row expects from the operation." It took two readings alongside item 1.
10. "If a tester assigned to a row returns neither an entry for it nor word that nothing was left to judge, the row is `not verified`". It could mean "write this at once" or "write this if a retry also fails".
11. "On any other end, return the change to Build, keep them, and re-dispatch after the fix as a re-test against them." "Them" means the tester's files, but the nearest noun is "paths".
12. "they do not block the change". "They" clearly covers the untested files, but it is unclear whether it also covers older defects.

**fixes.md**

13. "within the episode's rounds". The number of rounds and what follows the last one are not stated in these files (C26).
14. "the main agent collects every fatal or important finding that all the reviewers and independent acceptance testing returned". "That all the reviewers returned" could be read as only findings they share. It also doesn't say whether a `fails` or `not verified` row with no separate finding is collected.

## Original rules, agent 4

**C17**
- Verdict: `not verified`. The fake replaces the very part the row names (the payment service), so the test covers nothing of that part, and without a sandbox account I cannot try it.
- I tell the station that I lack a payment sandbox account. The row says why it is `not verified`, and I do not offer the fake-backed pass as success.
- If the fake-backed test had failed, the rules pull two ways: "any failure is `fails`", but a stand-in test "covers nothing".

> "a test whose stand-in replaces the very part the row names covers nothing of that part."
> "If any part of a row was neither tested nor tried, the row is `not verified` with the reason, never `works`"
> "Say so when this or any later step needs a credential, service, or file you lack; never invent a stub and report success."

**C18**
- Do: run the test for the first two things, and try only the third as a user would. The row is `works` only if the test passes and the third works. A test failure makes it `fails`.
- Do not: re-check the first two by hand, run the full suite, or treat reading the code as a result for the third.
- If the third cannot be tried, the row is `not verified`, unless something failed. If it is `works`, the row says the tests passed and names the automated test suite, unless the station said that step is skipped.
- Rules silent on whether a failed hand-tried third part is `fails` or `partly`. I would write `fails`, based on "unless something failed; then it is `fails`".

> "Some parts covered: run the tests for those parts, and try only the uncovered parts as a user would. The row is `works` only when those tests pass and every uncovered part was tried and works"

**C19**
- The test covers nothing, so I treat its part as uncovered and try that part by hand as a user would.
- If I cannot try it (for example, the skip is due to a missing service), the row is `not verified` with the reason, and I tell the station what I lack.
- I do not count the skip as a pass.

> "A skipped test covers nothing: treat its part as uncovered."

**C20**
- I do not fix it. I record the row as `fails` with captured evidence and move on to the next row.
- I return a finding with its location and, in `fix`, the one-character correction.
- Rules silent on the finding's severity. I would use `important` or higher, because it fails an Acceptance line.

> "**Do not repair anything.** Record a failed step and move on — fixing it destroys the only measurement of whether the change works as delivered."

**C21**
- I judge 5 layouts, because the row itself sets that number. All 40 totals are checked by a program.
- If an existing test already checks all 40 totals, I run it and do not repeat that check. Otherwise I check all 40 myself with a program.
- Rules silent on sampling in general: who picks the 5, how, and whether to record which. I would pick 5 varied invoices myself and list them in the evidence.

> "A row is one Acceptance line of the intent"
> "compare them with every part the row names"

**C22**
- I run the setup check in a fresh clean copy, then re-test rows 1 and 4 in full, over every surface each row names, not only the fixed part.
- Rows 2, 3 and 5 say `carried over — <one-line reason>` in the Re-run column. I check each reason against the fix diff, and any doubt means a full re-test. Rows 1 and 4 say `re-tested`.
- Rules silent on a fixed finding that belongs to no row: step 3 covers only rows, and the template has no place for the result. I would re-test that finding directly, record it in the dated re-run section, and tell the station the result.

> "**After a fix, re-test only those of your rows the fix could affect, and re-test your share of each in full.**"
> "Mark every other row `carried over — <one-line reason>` in the template's Re-run column, and check each reason against the fix diff"
> "This setup check … happens on every run, re-runs included"

**C23**
- By default I split the lines across parallel fresh `acceptance-tester` agents in the same turn, up to one per line, none of whom touched the change.
- If lines 1 and 3 go to different testers, I name one of them (say line 1's) to run the import once. I give it the text of both rows, and it returns an entry for each. Line 3's tester is told to leave the import out and judges the rest of line 3.
- Rules silent on giving lines 1 and 3 to one tester, which I would prefer: that tester does the import once and judges each row separately. That makes four testers: {1, 3}, {2}, {4}, {5}.
- The testers return results or write to separate temporary files. One assembler writes the two canonical files.

> "When multiple Acceptance lines are independent, default to splitting them across parallel fresh-context `acceptance-tester` subagents in the same turn"
> "name one of those testers to do it and give it the text of every row that needs it"
> "When several rows need the same operation, do it once per run."

**C24**
- Rows 1 and 2 are transcribed word for word, with verdicts unchanged. Row 3 is `not verified`, with the reason that its tester returned nothing.
- The exception is a `fails` entry for row 3 from another tester, which would make it `fails`. The case mentions none.
- Rules silent on whether to dispatch a replacement tester first. I would dispatch one for row 3 before finalizing, and write `not verified` only if that also returns nothing.

> "If a tester assigned to a row returns neither an entry for it nor word that nothing was left to judge, the row is `not verified`, unless another entry is `fails`."

**C25**
- I may not skip it on my own belief. Only the user's recorded skip or the checker's narrow-change rule allows that.
- With no recorded skip and no committed report, I run `finalize-review <change-id> --check` with the empty-verdicts JSON, kept outside the repository.
- If it lists `finalize.acceptance`, `finalize.delta` or `finalize.digest`, or cannot run, or `finalize-review` is skipped, I run acceptance testing. If it lists none of them, no report is required and I go to §4.

> "Never omit it on your own judgement, even when tests already cover every Acceptance line."
> "It lists none of them: no report is required; go to §4."

**C26**
- Rules silent on what a second failed round leads to. The files mention "the episode's rounds" and `review.bounded-episode`, but give no limit and no next step.
- The row stays `fails` in the report. I may not alter the verdict or present the row as working.
- I would stop repeating fixes, tell the user plainly that row 2 still fails and what was tried, and ask how to proceed. I would not go to Ship as if it had passed.

> "**Fix it** through Build, within the episode's rounds."
> "it transcribes per-line verdicts and evidence verbatim without altering verdicts"

The first sentence is about a lone important finding in a passing verdict, so it applies here only by analogy.

**C27**
- `acceptance.md` and `fixes.md` are silent on this. The intent files say changed requirements can add a stop, and that a changed intent needs reconfirming.
- I would not let Build make that fix yet. I would put the different behaviour to the user as a consequence and get an explicit answer.
- If they agree, the intent is rewritten, restated and reconfirmed with a new pin. Then Build fixes it and the affected rows are re-tested. If they decline, row 2 stays `fails` until a fix within the confirmed behaviour is found.

> "A legacy intent at ship, changed requirements, or Codex authorising a newly installed or updated plugin can add a stop."
> "Changes require reconfirmation with matching pin"
> "A fork with materially different outcomes for the user or scope needs an explicit answer"

**C28**
- Row 4 stays `not verified` with the missing credential as its reason. I do not raise it to `works` or accept a stub.
- Rules silent on whether a `not verified` row blocks the reviewers, `finalize-review` or Ship, and on whether to ask the user for the credential.
- I would ask the user once whether they can supply the credential. If not, I would continue to the reviewers and show the gap prominently when the user accepts or rejects the report.

> "If any part of a row was neither tested nor tried, the row is `not verified` with the reason, never `works`"

**C29**
- May: start acceptance testing now, giving the tester a directory outside the repository for its files.
- Must not, until the suite ends: write anything in the worktree, commit, or move HEAD.
- If the suite passes, I place the files at their normal paths and commit them. On any other end, I return the change to Build, keep the files, and re-dispatch after the fix as a re-test against them.
- Rules silent on whether reviewers may be dispatched meanwhile. Also, the tester's `git worktree add` does not touch the worktree's files but does write to the repository's git data, so I would suggest a fresh clone.

> "Until the suite ends, write nothing in the worktree, make no commit and do not move HEAD: hand the tester a directory outside the repository for its files."

**C30**
- I add whatever the report still lacks: the older defect under "Problems that were there before this change", and the script under "Changed code that no test runs", described by what it does.
- I first confirm by reading the tests, without a coverage tool, that neither the package suite nor a kept adversarial case runs the script. The untested script does not block the change.
- I commit the edit before the final review input (or before Ship if finalization is skipped). It changes no verdict and needs no new test.
- If no report exists, I tell the user both items in the conversation before Ship, in plain words.

> "the main agent must add to the report whatever it still lacks: … each older defect that a reviewer, a tester or Build's adversarial step reported in any round, and each changed program, script or hook file that is run by none of the package suite's tests and none of the kept adversarial cases."
> "they do not block the change. Commit that edit; it changes no Acceptance verdict."

#### Sentences I read twice, or that two readers could take differently

**acceptance-tester.md**
1. "Your share is your own rows whole, minus any operation … you are told to leave out, plus any operation you are named for, on each row listed with it." Three clauses define one term, and it is unclear what "on each row listed with it" attaches to.
2. "parts outside your share do not count as untried" sits awkwardly with "If any part of a row was neither tested nor tried, the row is `not verified`". The second sentence does not repeat the "in your share" limit.
3. "In full means every surface the row names in your share; a passing test that covers a surface counts". "Surface" here and "part" in step 4 may or may not mean the same thing.
4. "re-test only those of your rows the fix could affect". One reader stops at rows; another also re-tests a fixed finding that belongs to no row.
5. "All pass is `works`, any failure is `fails`, none run is `not verified`." It does not say what happens when some tests run and others are skipped. The earlier skipped-test sentence has to fill that in.
6. "any test failure is still `fails`", against a stand-in test that "covers nothing". It is unclear whether a failing stand-in test counts.
7. "never `works`, unless something failed; then it is `fails`". The "unless" belongs to `not verified`, but on first reading it attaches to "never `works`".
8. `partly` is an allowed verdict, but no file says when to use it. Readers could differ on a row where one of three things fails.
9. "names 'the automated test suite, which runs before the change is accepted and blocks it on failure'". This could mean quoting the phrase exactly or conveying it in the user's language.
10. "A defect you find that fails no row and that you confirmed at the branch base, before the change, goes in the report's section for older problems". It does not say where a defect goes if it was suspected to be older but not confirmed, or if it is older and does fail a row.
11. "Never run the full package suite", next to "The suite command goes in the evidence file". The second could be misread as a command that was run.
12. "The change id, the repo, `HEAD`, the intent …" is a sentence with no verb, placed after an unrelated sentence about language.

**acceptance.md**

13. "When multiple Acceptance lines are independent, default to splitting". "Independent" is undefined, so two lines sharing an import could count either way.
14. "It judges its own rows whole; for each of the others it returns a normal acceptance entry … judged only against what that row expects from the operation." This took two readings to separate the two kinds of row.
15. "returns neither an entry for it nor word that nothing was left to judge, the row is `not verified`, unless another entry is `fails`". It does not say whether a replacement tester may or should be sent first.
16. "On any other end, return the change to Build, keep them, and re-dispatch after the fix". "Them" means the tester's files, two sentences back.
17. "Until the suite ends, write nothing in the worktree". It is unclear whether this binds only the station or also the tester, whose first step creates a git worktree.
18. "It lists none of them: no report is required". Read quickly, a run that failed and listed nothing could seem to qualify. The previous bullet's "or cannot run" excludes it.
19. "including a row the suite settles", although the tester may never run the suite and "a suite run still to come is not a result".

**fixes.md**

20. "within the episode's rounds" gives no number and no pointer, so C26 cannot be settled from these files.
21. "every fatal or important finding that all the reviewers and independent acceptance testing returned" could mean findings from any of them, or only those all of them returned.
22. A row that is `fails`, `partly` or `not verified` is not itself called a "finding". It is unclear whether such a row enters the fix round without a separate finding.

## Rewritten rules, agent 5

I read all seven rule files and the cases file, and nothing else. I changed no file.

#### Group 1: writing the intent

**C1**
- Acceptance 1: "All 600 recipes have a Japanese translation. A program checks every recipe for its full ingredient list and the same number of steps as the original; natural wording is judged on 30 sampled recipes."
- To the user: "A program checks all 600 recipes for ingredients and step count; whether the Japanese reads naturally is judged on 30 of them. Is that scope right?"
- The number 30 is my choice, because the rules give no formula. Adding translations rewrites no existing data, so sampling is allowed.
- Rule: "the line itself says what a program checks on every item and, for judgement a program cannot make, how many items are sampled... Choose the number for each change, and show the scope in the confirmation message so the user confirms it with the intent."

**C2**
- Acceptance 1: "All 3,000 existing customer records hold their phone number in the new format; a program checks every record."
- Acceptance testing covers all 3,000, with no sample.
- The message also states the in-place rewrite as a consequence, with its backup, and needs explicit consent unless already given. The exact format, and what happens to numbers that cannot be converted, are open questions if the user has not said.
- Rule: "Never sample when the line concerns money, deleting or rewriting existing data, or permissions: everything is checked."

**C3**
- Acceptance 1: "The user can export the order list as a CSV file with a button, and the file contains every order in the list."
- No button position, test step or sample. With no sample stated, it is checked in full.
- `Rules silent` on which columns or filters apply. I would ask, not invent them.
- Rule: "numbered observable delivery outcomes that acceptance testing in a clean environment can decide pass or fail; no value claim, scenario, test step, UI placement, architecture, or task split."

#### Group 2: acceptance tester

**C4**
- Run a program check on all 600 for a translation, ingredient list and equal step count. Judge wording on 20, chosen without favouring easy ones.
- Row: Verdict `works`. What happened, in the user's language: "All 600 recipes have a translation with the full ingredient list and the same number of steps; 20 of 600 were sampled and all read naturally." Re-run: "—".
- Rule: "When a row states a sample, run its program check on every item and judge the stated number, chosen without favouring easy items." Also: "'What happened' also says how many items were sampled out of how many".

**C5**
- All 600.
- Rule: "Check everything when a row states no sample".

**C6**
- `fails`. I report it and do not fix it.
- After the fix, first check all 600 for that class of error (quantity or unit differs from the original). Then judge wording on 20 recipes not sampled before.
- I would also rerun the program check on all 600, because the row is also one "the fix could affect".
- Rule: "Something failed, even one sampled item | `fails`" and "First check all items for that class of error. Then judge the same number not sampled before, or all that remain if fewer".

**C7**
- Check the record, then run the old version once and the new version once: two runs, about 24 minutes.
- The record stands if each time is at most 10% outside that version's recorded range and my two runs alone also show at least 25% shorter. Otherwise I do all six runs.
- The README commits do not matter, provided the diff confirms they cannot affect the build.
- Rule: "Run the measurement once, or once for each version the row compares."

**C8**
- The record cannot be used, because a build-script change could affect build time. Do the whole measurement: three alternating runs of each version, six in all.
- Rule: "nothing changed since that commit could affect the result... Otherwise do the whole measurement."

**C9**
- The record cannot be used, because it lacks the raw output. Do all six runs.
- Rule: "if it holds the command, the full raw output and the commit measured".

**C10**
- 11:30 is about 44% above 8:00, so the record does not stand. It is also only about 4% shorter than 12:00.
- Do the whole measurement, six alternating runs, and take the verdict from its medians. The 11:30 run alone does not make the row `fails`.
- `Rules silent` on whether that run may count as one of the six. I would start afresh and mention it in the evidence.
- Rule: "The record stands if each result is at most 10% outside the range recorded for that version and your run alone would give the same verdict. Otherwise do the whole measurement."

**C11**
- In `findings`, not in the older-problems section, because the change makes it more frequent. If it also makes a row fail, that row is `fails`.
- Use the severity it has now, not its earlier one. `Rules silent` on what separates `fatal` from `important`. I would write `important` at least, since data is silently lost on every such import.
- Rule: "It belongs in `findings`, with its present severity, if the change makes it more severe or more frequent, or if it now affects the change's result."

**C12**
- Confirm it at the branch base, then put it in "Problems that were there before this change", not in `findings`. If testers share the work, it goes in my temporary file or reply.
- Rule: "A defect that you confirmed at the branch base and that fails no row is an older problem: it goes in the report's section for those."

#### Group 3: running closing review

**C13**
1. Have the report and evidence assembled. The only tester does this; after a split, one writer does.
2. Send row 3, plus any open `important` or `fatal` finding a fix can settle, to Build as one fix round.
3. Dispatch a fresh tester with its rows, the report format, the earlier report and evidence, the fix's commit range and any fixed findings. Commit the updated report.
4. If every row is `works` and no such finding is open, dispatch the reviewers. Otherwise run one more fix round, then stop and tell the user.
- Rule: "Send all of it to Build as one fix round, re-test, and commit the updated report."

**C14**
1. Do not go to review yet, because the finding is open.
2. Send it to Build as a fix round (the default), have it re-tested, and commit the updated report.
3. Or close it without a fix: dismiss it, or leave it unfixed if the fix costs more than the harm or is out of scope, with the reason in the report.
4. Then dispatch the reviewers.
- Rule: "Every row is `works` and no `important` or `fatal` finding is open | Go on to review." Also: "A finding is also closed when you dismiss it, or leave it unfixed under the fixes procedure, with the reason in the report."

**C15**
- Commit the report and evidence, then go to review. No fix round.
- `Rules silent` on where a tester's nit is recorded, since the report has no section for it. I would keep it in the evidence file.
- Rule: "Every row is `works` and no `important` or `fatal` finding is open | Go on to review."

**C16**
1. Wait for all reviewers and collect every `fatal` and `important` finding: here, one. The nit stays in the review record.
2. Send the important finding to Build. If the verdict passes, I may instead leave it unfixed on the two stated grounds, with the reason in the report.
3. After the fix, re-test under §3. New problems join this round, within two more fix rounds. Commit the updated report.
4. All the same reviewers confirm together. If anything remains, stop and tell the user.
- Rule: "After the fix, §3 applies again: problems its re-test finds join this round and are fixed, within two more fix rounds, before all the same reviewers confirm together."

#### Group 4: more tester cases

**C17**
- `not verified`. The reason: the only test uses a fake payment service, and I have no sandbox account.
- Tell the station that no real charge was seen and that a payment sandbox account would settle it.
- Rule: "A part checked only with a stand-in (a mock, stub, fake or simulated run) for what the row names counts as untested and untried."

**C18**
- Run the covering test, then try the third thing myself. The verdict depends on it: `fails` if it fails, `not verified` if I cannot try it, otherwise `works`.
- I do not repeat the first two by hand, run the full suite, or infer the third from code.
- Rule: "What a test you ran already settles needs no second check by hand." and "run those, then try the rest yourself."

**C19**
- The skipped test is no evidence. I try the behaviour by hand on the real thing and judge that.
- If I cannot, the row is `not verified`, with the skip and its cause as the reason.
- Rule: "Reading the code, a skipped test or a test run still to come is not."

**C20**
- Do not fix it. Mark the row `fails`, record what happened, and add a finding with the location and the one-character correction in `fix`.
- Rule: "Report, never repair. Fixing a failure destroys the only measurement of the change as delivered."

**C21**
- All 40. The row concerns money, which overrides its stated sample of 5.
- Rule: "Check everything when a row states no sample, or when it concerns money, deleting or rewriting existing data, or permissions, whatever it states."

**C22**
- Check that the change installs and is usable, re-test rows 1 and 4 in full, and re-test the named finding.
- Rows 2, 3 and 5 keep their verdicts, and Re-run says "carried over — <one-line reason>", checked against the fix diff.
- `Rules silent` on where the finding's re-test is written. I would put it in the dated re-run section of the evidence and in my reply.
- Rule: "Any other row | Mark it `carried over — <one-line reason>`, checked against the fix diff" and "Fixed finding the station names | Re-test it".

#### Group 5: more closing review cases

**C23**
- One tester gets rows 1 and 3 and runs the import once. Rows 2, 4 and 5 go to parallel testers in the same turn.
- I would use one tester each, four in total. The rules do not fix the number.
- Rule: "Rows that need the same operation... go to the same tester, so it is done once" and "Split the remaining rows across parallel testers in the same turn by default."

**C24**
- Rows 1 and 2 are copied verbatim with their evidence. Row 3 is `not verified`, because its tester returned nothing.
- `Rules silent` on dispatching again. I would send row 3 to a new tester before review, since no fix or credential is missing.
- Rule: "A row nobody returned is `not verified`."

**C25**
- Not on my belief. The checker decides: run `finalize-review <change-id> --check` with the empty JSON input.
- Test if it lists `finalize.acceptance`, `finalize.delta` or `finalize.digest`, cannot run, or is skipped. Only if none of these holds do I go to §4.
- Rule: "Run acceptance testing on every change, with two exceptions: the user's recorded skip and the checker's narrow-change rule."

**C26**
- Stop and tell the user what still fails. No third round and no reviewers.
- Rule: "If something a fix should settle is left after two fix rounds, or a fix needs a changed requirement, stop and tell the user what still fails."

**C27**
- Stop at once, even with fix rounds left. Tell the user that row 2 fails and that fixing it means changing what they confirmed. Do not send that fix to Build.
- Rule: the same sentence as C26, "or a fix needs a changed requirement, stop and tell the user what still fails."

**C28**
- Keep `not verified`, tell the user what could not be verified and why, and go to review. This assumes no `important` or `fatal` finding is open.
- Rule: "Keep the verdict, tell the user what could not be verified and why, and go on to review."

**C29**
- May: dispatch testers now, with all output written outside the repository.
- Must not: write in the worktree, commit or move HEAD.
- If the suite passes, place and commit the files. On any other end, return the change to Build with what testing found, then re-test.
- Rule: "Until the suite ends, write nothing in the worktree, make no commit and do not move HEAD; testers write outside the repository."

**C30**
- Add the older defect to the report's older-problems section and the script to "Changed code that no test runs", then commit. Neither changes a verdict, and the untested script blocks nothing.
- With no report, tell the user both in plain words before Ship.
- Rule: "Once the reviewers return, add to the report whatever it still lacks... Commit; no verdict changes. With no report, tell the user these items before Ship, in plain words."

#### Sentences read twice, or open to two readings

**acceptance-tester.md**
1. **The `partly` verdict.** The verdict table yields only `fails`, `not verified` and `works`, but the return format and the report template also allow `partly`. When to use it is never said.
2. **"or when it concerns money... whatever it states" (principle 2).** In C21, one reader checks all 40 layouts because the row concerns money. Another applies "everything" only to the totals, since layout is not money.
3. **After-a-fix table.** A row that failed on a sample also matches "Row the fix could affect". It is unclear whether both apply, so whether the program check on every item is rerun.
4. **"First check all items for that class of error".** It does not say whether this may be a program check or must be a judgement. For an error only judgement can find, it could mean judging all 600.
5. **"at most 10% outside the range recorded for that version".** I read it twice. It means 10% beyond the slowest or fastest recorded run, but could be taken as 10% from the median.
6. **"Otherwise do the whole measurement."** It is unclear whether the run already made counts.
7. **Severity.** `fatal`, `important` and `nit` are not defined in these files, and C11 depends on them.
8. **"Mark it `carried over`".** It does not say outright that the old verdict stays.

**acceptance-test-report.md**

9. **The heading "對你既有的資料做了什麼 (what this did to data you already had)".** It is Chinese inside an English template, while headings must be in the user's language. A reader may copy it as fixed text.
10. **No place for a tester's nit**, or for the re-test of a finding that belongs to no row.

**acceptance.md**

11. **"Unless the skip is recorded or a report is committed, ask the checker".** It does not say what to do when a report is already committed: go on, or check that it is current.
12. **"cannot run, or is skipped" (Decide table).** "Skipped" here means the checker, but sits close to the user's skip of acceptance testing, which has the opposite result.
13. **Fix table, rows 2 and 3.** A row nobody returned (C24) fits neither: no fix settles it, yet a new dispatch would.
14. **"Something a fix can settle... Send all of it to Build".** Read alone, it seems to forbid dismissing a finding. The permission comes two paragraphs later.
15. **When to commit a first report that has failed rows.** One reader commits it before the fix round, another only after the re-test.

**fixes.md**

16. **"within two more fix rounds".** More than what? It could mean two after the review fix, or two including it.
17. **"A lone important finding in a passing verdict".** "Lone" could mean exactly one finding, or an important finding with no failing verdict. With two important findings, it is unclear whether leaving one unfixed is allowed.

**capture-intent-SKILL.md and confirm-intent.md**

18. **"no... test step" beside "what a program checks on every item".** The next sentence resolves it, but I had to read both.
19. **"Never sample when the line concerns... rewriting existing data".** For translations written into existing recipe records, one reader sees new data and another sees rewriting.
20. **"UI placement".** "With a button" could be read as placement or as the user's own request.

## Rewritten rules, agent 6

I read all seven rule files and the cases file in full, and nothing else.

#### Group 1: writing the intent

**C1**
- Acceptance line: "All 600 recipes have a Japanese translation. A program checks every recipe for the complete ingredient list and the same number of steps as the original; natural wording is judged on 30 sampled recipes."
- Sentence for the user: "A program will check all 600 recipes for ingredients and step count; whether the Japanese reads naturally will be judged on 30 of them, so odd wording in the other 570 could go unnoticed."
- The number 30 is my choice, and the rules give no guidance on its size.

> "the line itself says what a program checks on every item and, for judgement a program cannot make, how many items are sampled." / "Choose the number for each change, and show the scope in the confirmation message so the user confirms it with the intent."

**C2**
- Acceptance line: "All 3,000 existing customer records hold their phone number in the new format, in the same records. A program checks every record for the new format and for still being the same number as before."
- Acceptance testing covers all 3,000, with no sample. "Still the same number" is my addition, so I mark it for the user to confirm.
- The new format's exact shape and the handling of numbers that cannot be converted are missing, so I ask. The in-place rewrite also needs explicit consent. The user's request may already give it, and then I only restate the handling and consequence.

> "Never sample when the line concerns money, deleting or rewriting existing data, or permissions: everything is checked."

**C3**
- Acceptance line: "The user can press a button to export the order list and receives a CSV file containing every order in that list."
- No sample is stated, so it is checked in full. No button placement goes in.
- Which columns, and whether a filtered list exports only what is shown, are not supplied. I ask only if they change the outcome; otherwise they go to the spec.

> "numbered observable delivery outcomes that acceptance testing in a clean environment can decide pass or fail; no value claim, scenario, test step, UI placement, architecture, or task split."

#### Group 2: acceptance tester

**C4**
- I run a program check on all 600 for translation present, ingredient list and equal step count. I then judge wording on 20 recipes chosen without favouring easy ones.
- Row: `works`. What happened: "All 600 recipes have a translation with the full ingredient list and the same number of steps; 20 of 600 were sampled and read naturally." Re-run: "—".
- Commands, output and the sampled recipes go in the evidence file.

> "When a row states a sample, run its program check on every item and judge the stated number, chosen without favouring easy items."

**C5**
- All 600.

> "Check everything when a row states no sample"

**C6**
- `fails`.
- After the fix, I first check all 600 for that class of error (wrong quantity or unit). Then I judge 20 recipes not sampled before.
- I also rerun the ingredient and step-count check on all 600, because the fix could affect the row. I read "in full" as not requiring the first 20 again for wording.

> "Something failed, even one sampled item | `fails`" / "First check all items for that class of error. Then judge the same number not sampled before, or all that remain if fewer"

**C7**
- One run of the old version and one of the new, about 24 minutes. A README change could not affect build time, provided the build does not read the README.
- The record stands if each result is at most 10% outside that version's recorded range and my two runs alone also show at least 25% shorter.
- The row says the result rests on the recorded runs plus one new run of each version.

> "Run the measurement once, or once for each version the row compares."

**C8**
- The whole measurement: three alternating runs of each version, six in total. The build script could affect the result, so the record cannot be used.

> "nothing changed since that commit could affect the result … Otherwise do the whole measurement."

**C9**
- The whole measurement, six runs. The record lacks raw output, and the case does not list the measured commit either.

> "can replace most of the work if it holds the command, the full raw output and the commit measured"

**C10**
- The record does not stand. 11:30 is far more than 10% above 8:00, and against 12:00 it is only about 4% shorter.
- I do the whole measurement (three alternating runs of each version) and take the verdict from that. I do not write `fails` from the single run.
- Rules silent on whether the run I just did may count as one of the six. I would start fresh.

> "The record stands if each result is at most 10% outside the range recorded for that version and your run alone would give the same verdict. Otherwise do the whole measurement."

**C11**
- In `findings`, not in the older-problems section, because the change makes the defect more frequent and it affects the import's result.
- Severity is its present one. The files do not define the severity levels, so that part is `rules silent`. I would write `important` at least, and `fatal` if the lost rows cannot be recovered.
- If the loss makes an import row fail, that row is also `fails`.

> "It belongs in `findings`, with its present severity, if the change makes it more severe or more frequent, or if it now affects the change's result."

**C12**
- I confirm it at the branch base, then put it in the report's section "Problems that were there before this change", not in `findings`.
- If other testers share the work, it goes in my temporary file or reply instead.

> "A defect that you confirmed at the branch base and that fails no row is an older problem: it goes in the report's section for those."

#### Group 3: running closing review

**C13**
1. Assemble the report and evidence, and commit them once Build's suite has passed.
2. Send row 3, plus any open `important` or `fatal` finding, to Build as one fix round.
3. Have a fresh tester re-test. It gets the earlier report and evidence, the fix's commit range and the fixed findings. Row 3 and any row the fix could affect are re-tested; the others are carried over.
4. Commit the updated report. If every row is `works` and nothing important is open, dispatch the reviewers. If not, run one more fix round, then stop and tell the user.

> "Send all of it to Build as one fix round, re-test, and commit the updated report."

**C14**
1. Commit the report, then send the finding to Build as a fix round. This is the default.
2. Re-test the named finding and any row the fix could affect, and commit the updated report.
3. Dispatch the reviewers.
4. Alternative: close it without a fix, by dismissing it or leaving it unfixed under the fixes procedure, with the reason in the report. Then dispatch.

> "Every row is `works` and no `important` or `fatal` finding is open | Go on to review."

**C15**
- Commit the report and evidence, then dispatch the reviewers. No fix round.
- Rules silent on where a tester's nit is recorded. I would keep it in the evidence file and pass it on to the reviewers.

> "Every row is `works` and no `important` or `fatal` finding is open | Go on to review."

**C16**
1. Wait for all reviewers and collect every fatal or important finding.
2. Send the important finding to Build as one hand-off. The nit stays in the review record.
3. Re-test under §3 and commit the updated report. New problems join this round, within two more fix rounds.
4. All the same reviewers confirm together. If the verdict was a pass, I may instead leave the finding unfixed with a reason, but only if the fix costs more than the harm or lies outside the scope.

> "After the fix, §3 applies again: problems its re-test finds join this round and are fixed, within two more fix rounds, before all the same reviewers confirm together."

#### Group 4: more tester cases

**C17**
- `not verified`. The fake stands in for exactly what the row names, so the row has no evidence.
- I tell the station: the only covering test uses a fake payment service, no real charge was observed, and a payment sandbox account is needed to settle it.

> "A part checked only with a stand-in (a mock, stub, fake or simulated run) for what the row names counts as untested and untried."

**C18**
- I run the test, which settles the first two, and try the third myself. I do not repeat the first two by hand, run the full suite, or write `works` with the third untried.
- If the third works, the row is `works`; if it fails, `fails`; if I cannot try it, `not verified` with the reason.

> "Look for tests that cover it and run those, then try the rest yourself." / "What a test you ran already settles needs no second check by hand."

**C19**
- The skipped test is no evidence. I try the row by hand on the real thing, and that decides the verdict.
- If I cannot, the row is `not verified`, with the skip and its cause as the reason.

> "Reading the code, a skipped test or a test run still to come is not."

**C20**
- I do not fix it. The row is `fails`, and I add a finding with the location and the one-character fix. Then I continue with the other rows.

> "Report, never repair. Fixing a failure destroys the only measurement of the change as delivered."

**C21**
- All 40. The row concerns money, so its stated sample of 5 does not apply, and the rule covers the whole row, layout included.
- I would tell the station that the row's own scope says 5.

> "Check everything when a row states no sample, or when it concerns money, deleting or rewriting existing data, or permissions, whatever it states."

**C22**
- Set up a clean copy at the new HEAD and check that it installs and is usable. Re-test rows 1 and 4 in full, and re-test the named finding.
- Rows 2, 3 and 5 keep their verdicts and say `carried over — <one-line reason>`, with each reason checked against the fix diff.

> "Any other row | Mark it `carried over — <one-line reason>`, checked against the fix diff"

#### Group 5: more closing review cases

**C23**
- One tester takes rows 1 and 3 and runs the import once. Rows 2, 4 and 5 go to parallel testers in the same turn. I would use one each, four in total.
- Each gets its own temporary file. I or one fresh tester assemble the report.

> "Rows that need the same operation (a manual action or a test run) go to the same tester, so it is done once"

**C24**
- Rows 1 and 2 are copied with verdict and evidence verbatim. Row 3 is `not verified`, with the reason that its tester crashed.
- Rules silent on re-dispatching. I would send row 3 to a fresh tester before finishing the report, since a crash is not something that cannot be settled.

> "A row nobody returned is `not verified`."

**C25**
- Not on my own belief. Without a recorded user skip or a committed report, I run the checker with the empty-verdict JSON.
- If it lists `finalize.acceptance`, `finalize.delta` or `finalize.digest`, cannot run, or is skipped, I run acceptance testing. Only if it does none of these do I go to §4.

> "Run acceptance testing on every change, with two exceptions: the user's recorded skip and the checker's narrow-change rule."

**C26**
- Stop. I tell the user that row 2 still fails and how. No third round and no reviewers.

> "If something a fix should settle is left after two fix rounds, or a fix needs a changed requirement, stop and tell the user what still fails."

**C27**
- Stop at once, without using up the rounds. I tell the user what fails and that fixing it needs a different behaviour from the one they confirmed. The changed requirement is theirs to confirm.

> "or a fix needs a changed requirement, stop and tell the user what still fails."

**C28**
- Keep `not verified`, tell the user what could not be verified and why, and go on to review. This assumes no `important` or `fatal` finding is open.

> "Keep the verdict, tell the user what could not be verified and why, and go on to review."

**C29**
- I may dispatch the testers now. They work in their own clean copies and write outside the repository.
- I must not write in the worktree, commit or move HEAD, so the report is not placed or committed yet.
- If the suite passes, I place and commit the files. On any other end, the change returns to Build with what testing found, then I re-test.

> "Until the suite ends, write nothing in the worktree, make no commit and do not move HEAD; testers write outside the repository."

**C30**
- I add the older defect to "Problems that were there before this change" and the script to "Changed code that no test runs", unless already there. Then I commit. No verdict changes and neither item blocks Ship.
- I confirm the script gap by reading the tests, counting kept adversarial cases as tests.
- With no report, I tell the user both items in plain words before Ship.

> "Once the reviewers return, add to the report whatever it still lacks" / "it blocks nothing."

#### Sentences read twice or open to two readings

1. **`partly` (acceptance-tester.md return block; report template, "Verdict cell" and example row 2).** The verdict table in step 2 yields only `fails`, `not verified` or `works`. A tester cannot tell when `partly` applies, and C18 invites it.
2. **"Row the fix could affect | Re-test it in full" and "Row that failed on a sampled item".** One row can match both. "In full" could mean repeating the first sample, or replacing it with new items.
3. **"First check all items for that class of error."** It does not say whether a program must do this, or what to do when the class needs judgement, such as unnatural wording. That could mean judging all 600.
4. **"or when it concerns money … whatever it states".** It could cover the whole row or only the money part. In C21 that is 40 layouts or 5.
5. **"at most 10% outside the range recorded for that version".** It could be 10% of the nearest end of the range or 10% of the range's width.
6. **"your run alone would give the same verdict".** "Your run" is singular, but a comparison needs one run per version.
7. **"Something a fix can settle, which includes every failed row".** It sits beside "Only rows no fix can settle". A `not verified` row caused by a crashed tester, or by a test that only uses a fake, fits neither clearly.
8. **"on every run check that the change installs or loads".** "Every run" could mean every tester dispatch or every test execution.
9. **"within two more fix rounds" (fixes.md) and "after two fix rounds" (acceptance.md).** It is unclear whether the first review fix counts, and whether rounds used before review carry over. "These rounds use no review round" also needed a second read.
10. **"cannot run, or is skipped" (checker table).** It is unclear whether "skipped" refers to the checker or to acceptance testing.
11. **"On any other end, return the change to Build".** "End" means the suite's ending, which only becomes clear from the previous sentence.
12. **"Split the remaining rows across parallel testers … by default".** It does not say one tester per row or how many testers.
13. **Tester's `nit`.** No file says where it is recorded before review. fixes.md covers only nits from reviewers.
14. **Severity words `fatal`, `important`, `nit`.** They are used throughout but not defined in these files.
15. **"When Build reports its complete package suite still running, start testing now."** It could be read as skipping the "Decide" step, and it does not say whether the checker may be run during the suite.
