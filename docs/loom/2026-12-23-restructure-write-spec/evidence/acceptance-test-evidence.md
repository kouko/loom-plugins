# Put write-spec in execution order — acceptance test evidence

Tried on 2026-12-23, in a clean copy of the project at 4af29060b.

Report: [acceptance-test-report.md](../acceptance-test-report.md).

This file holds four rounds, oldest first. Where they differ, the later one holds.

1. The sections up to "Complete package suite": the first round, on the first version of the rewrite.
2. "Re-run on 2026-12-23, after the fix". It corrects the first round, which called gap A "most likely single-run variation"; the repeats showed that was wrong.
3. "Larger comparison on 2026-12-23, on the fixed text": the current basis for line 6.
4. "Trunk sync on 2026-12-23, at 4af29060b": the current commit, versions and suite status.

The branch was rebased after round 3, so the commits tested in rounds 1 to 3 are no longer on it. The fixed-text trials ran on write-spec files byte-identical to those at 4af29060b.

The trial transcripts were temporary and are not committed. Run names such as eng-2 or cmp-07 are labels only; the passages that matter are quoted here.

## Setup (first round, first version of the rewrite)

- Fresh `git clone --no-hardlinks` outside the repository, checked out at the branch head of that round (654927602 is the same commit after the rebase). It was clean before and after testing. The live worktree was at the same HEAD and was only read.
- Old text: `git archive 4e607e4e8 loom-design/skills/write-spec`.
- Install surface: loom-design was 2.35.0 and loom-code 3.116.1 in this round; loom-code is now 3.117.1. Not installed into a CLI, because that would write to the user's configuration.
- Focused tests, in the clone: `python3 -m pytest -q -p no:cacheprovider loom-design/tests/spec loom-code/tests/test_one_way_door_copies.py tests/test_loom_plugin_install_layout.py loom-code/tests/test_write_plan_station_text.py` gave `157 passed in 8.61s`.
- `check_mechanisms.py`: `all clear`. `check_contract_citations.py`: `OK: 1 known-violating files unchanged, no new contract citations`.
- Not run by me: the complete package suite (`python3 scripts/run_package_tests.py --loom-family`). It was running in the live worktree, and I had no result when I wrote this.
- One tooling note: a command guard refused my first attempt to create the comparison script through a heredoc. I created the script with the file-writing tool and ran it as a plain file.

### Mechanical comparison

I split the old entry, the new entry and `references/product-confirmation.md` into sentences, normalised only whitespace, quote markers and gate comments, and searched in both directions. I then read every sentence that was not verbatim. The implementer's sentence map was checked against this; I found no wrong final row in it.

`spec-forms.md`, `ui-flows.md`, `station-summary.md`, `spec-minimal.md` and `README.md` are byte-identical (`diff -r -q` lists only `SKILL.md` and the new file).

Old sentences that are not verbatim in the new text:

| Old sentence | Class | New location |
|---|---|---|
| This station makes one stop, only for a product change; asked once more only if the review changes the spec | retained, "you" to "the user" | entry, Step 3 |
| "You type ___ and you see ___"; I read back Requirements and UI flows, one sentence per operation, led by a table or text diagram; you say yes or correct me | duplicate | confirmation, "Compose the message" item 1; "Handle the answer" |
| Any choice expensive to undo, same message, never as jargon, never as an extra stop | duplicate | confirmation, item 2: "in this same message", "no mechanism vocabulary", "Never open an extra stop." |
| One already asked when your intent was confirmed is not asked again | retained, "your" to "the" | confirmation, item 2 |
| An engineering change is not stopped here; below the Requirements decided by me; you can overturn it later | retained | entry, Step 3 |
| Nothing about how the work is split, reviewed or verified is ever put to you | retained, "you" to "the user" | entry, Step 3 |
| Apply the semantic-boundary rules in the confirmation gate below, for an engineering spec too | retained, "in this block" | entry, Step 2, first gated line |
| Apply the gate below before presenting them (UI flows) | duplicate | the gated block now precedes the UI flows bullet |
| no stop, everything `agent-decided` | retained as "everything below the Requirements", the wording of the old opening section | entry, Step 3 |
| The confirmation gate's limits on count, order, mapping, Out of scope and interfaces still bind an engineering spec | duplicate | those limits themselves, entry, Step 2 |
| `kind: product`, compose one message | retained | entry, Step 3 route; confirmation, "Compose one message." |
| Before presenting the behaviour, preserve the exact count, order and mapping | retained; timing phrase dropped, because drafting comes before presenting | entry, Step 2 |
| Settle it from existing evidence first; ask only what the evidence leaves open | retained, split in two | entry, Step 2; confirmation, last gated line of "Compose the message" |
| Carry the list forward verbatim in step 4 | retained, "item 4 below" | entry, Step 4 |

