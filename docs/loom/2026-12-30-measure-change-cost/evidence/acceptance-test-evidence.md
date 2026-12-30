# Measure what each change cost — acceptance test evidence

Tried on 2026-12-30, in a clean copy of the project at e950b87.

Setup for every row: a fresh clone checked out at that commit, Python 3.13, no
install step. `--help` printed the options, and a missing log folder ended with
an error message and exit code 2 instead of an empty report. The change's own
test file gave `40 passed` (`python3 -m pytest tests/test_measure_change_cost.py -v`).

Inputs:

- Hand-written set H: three sessions, seven subagents, four broken lines and one
  dangling link, written by the tester with expected values worked out by hand.
- Hand-written sets for the before/after comparison and for privacy.
- Container sample: the real logs of the session that was building this change
  (main log plus four subagent logs, no version visible in the logs).
- Computer A: the program's raw output, pasted by the user. The logs themselves
  were not available to the tester.
- Computer B: nothing was available to the tester.

`<logs>` below stands for the folder used.

## 1. 給一份對話紀錄，程式列出每個變更的各階段時間、審查輪數、subagent 數、實際模型和 token。
- How I tried it: `python3 scripts/measure_change_cost.py --logs <logs>` on set H and on the container sample.
- What came back, set H, first change: 46.0 main-agent minutes, 2 review rounds, 5 subagents, 17,124 fresh tokens, 1,400 output, 20,000 cache reads, all 3 models. All equal the hand-worked values. The 60 minutes before a typed user message were left out. The two overlapping reviewers made one round, the later one a second.
- By stage, set H: build implementer 10.0 min, closing-review reviewers 16.0 min (5+7+4), acceptance-tester 8.0 min, main agent 30.0 min in closing-review. Equal to the hand-worked values.
- Container sample: one change with four subagents. A plan reviewer is listed under capture-intent, because that session read the plan station's instructions from the repository copy, which the program ignores by design and says so in its description.
- Evidence: captured output above; tests `test_stage_time_skips_waiting_for_the_user`, `test_review_rounds_group_overlapping_reviewers_and_count_a_resume`, `test_a_role_that_settles_the_stage_overrides_a_stale_station`.

## 2. 同一則回應在紀錄裡分成多行時，token 只算一次；subagent 的用量算進派出它的變更。
- How I tried it: set H holds one reply on three lines with output 5, 20 and 50, and subagents whose own branch is the main branch while their session is on the change's branch. On the container sample, a separate short script that does not import the program recomputed the tokens per log.
- What came back: the split reply counted once, at 260 fresh tokens. The four subagents recorded on the main branch were added to the dispatching change. On the container sample all four subagents and the main log matched exactly:

| Log | Fresh | Output | Cache reads |
| --- | --- | --- | --- |
| subagent 1 | 132,765 | 24,167 | 1,361,016 |
| subagent 2 | 98,168 | 4,383 | 225,394 |
| subagent 3 | 150,099 | 11,784 | 387,354 |
| subagent 4 | 135,999 | 18,520 | 905,983 |
| main log (57 replies, unattributed) | 600,486 | 75,545 | 14,015,867 |

- Evidence: the program printed the same fresh and cache figures, and 58,854 output for the four subagents together, which is their sum. The program does not print output for unattributed replies.

## 3. 用同一個指令和同一份紀錄重跑，得到相同的數字。
- How I tried it: ran the same command twice on set H and twice on a frozen copy of the container sample, then compared bytes with `cmp`. Also ran a fixed `--until` before and after appending a later record.
- What came back: byte-identical each time. The run on the live, still growing folder with the same `--until` was also identical to the frozen copy.
- Evidence: `cmp` reported no difference in any comparison; test `test_since_and_until_bound_what_is_measured`.