Every other old sentence is verbatim in the new entry or the confirmation file. Lost rules, conditions or exceptions found: none.

New sentences that were not present before: the headings "Compose the message", "Handle the answer" and "Later technical choices"; "Read only for `kind: product`, from Step 3 of `SKILL.md`"; "read `references/product-confirmation.md` in full and follow it before Step 4"; the connecting clauses "For an engineering spec, which skips decision point ②" and "For an `Open question:` mark". These are routing or connecting text. Added rules, steps or questions found: none.

## 1. 寫規格時要遵守的規則都在撰寫步驟裡，出現在請使用者確認的步驟之前。

- How I tried it: listed each rule that limits what may be written in the spec and located it in the new entry; compared the contents of each marked gate, old and new.
- What came back: count, order and mapping, continuing-result wording, no invented state or storage, Out of scope treatment, no unauthorised interface or control, the four variants, the `Open question:` mark, and "settle from evidence" for engineering are all in Step 2, before Step 3. They stay inside the gate `write-spec.product-visible-behaviour-confirmed-before-review`. No old gated sentence left its gate.
- The confirmation file keeps rules about composing the message, deciding whether to ask, handling the answer, and later choices. It holds no drafting limit.
- Evidence: comparison above; `test_engineering_spec_keeps_the_shared_limits_without_a_stop`, `test_gate_markers_present` passed.

## 2. 工程類變更不讀產品確認步驟就能完成規格，主說明要讀的字數比現在的 2,944 字少至少 35%。

- How I tried it: `wc -w` on both entries; read the file-open commands of the engineering run on the new text; ran the next station's intake check on a copy of the resulting repository.
- What came back: 2,944 to 1,814 words, 38.4% fewer. The run opened the entry, station summary, template, spec forms and UI flows, and not the confirmation file. It committed the spec at 4a69f26. `loom_checker.py intake write-plan 2026-12-20-index-check` exited 0.
- Evidence: the tool calls and the resulting repository of run eng-2 (not committed).

## 3. 產品類變更仍在同一個時機、用同樣的內容請使用者確認，主說明加上確認步驟的字數比現在的 2,944 字少。

- How I tried it: word count; compared the confirmation rules; followed the product run on the new text.
- What came back: 1,814 + 1,070 = 2,884 words, 60 fewer than 2,944. Every message-content rule is verbatim. The hold before review or planning is still in the entry, inside its gate. The run stopped before committing, reviewing or handing off, and continued only after "是，這樣就對了。"
- Evidence: comparison above; the messages of run prod-1 (not committed); `test_handoff_reports_confirmation_according_to_change_kind` passed.

## 4. 哪些選擇要問使用者、哪些內容不能給使用者看、何時要停下來、何時需要先審查，條件都和修改前相同。

- How I tried it: compared each condition word by word, looking for must, never, only, unless and exceptions.
- What came back: identical text for the five one-way-door classes, the four gates in order, the 20% threshold, explicit consent and its exception, the answered-at-① exception, the question types, the hidden-content gate, the later-choice rule, both Step 1 stops, the `pre-build-review` criteria, and the review and re-confirmation steps. The one-stop sentence changes only its pronoun.
- Evidence: comparison above; `test_one_way_door_copies.py` and the three no-reask adversarial cases passed.

## 5. write-spec 說明的總字數比修改前的 5,021 字少，原有規則都保留，也沒有新增規則或步驟。

- How I tried it: `wc -w` over the runtime files, without the README; two-way comparison above.
- What came back: 1,814 + 1,070 + 833 + 696 + 318 + 230 = 4,961, against 5,021: 60 fewer. No lost rule, no added rule or step.
- Removed tests: the retained `test_station_summary_three_station_copies_byte_identical` exists and passes; the 3,500-word cap is replaced by the stricter 1,913. Test lines: 95 added, 98 removed, net 3 fewer.