## 4. 程式算出 #297 前後各自的驗收次數、總時間、中位數，以及最慢 12 次占的比例，並說明 #297 寫的 172 次與 32% 能否重現。
- How I tried it: (a) 15 hand-written runs of 1 to 15 minutes before and 10 of 2 minutes after; (b) runs with versions 3.9.0, 3.140.0 and 4.0.0 and without a version, on both sides of the split time; (c) a script that parsed computer A's raw output and compared every computer-A figure in `measurement.md`; (d) the container sample with the recorded split options.
- (a): before 15 runs, 120.0 min, median 8.0, share 95%; after 10 runs, 20.0 min, median 2.0, share 100%. Equal to the hand-worked values.
- (b): 5 before, 26 after, 12 placed by time, as expected. 3.9.0 was treated as older than 3.140.0. Without a split time, 3 runs without a version were reported as on neither side.
- (d): 0 before, 1 after, placed by time. The one run is this acceptance test, still in progress.
- (c), computer A, all matching unless noted:
  - Acceptance: 206 runs, 2762.7 min, median 7.5, share 29%; after side 0. 131 runs outside this repository. 0 without a version.
  - Two-week window: 195 runs, 30%. 195 − 172 = 23.
  - 54 changes, 732 subagents and 155,878,157 fresh tokens. The per-change, per-stage and ranking tables each add up to that same total.
  - Top five rows: all counts, minutes and tokens match. Shares recomputed: 23.3, 21.0, 13.1, 6.5, 5.7%.
  - Per run: 437,289 tokens for the acceptance-tester; the other four are 246,745, 227,442, 391,706 and 177,250.
  - Stages: closing-review 50.01%, build 34.57%, write-plan 10.46%. The rest is 4.954%, which rounds to 5.0%; the record says 4.9% (finding 2).
  - Largest change: 15.33%. Changes without main-agent time: 22. Unattributed 16,098 and 481,952,746, 3.09 times the attributed total. Unknown ids 4,850 and 346,251,551.
- The statement about 172 runs and 32%: the record says it was not reproduced exactly, gives 195 and 30%, and calls its window an assumption. The two quoted numbers are in the intent of #297, which says "近兩週" with no dates or script. The split time is within one second of the merge commit's time.
- Not checked by the tester: every computer-B figure (24 runs, 201.9, 4.3, 84%, 18 outside, 22 runs, 86%, 1210.2, the 18 general-purpose runs, and the separate recomputation), the script revision used on computer A, which its output does not state, and the confirmation time of #297 that sets the two-week window.
- Evidence: captured output of the steps above; `measurement.md` in this folder.

## 5. 前後任一邊少於 10 次時，輸出標示「資料不足」，不寫變快或變慢。
- How I tried it: 9 before and 10 after, 10 before and 9 after, 5 and 26, 0 and 1, and 15 and 10.
- What came back: the first four printed `資料不足：任一邊少於 10 次，不判斷變快或變慢。` and no median change. Only 15 and 10 printed `中位數變化：8.0 → 2.0 分鐘。這是觀察到的差異，不證明原因。` Computer A's raw output (206 and 0) also carries the 資料不足 line.
- Evidence: captured output; test `test_small_samples_never_get_a_conclusion`.

## 6. 輸出把步驟依用量由高到低排列。
- How I tried it: read the ranking for set H, and checked computer A's ranking with a script.
- What came back: set H: 7,301, 5,616, 3,403, 393, 262, 260, 0. Computer A: 50 steps, ranks 1 to 50 without a gap, fresh tokens never increasing. Each step's count and tokens equal the sum of its rows in the per-change table. The rows inside each change are also in descending order.
- Evidence: script output `desc True 50 True`, `mismatch tokens/count []`.

## 7. 對不到變更、看不出版本和讀不懂的紀錄都列出數量。
- How I tried it: set H holds a main-branch reply, a subagent whose prompt names two changes, a session and a subagent on an id this repository does not have, four broken lines and one dangling link. The version cases are those of row 4 (b).
- What came back: unattributed 2 (138 tokens), id not in this repository 2 (777), unreadable lines 4, unopenable files 1. The foreign id was counted, not shown. No version: 12 placed by time, or 3 on neither side when no split time was given.
- Evidence: captured output; tests `test_unmatched_other_and_unreadable_records_are_counted_not_guessed`, `test_the_report_shows_what_it_leaves_out`.