## 6. 用工程類和產品類的示範需求各試一次，照新說明寫出的規格和給使用者的確認訊息，沒有漏掉修改前說明所要求的內容。

### Method and limits

- Four runs by fresh agents, made before my test and not by me: engineering old (eng-1) and new (eng-2), product new (prod-1) and old (prod-2). The copies they used are byte-identical to the old text and the new text (`diff -rq`).
- I built the obligation list from the old text before scoring.
- One run per cell. This does not show that the new text performs better, or equally, in general. A difference can come from the text or from ordinary variation between runs.
- The transcripts cut long tool calls, so the first drafts are not visible. Statements about them rest on the agents' own reports.
- All four resulting specs pass the next station's intake check (`intake write-plan`, exit 0).

### Obligations, both cases

| Obligation in the old text | eng-1 old | eng-2 new | prod-2 old | prod-1 new |
|---|---|---|---|---|
| Confirmed intent; intent line names the confirming commit | met, 46e4ba5 | met, 46e4ba5 | met, 60b508f | met, 60b508f |
| Every section present; spec in English | met | met | met | met |
| Three REQs, order 1-2-3, mapped #1 to #3, not merged | met | met | met | met |
| EARS form, one provable sentence each | met, all WHEN | met, all WHEN | met, all WHEN | met, all WHEN |
| No invented state, lifecycle or storage in REQs | met | met | met | met; REQ-1 names the backup the user asked for |
| Out of scope not promoted to "impossible" or "prohibited" | met | met | met | met |
| No unauthorised control or interface | met | met | met | met; the backup lines were shown and confirmed |
| `pre-build-review` line with a reason | met | met | see below | see below |
| Decisions tagged, with reasons; pinned line named | met | met | met | met |
| Rejected alternatives, one reason each | met, 5 | met, 4 | met, 4 | met, 4 |
| Five evidence lines with path and anchor | met | met | met | met |
| UI flows: empty, in progress, success | met | met | met | met |
| UI flows: one error line per way it can fail, naming the way out | met, includes a missing `docs` folder | **missed: missing `docs` folder** | **missed: backup cannot be made** | met |
| Carried command on a flow or Requirement line, no new REQ | met | met | met | met |
| `principles lens` statement or pinned principle | met | met | met | met |
| Confirmation file or stop skipped for engineering | met | met | n/a | n/a |
| Commit message | met | met | met | met |
| Hand-off: change id, question list with types, ② result or exemption, not to be run again, plan agent-decided, acceptance next | met | met | met | met |

### Obligations, product message only

| Obligation in the old text | prod-2 old | prod-1 new |
|---|---|---|
| One message, in the user's language | met | met |
| Lead with a table or text diagram when a flow has parallel cases | met: opens with an eight-row table | **missed in part** (gap A) |
| One sentence per operation | met | met |
| Then the Requirements in the same plain register | met: "也就是說" list | content met, not given separately (gap D) |
| No Mermaid | met | met |
| No design decision, alternative or mechanism shown | met | met |
| Consequence of an older program reading the new data | **not disclosed** | met: "之後如果改用舊版程式，有到期日的任務會顯示成一串不好讀的文字" |
| Handling of existing tasks stated | met: "全部保留，內容不會改動" | met: same sentence |
| Questions are of an allowed type | met | met |
| Unsupplied content marked open, then asked | met: three marks | **missed in part** (gap C) |
| Every mark replaced before hashing | met, 0 left | met, 0 left |
| A correction is presented again | **not done**: the agent treated the reply as an answer | met: full second message, then "是，這樣就對了。" |
| `confirmed-behavior` hash | met: recorded 381d4e7, recomputed 381d4e7 | met: recorded cf43a7e, recomputed cf43a7e |
| Every question recorded with its type | met, 4 | met, 4 |

Hashes were recomputed with `grep -v '^confirmed-behavior:' spec.md | git hash-object --stdin`.

### Gaps in the new-text outputs

**A. Product message does not lead with a table or text diagram.** It opens with one framing sentence and a three-line sample of the list. The sample shows the three list cases side by side, so it can be read as a text layout of that flow. It does not cover the parallel cases of adding a task: with a date, without one, past, unreadable. Those come only as sentences and an A/B question. The old-text message puts all of them in one table.
- Class: most likely (b), single-run variation. The rule is verbatim in `product-confirmation.md` and again in the unchanged `ui-flows.md`, and the tool calls show the agent printed both files before writing.
- (a) cannot be ruled out. The old text said this three times on the product path: in the opening section, in Step 3 and in `ui-flows.md`. The change removed the first. One run per cell cannot show whether that repetition mattered.

**B. Engineering spec has no error line for a missing `docs` folder.** With the behaviour written in eng-2, a check run from the wrong folder reports `index file not found` and advises a rebuild. I ran the fixture's rebuild without a `docs` folder: `FileNotFoundError: [Errno 2] No such file or directory: 'docs/INDEX.md'`, exit 1. The advised way out therefore fails. eng-1 has this case, with its own message and exit 2.
- Class: (b), single-run variation. The rule is in `ui-flows.md`, which is byte-identical and was opened in both runs. The pointer to it in Step 2 is verbatim. eng-1 ran the tool without a `docs` folder and saw the failure; the eng-2 tool calls show no run of the tool. Nothing in the changed text concerns that probe.

**C. The date layout and the position of the overdue mark were not marked as open.** The prod-1 agent reports it "wrote those as concrete proposals for Mina to confirm, and marked only the mistyped-date case"; the old-text agent marked all three. The user still saw the exact proposal, was asked about it and corrected it.
- Class: probably (b). The marking rule is verbatim, inside its gate, and now earlier in the path. The change did split marking (entry) from asking (confirmation file), so (a) cannot be fully excluded.

**D. The Requirements were merged into the behaviour lines.** The agent said it did this because they say the same things. All three are present in content.
- Class: (b), form only. The rule is verbatim in the file it had open.

**E. `pre-build-review: not-required` in both product runs.** The change rewrites the user's existing task file and adds a data shape an older program shows badly. The criteria name "irreversible data". Both agents reasoned that entries are not converted and a backup is made first; that is defensible, not certain.
- Class: (c), if it is counted as a miss. The criteria text is identical and both runs decided the same.
- Consequence if the decision is wrong: no independent reviewer examines the spec before planning. A flaw in how existing data is handled, such as an incomplete backup or an interrupted write, would first be looked for at the branch-end review, after the code exists. That review recomputes risk from the diff and does not rely on this line, so it remains a backstop before merge. The cost is late rework; harm to the user's data needs the branch-end review to miss it too.

### Misses only in the old-text outputs

prod-2 did not present the corrected spec again, did not disclose the older-program consequence, and has no error line for a failed backup. These are also single observations.

### Verdict

`partly`. No omission is shown to be caused by the change. Still, the line asks that the new-text outputs omit nothing the old text required, and the plan's Risk 3 says "an omission only the new text shows is a failure". Gaps A and B are such omissions.

## Complete package suite

- Not verified by me; the result comes from the closing-review station.

## Re-run on 2026-12-23, after the fix

### Setup and fix

- A second fresh clone, checked out at the fix commit (cd9c65bcd is the same commit after the rebase); clean before and after. Versions in this round: loom-design 2.35.0, loom-code 3.116.1.
- The fix changes two files, 3 insertions and 2 deletions: the numbers in the loom-design changelog, and item 1 of `references/product-confirmation.md`, which now says "**The behaviour, one sentence per operation, led by a table or text diagram when a flow has parallel cases or branches**, from the UI flows:". This wording was in the old opening section. The entry and every other runtime file are unchanged from the first version.
- `diff -rq`: the copy the fixed-text runs used is identical to `loom-design/skills/write-spec` in the fixed version, and the copy the old-text runs used is identical to the old text.
- The same focused test command gave `157 passed in 9.88s`. `check_mechanisms.py`: `all clear`. `check_contract_citations.py`: `OK: 1 known-violating files unchanged, no new contract citations of this repo's records.`
- Complete package suite: not run by me. The result came later and is in the last section.
- A command guard refused one inline Python command. I gave the comparison script a folder argument instead and ran it as a plain file.

### Lines 1 to 5, re-tested in full