## 8. 程式執行前後，對話紀錄的內容不變；程式的輸出和 repo 裡的檔案都不含對話內容、個人路徑，也不含其他專案的名稱。
- Logs unchanged: a digest of names, sizes, modes, modification times and contents was the same before and after on set H and on the frozen container sample. A Python audit hook recorded no file opened for writing, no network event and no started process.
- Output, set H: marker words were placed in prompts, replies, tool results and subagent descriptions, plus a personal path, a foreign change id and a foreign plugin's agent. None appeared.
- Output, container sample and computer A: no path or conversation text; computer A's list of agent names was read in full and holds no recognisable project name.
- Repository files: all files of the change and its commit messages were searched for personal paths, model ids and machine names. The only path-like text is an invented one in the test file. `measurement.md` was read in full: totals, agent roles and this repository's change ids only.
- **Failed**: a subagent on a known change whose recorded type is the free-form name `zebraproject-invoice-check` (an invented project). The program printed it in two tables:

      | 2026-12-28-fix-brittle-tests | （站點之外） | zebraproject-invoice-check | 1 | 1.0 | 3 |
      | 2 | （站點之外） | zebraproject-invoice-check | 1 | 1.0 | 3 | 1 | beta-2 |

  Free-form names do reach the output on real logs: computer A's ranking lists more than 20 of them. The program's own description says that other projects' names are never printed.
- Evidence: captured output above; test `test_command_is_read_only_repeatable_and_prints_nothing_private` covers only a foreign agent on a foreign change.

## Findings at e950b87

1. important — row 8: a free-form subagent name is printed as is, so another project's name in it leaks into the output.
2. nit — `measurement.md` gives 4.9% for all other stages; the raw output gives 4.95%, so 5.0%.
3. nit — in cloud sessions the plugin may be installed in a folder such as `loom-code~g2`. Opening a station file there is not recognised as entering the station, and no version can be read from such an install, so those runs are placed by time. Loading a station the normal way still works, and the runs without a version are counted.

## Re-run on 2026-12-30, at 7dafa15

A new clean clone. The fix changes how agent types are printed, which installed
folders count as a loom plugin, and one figure in `measurement.md`. The change's
own test file gave `42 passed`.

- 1: re-tested — set H was regenerated and measured again. The output is byte-identical to the one checked by hand at e950b87. The container sample still lists its subagents under their loom types.
- 2: carried over — the fix does not touch reading replies, adding up tokens or choosing the change.
- 3: carried over — the fix adds a fixed name comparison and no source of variation; the regenerated set H also gave the same bytes as before.
- 4: re-tested — all before/after cases gave the expected figures again: 15 runs, 120.0 min, median 8.0, 95%; 10 runs, 20.0 min, median 2.0, 100%; versions 5 and 26 with 12 placed by time; 3 on neither side without a split time. `measurement.md` now says 5.0%, which matches the raw output. Applying the new grouping to computer A's raw ranking merges 26 names and leaves the top five rows and the total of 155,878,157 unchanged. The largest merged row is build, with 1,093,863 tokens in 19 runs, at rank 15. The other merged rows are 320,584, 284,994 and 279,562. Computer B remains unchecked, and neither computer was measured again with the new revision.
- 5: re-tested — 9 and 10, 10 and 9, 5 and 26, and 0 and 1 print 資料不足 without a conclusion; 15 and 10 print the median change.
- 6: re-tested — eight unrecognised agents were merged into one row of 8 runs, 8.0 min and 7,816 tokens, equal to the hand-worked sum. That row ranked first, above 902, 802 and 6.
- 7: carried over — the fix does not touch any of the counts.
- 8: re-tested — on a known change, eight agents were given types that should not appear: the invented name `zebraproject-invoice-check`, the foreign plugin type `zebra-plugin:spy`, a name with spaces, `general-purpose zebra`, `xloom-code:zebra`, a loom type followed by a line break and a name, a name with a table separator, and no recorded type. All printed as `其他 agent`; `loom-code:implementer` and `general-purpose` kept their names. A search of the outputs for every marker word and path found nothing. The logs' digest was unchanged, and the audit hook recorded no write, network or process event. The changed repository files hold no private text.