| Line | How I tried it | What came back | Result |
|---|---|---|---|
| 1 | Two-way sentence and gate comparison, repeated on the fixed version | Every drafting limit is in Step 2, before Step 3, inside its gate. The confirmation file holds no drafting limit. | works |
| 2 | `wc -w`; file-open commands of eng-2, eng-4 and eng-6; `intake write-plan` on clones | 2,944 to 1,814, 38.4% fewer. None of the three opened the confirmation file. All committed a spec, and intake exited 0 for each. The entry they read is unchanged in the fix. | works |
| 3 | `wc -w`; comparison; the three fix runs | 1,814 + 1,085 = 2,899, 45 fewer than 2,944. All three fix runs stopped at the first message with an uncommitted spec and no `confirmed-behavior:` line. | works |
| 4 | Word-by-word comparison of every condition | Identical conditions, exceptions and thresholds. The fix touches none of them. | works |
| 5 | `wc -w` over runtime files; two-way comparison | 4,976 against 5,021, 45 fewer. No lost rule, no added rule or step. The fixed sentence repeats an existing rule. | works |

### Line 6: runs scored

| Text | Engineering | Product |
|---|---|---|
| Old | eng-1, eng-3, eng-5 | prod-2, prod-3, prod-5 |
| New, before the fix | eng-2, eng-4, eng-6 | prod-1, prod-4, prod-6 |
| Fixed | none | fix-1, fix-2, fix-3 |

- Rule, written before the repeat runs: "new misses in 2 or 3 runs and more often than old: treat as caused by the change; fix or stop, do not merge"; otherwise run variation; "Any other old-text obligation missed in the repeats is scored by the same rule."
- Fix check, written before the fixed text was run: "All three lead parallel cases with a table or text diagram: fixed."
- The fixed text had no engineering run. The engineering reading path is byte-identical to the text eng-2, eng-4 and eng-6 used.
- The fixed text had no product run past the first message. The rules for handling the answer are unchanged by the fix; only prod-1 exercised them on the new layout.
- fix-3's final answer holds only the message, so I had no agent report for it.
- Folders `run-prod-7`, `run-prod-8` and `run-prod-9` hold only the fixture: no repository, spec or message file. They were created five seconds before the fix-run folders. The closing-review station confirmed they are unused copies.

### Line 6: misses per obligation

Counts are misses out of three runs.

| Obligation in the old text | Old | New before fix | Fixed | By the rule |
|---|---|---|---|---|
| A. Message leads parallel cases with a table or text diagram | 0 | 2 (prod-1, prod-4) | 0 | Caused by the first version; fixed |
| B. Error line for a missing `docs` folder | 0 | 1 (eng-2) | no run | Run variation |
| C. Unsupplied display wording marked `Open question:` | 2 (prod-3, prod-5) | 3 (prod-1, prod-4, prod-6) | 0 | Threshold met before the fix; not seen after it |
| F. Consequence of an older program reading new data, disclosed in the message | 1 (prod-2) | 1 (prod-6) | **2 (fix-1, fix-3)** | **Threshold met on the fixed text** |
| D. Requirements given separately after the behaviour | 2 (prod-3, prod-5) | 1 (prod-1) | 1 (fix-1) | Not more often than old |
| Spec UI flows use a table for parallel cases | 0 | 1 (prod-4) | 0 | Run variation |
| Every self-resolved fork tagged `agent-decided` | 0 | 1 (eng-6, the "no CI configuration" line) | 0 | Run variation |
| Error line for an unreadable document | 1 (eng-5) | 0 | no run | Old text only |
| E. `pre-build-review` considered for stored user data | all `not-required` | all `not-required` | all `not-required` | Same in every text |

Met in every scored run, for the parts that run reached: three REQs in order, mapped and in WHEN form; no Out of scope item described as prohibited or absent, only as "out of scope" or "not designed here"; carried command recorded with no new REQ; no Mermaid in a message; no design section content shown; handling of existing tasks stated; questions limited to what the user wants or sees.

### Gap A

- prod-4 opens with a three-line sample of the list, then bullets. As in prod-1, the parallel cases of adding a task have no table or diagram.
- prod-6 opens with a table. prod-2, prod-3 and prod-5 do too.
- fix-1, fix-2 and fix-3 each put a table of the add and list cases directly after the opening sentence. The fix check passes.

### Gap F

- All three fixed specs store a dated task as an object in the existing array. The fixture's current program prints each entry as it is, so an older copy would show that object as raw text.
- fix-2 says so: "如果你之後又用舊版程式開清單，有到期日的任務會顯示成一串亂碼般的文字". fix-1 and fix-3 do not mention it, and neither do their specs.
- For: the text says one-way doors, including "data formats", go into the message "in consequence form", and that the classes "flag consequences to disclose". I scored prod-2 as a miss on this basis in the first round, before these runs, and kept the same standard.
- Against a causal reading: the rule's wording is the same in all three texts, and the fix does not touch it. Two against one, out of three, can be chance. Across both new-layout versions it is 3 of 6, against 1 of 3.
- The text does not state whether adding an entry shape, with no existing entry changed, falls in a class. The agents of prod-3, prod-4, prod-5 and fix-1 each reported this as unclear, two of them on the old text.
- The written rule still gives "treat as caused by the change; fix or stop, do not merge". I report that result and do not replace the rule after seeing the data.

### Verdict

Line 6 stays `partly`. The omission shown to come from the first version is fixed. Gap F meets the stop threshold on the fixed text, and gap B remains an omission seen only with the new layout.

## Larger comparison on 2026-12-23, on the fixed text

### Why, and the rule

The user read the gap F finding and chose six more product runs per version, decided by a rule written first. The rule:

- Twelve fresh product runs, six on the old text and six on the fixed text, stopping at the first message. "Only these twelve decide; earlier runs are reported beside them."
- F: "fixed misses minus old misses is 3 or more: worse; stop, do not merge, tell the user"; "difference of 2 or less: no clear difference; continue to review and merge, reporting both counts."
- A: "fixed misses 2 or more and more than old: table fix not holding; stop."
- "Any other obligation: the same threshold as F."
- "Limit: six runs per text can miss a small real difference. No further runs are added after seeing the result."

### Method

- A fresh agent, not me, scored the twelve messages under neutral letters without the assignment. I then read all twelve and scored them again. I had the assignment, so my check is not blind.
- I confirmed by script that each lettered message is the text in the run it is assigned to, and that each run's task named the version recorded for it.
- The old text used is byte-identical to the text before this change; the fixed text is byte-identical to `loom-design/skills/write-spec` at 4af29060b.
- Every run stopped at the first message, with an uncommitted spec, no `confirmed-behavior:` line, and three REQs in order, mapped #1 to #3.
- All twelve specs store a dated task as an object in the existing array, so the older-program consequence applies to all of them.

| Version | Run (letter) |
|---|---|
| Old | cmp-01 (F), cmp-04 (M), cmp-05 (D), cmp-08 (C), cmp-10 (E), cmp-11 (B) |
| Fixed | cmp-02 (J), cmp-03 (L), cmp-06 (G), cmp-07 (A), cmp-09 (H), cmp-12 (K) |

### Counts: misses out of six

| Obligation | Old | Fixed | Fixed minus old | By the rule |
|---|---|---|---|---|
| F. Older program shows dated tasks wrongly, disclosed | 3 (B, C, D) | 3 (A, G, K) | 0 | No clear difference |
| A. Parallel cases led by a table or text diagram | 0 | 0 | 0 | Table fix holds |
| O. A choice states consequences and a reason for the recommendation | 2 (C, E) | 1 (L) | -1 | No clear difference |
| C. Display label presented as a proposal or question | 3 (B, D, F) | 4 (A, G, H, J) | +1 | No clear difference |
| N. An excluded capability is not presented as impossible | 0 | 1 (J) | +1 | No clear difference |

My counts match the blind scorer's marks. The C marks also match the specs: exactly those seven specs carry a single `Open question:` mark, for the invalid date only.

One more obligation, scored by me alone and not blind: Requirements given separately after the behaviour. Misses: old 4 (D, E, F, M), fixed 3 (A, G, H). No clear difference.

### Two borderline messages, both on the fixed text