Limit of row 8, checked and judged not to fail it: a type of the shape
`loom-<name>:<agent>` is printed, so the invented `loom-zebraproject:check`
appears. That shape is the type of an agent inside a plugin whose own name starts
with `loom-`, not a name given to one agent. None of the 26 other names in
computer A's output holds a colon, and the only plugin prefix there is `loom-code`.

Findings 1, 2 and 3 above are closed: 1 by the grouping, 2 by the corrected
figure, 3 by recognising such folders (covered by a new test case) and by stating
the version limit in the program's description.

The eight Acceptance lines were compared by script with the intent and are
verbatim in the report and in this file.

## Re-run on 2026-12-30, at d55fa25

A new clean clone. The fix follows linked log folders, counts folders that cannot
be listed, prints only the three loom plugins' and built-in agent types, and
rewords the program's description and `measurement.md`. The change's own test
file gave `46 passed`.

- 1: re-tested — set H gave the same output as the one checked by hand, except for the renamed label `打不開而略過的紀錄檔或資料夾`.
- 2: carried over — the fix does not touch reading replies, adding up tokens or choosing the change; the unchanged set H output covers both parts again.
- 3: re-tested — set H was read directly; through two links to the same folder plus a link back to the parent; through a linked root; through all three roots at once; as a real folder with a link beside it; and with only the subagent folder linked. Every output was byte-identical to the direct one, and a repeat run too. The previous revision found no change at all in the folder that holds only links.
- 4: re-tested — all before/after cases gave output identical to 7dafa15. The new wording of `measurement.md` was read against the raw output: the tables are unchanged; "leaves A's top five rows and total unchanged" holds, with 26 names grouped as before; "A was not measured again with them" matches the raw output, which carries the older label; the unattributed records are now described by examples and the text says the program does not break them down, which is true. It does not say whether B was measured again (finding 3 below). Computer B remains unchecked.
- 5: re-tested — part of the same cases, identical to 7dafa15.
- 6: re-tested — eleven unrecognised agents merged into one row of 11 runs, 11.0 min and 10,522 tokens, equal to the hand-worked sum, ranked above 1,202, 1,102 and 6.
- 7: re-tested — with file permissions enforced, set H plus two folders that cannot be listed and one log that cannot be opened: unattributed 2, foreign id 1 (the other one is in the log that cannot be opened), unreadable lines 4. The last count was 5, where 4 is right, because one of the locked folders also had a link to it. In isolation: a locked folder counts 1, the same folder given twice as a root counts 1, with a link beside it 2, and a link to a missing folder 0. The version counts are as before. The three kinds of record that the row names were all counted correctly.
- 8: re-tested — the eight types of the previous re-run plus `loom-zebraproject:check`, `loom-codex:zebra` and `loom-code-zebra:implementer`, all on a known change: all printed as `其他 agent`. A search of the outputs for every marker word and path found nothing. The digests of the logs and of the linked folder were unchanged, and the audit hook recorded no write, network or process event. The lines added to the repository hold no private text.

The limit about `loom-<name>` types noted at 7dafa15 no longer exists.

Findings at d55fa25, all nits:

1. A folder that cannot be listed is counted once more for each link that leads to it.
2. A link to a missing folder is skipped without being counted.
3. `measurement.md` says that A was not measured again with the later revisions, but not whether B was.

## Re-run on 2026-12-30, at 0f82ae2