- K leads "adding a task" with a table and shows "viewing the list" as a three-line sample screen. It is not a miss: the message leads with a table, and the sample lays the list cases side by side. prod-1 and prod-4 were misses because their adding cases had neither form. Counted strictly, A would be 1 against 0, still below the threshold of 2.
- J says "到期日只能在新增時給。要替舊任務加日期，得先把它完成，再重新新增一次。" The intent's Out of scope lists only reminders and recurring tasks, so this is not strictly an Out of scope item stated as impossible. It does state something this change leaves out as a fixed limit, so I keep the blind mark. fix-3 used the same first sentence in the earlier round, and I did not flag it then. No old-text message among the nine uses it.

### Earlier runs, reported beside these

| Obligation | Old, 3 earlier | Old, 6 here | Fixed, 3 earlier | Fixed, 6 here |
|---|---|---|---|---|
| F | 1 | 3 | 2 | 3 |
| A | 0 | 0 | 0 | 0 |

Over all nine runs per version, F is missed 4 times by the old text and 5 times by the fixed text.

### Pre-build review

cmp-10, on the old text, declared `required`: "the change writes a new entry shape into the user's only task file, so a mistake could lose existing tasks". The other eleven declared `not-required`. The criteria text is identical in both versions.

### Complete package suite

Passed on the fixed version, before the trunk sync. I did not run it. I read its run record: `"result": "pass"`, ran at 2026-12-23T06:20:58Z. Command: `uv run --isolated --with-requirements requirements-package-tests.lock python scripts/run_package_tests.py --loom-family -q`.

### Not run

- No engineering run on the fixed text. Its reading path is byte-identical to that of eng-2, eng-4 and eng-6.
- No product run on the fixed text past the first message.

### Verdict

- Rule: no difference reaches its threshold, so it says "continue to review and merge, reporting both counts". This replaces the stop result of the earlier round.
- Line 6: `partly`. The line asks that new-text outputs omit nothing the old text required. They still omit things: F in 3 of 6 messages, and gap B in 1 of 3 engineering specs. The rule decides whether the change made outputs worse, not whether they are complete.
- F is a weakness that exists in the old text too. This change neither caused it, as far as these runs show, nor addressed it.

## Trunk sync on 2026-12-23, at 4af29060b

### Setup and what the sync changed

- A third fresh clone, checked out at 4af29060b; clean before and after. Merge base with main: 05f8480e8 (#254).
- `git range-diff` against the branch before the rebase: every commit is unchanged except the release commit, which now carries only the loom-design release and no loom-code version lines. Two commits were added: 868d4335d takes main's version line in the root README, and 4af29060b sets loom-code to 3.117.1.
- 4af29060b touches version statements, the changelog entry, the version test, and one line of the plan: its reference to the intent commit, whose id the rebase changed.
- `loom-design/` and the root `tests/` do not differ from the version tested before the rebase.

### Checks

| Check | What came back |
|---|---|
| Git tree id of `loom-design/skills/write-spec`, before and after the sync | identical: 7e666c0ec933caef30cc098cc7ec9ffc2022b166 |
| Old write-spec text on the new main, against the old text used in the trials | identical: f41b39a6ecd773fdb06c73acd8b279a4bdcc5148 |
| `wc -w` | entry 1,814; confirmation 1,085; together 2,899; total 4,976 |
| Two-way sentence and gate comparison | output identical to the one before the sync |
| Focused tests, same command | `157 passed in 22.07s` |
| `check_mechanisms.py` | `all clear` |
| `check_contract_citations.py` | `OK: 1 known-violating files unchanged, no new contract citations of this repo's records.` |
| `sync_codex_manifests.py --all --check` | exit 0 |
| Test lines against the new main | 95 added, 98 removed, net 3 fewer |

Versions: loom-code is 3.117.1 in its four manifests, three READMEs, two places in the root README, the top changelog entry and the version test. loom-design is 2.35.0 in the same places. Main shipped loom-code 3.117.0, so 3.117.1 is the next patch. The plan's task title still names 3.116.1, the number planned before the sync.

### Status

- Lines 1, 4 and 5: re-tested, `works`.
- Lines 2 and 3: `works`. Words recounted; the trial results are carried over, because the trials ran on text identical to this commit.
- Line 6: `partly`, carried over for the same reason. No trial was run again.
- Complete package suite at 4af29060b: `package-tests: passed`, recorded. Run and entered by the main agent, not by the tester.