A new clean clone. The fix leaves out main-agent gaps that end with injected text
unless a tool call or an unfinished result comes right before, counts a folder
that cannot be listed once, and rewords two places. The merge of the main branch
changed none of this change's files. The change's own test file gave `46 passed`.

- 1: re-tested — set H gave the same bytes as at d55fa25. A new hand-written session with waits after a compaction summary, after an interruption and after a finished turn (60 minutes each), and with work during a running tool, a compaction in mid-turn and a background-task notification, gave 58.0 main-agent minutes, the hand-worked total; d55fa25 gave 178.0. Injected text during a running tool: 24.0 minutes, as expected. A second injected text during the same tool: 19.0 where 24 is right (finding 1 below).
- 2: carried over — the fix does not touch reading token counts or choosing the change; the unchanged set H output covers both parts again.
- 3: re-tested — four of the linked-folder layouts of the previous re-run again gave output byte-identical to the direct one.
- 4: re-tested — all before/after cases gave output identical to d55fa25. The tables in `measurement.md` are unchanged. Its new sentences were read: that A's main-agent minutes may be too high agrees with the change in the rule; that B was measured again at d55fa25 with the same figures cannot be checked by the tester.
- 5: re-tested — part of the same cases, identical to d55fa25.
- 6: re-tested — the ranking of the row 8 set is identical to d55fa25.
- 7: re-tested — with file permissions enforced, a locked folder counts 1 alone, 1 with a link beside it and 1 when given twice as a root. The mixed set now gives 4, the right number, with unattributed 2, foreign id 1 and unreadable lines 4 as before.
- 8: re-tested — the eleven types that must not appear are again all grouped, with output identical to d55fa25. No marker word or path was found, the logs' digest was unchanged, and the audit hook recorded no write, network or process event. The lines added to the repository hold no private text.

The three findings at d55fa25 are closed: 1 and 3 by the fix, 2 by stating it in
the program's description.

Finding at 0f82ae2, a nit:

1. When two injected texts arrive in a row while a tool is running, the time between them is left out of the main-agent time, because only the record right before is looked at. The program's description states that rule. In the container sample this happened 3 times, 18.7 seconds in all.

## Re-run on 2026-12-30, at a562259

A new clean clone. The fix keeps work open across injected text until the turn
finishes or a user message, an interruption or a compaction summary arrives, and
rewords `measurement.md`. The change's own test file gave `46 passed`.

- 1: re-tested — set H gave the same bytes as before. The session with waits after a compaction summary, an interruption and a finished turn gave 58.0 minutes again. One and two injected texts during a running tool both gave 24.0, the right value. A new session gave 78.0, the hand-worked total: it adds three injected texts and a background-task notification during one tool, two more after its result, and two injected texts after an interruption, which stay left out. Not tried: waiting on a permission prompt. The program's description says that the logs do not mark it and that it counts as work.
- 2: carried over — the fix does not touch reading token counts or choosing the change; the unchanged set H output covers both parts again.
- 3: re-tested — all five folder layouts, direct and linked, gave byte-identical output, and so did a repeat run of the new session.
- 4: re-tested — all before/after cases gave output identical to 0f82ae2. The tables in `measurement.md` are unchanged. Its new sentence says that the known changes are the intent files in the checkout. Confirmed on set H: with only one of its two intent files present, the second change left the tables and the unknown-id line went from 2 (777 tokens) to 3 (888).
- 5: re-tested — part of the same cases, identical to 0f82ae2.
- 6: re-tested — the ranking of the row 8 set is identical to 0f82ae2.
- 7: re-tested — with file permissions enforced: unattributed 2, foreign id 1, unreadable lines 4, unopenable logs or folders 4, all correct.
- 8: re-tested — the eleven types that must not appear are all grouped. No marker word or path was found, the logs' digest was unchanged, and the audit hook recorded no write, network or process event. The lines added to the repository hold no private text.

The finding at 0f82ae2 is closed. No new finding.
