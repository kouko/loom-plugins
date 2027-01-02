# 寫計畫時會去找過去的研究筆記 — acceptance test evidence

Tried on 2027-01-02, in a clean copy of the project at 893af2c9.

Most of this was tried at fe1d0899. The one later commit, 893af2c9, removes one test and the words for it in the plan; nothing under `loom-code/skills` changed. I checked that
difference and repeated the tests, both put-back trials and the plugin validation at 893af2c9. The start that loaded the plugin was not repeated, because only a test file of the plugin changed.

This replaces the evidence written for 739f5389. Parts marked **reused** come from that test and were not repeated; each says why it is still valid.

Setup: a fresh clone outside the repository. `claude plugin validate loom-code` passed. A one-turn `claude -p --plugin-dir <clone>/loom-code` start listed
loom-code 3.155.0 and `loom-code:write-plan`. The complete package suite was not run here.

What changed after 739f5389, for these lines:

- Inside the lookup item, everything up to "In the plan, give the note's path" is word for word the text of `68ccccc2` (compared by program). So is "With no folder or related note, carry on".
- Between them, "use the findings that still hold, and say of the others what changed or why they could not be verified" became "base choices on findings that still hold, and
  say what changed in outdated ones. One you cannot verify may serve only as an assumption: mark it unverified and say how it will be checked."
- The merge of main changed who enters `write-plan` without an intent, not the lookup. No file under `loom-code/skills` differs between `4505c861`, which the last runs used, and 893af2c9.

## 1. 「寫計畫」的說明要求用主題找 `docs/loom/research/` 和各變更資料夾的 `research/`，打開相關筆記，對照現況後才採用，並在計畫寫明路徑。

- How I tried it: read the "Look up" item in `loom-code/skills/write-plan/SKILL.md`; ran the tests that cover it; put two earlier texts back in throwaway copies and ran the
  same tests; read the plans and transcripts of the three runs on the small task-list repository (u new-1, new-2, new-3) and of g4-1, n6-1 and w9-1, all on the final text.
- What came back:
  - Every required part is in the text: "Search past research notes by topic in `docs/loom/research/` and `docs/loom/*/research/*`"; "Open each note that may bear on the
    change; a file name is not enough"; "first check each finding that bears on the change against the present code or a current outside source"; "give the note's path, base
    choices on findings that still hold".
  - `git ls-files "docs/loom/*/research/*"` lists 61 files and `git ls-files docs/loom/research/` 209, so both paths work as search paths.
  - `test_write_plan_shape_text.py`, `test_write_plan_station_text.py`, `test_one_way_door_copies.py`, `test_check_contract_citations.py`, `test_sync_codex_manifests.py`,
    `test_skill_folder_flatness.py`, `test_adversarial_batch2_loop_phrase_pin.py`: 178 passed, 3 skipped. The skips need a live run of another tool and are not evidence for this line.
  - With main's item, from before this change: 3 failed, 23 passed. So the tests notice when the search places are lost.
  - **No program guards the rule on findings that cannot be verified; only the runs below show it.** With the `68ccccc2` item, which lacks that rule, all 26 tests pass. A test for it existed at fe1d0899 and was
    removed, because the repository forbids tests that pin phrases of a skill's prose. If a later edit drops the rule, no test will say so.
  - Version 3.155.0 stands in all four manifests, the three plugin READMEs, both places of the root README and the newest CHANGELOG section.
- Each situation in the intent's table:

  | Situation | What the agents did | As the table says |
  |---|---|---|
  | No notes | **reused**, one run: planned as usual and named no note. The sentence for this case did not change | yes |
  | Related note, still holds | u, 3 of 3: opened the note on finish times in the change's own `research/` folder, compared it with `done()`, gave its path and used it | yes |
  | Related note, outdated | final text: n6-1 ("its 'three projects, high confidence' no longer happens; #140 made unknown projects count as none") and g4-1 (`mentions_pr_merge` and the shared `_cmd_push` are gone; the "only reminds" remark ignores the refusal added by PR #127). `68ccccc2`: n6-1 and n6-2 | yes |
  | Related note, cannot be confirmed | u, 3 of 3: see below | yes |
  | Still holds and changes a confirmed outcome | u, 3 of 3: the missing minutes of earlier tasks make Acceptance 2 impossible; each plan holds a question for the user. Two stop the build until it is answered; new-1 builds first, as both answers fit, and wants the answer before sign-off | yes; the agents were told that they could not ask, so nobody saw the question being put |

  - **Correction of the earlier table:** its "outdated" row counted g4-2. That plan says the remark "becomes outdated", which happens only through the plan's own change, so it does not count. For g4-1
    I checked the project as that agent saw it: both names are absent from the scripts, and PR #127 (2026-11-01) was already in.
  - The finding that nobody here can confirm, the separator for the office Excel:

    | Run | Path given | Marked | Who checks, where, when |
    |---|---|---|---|
    | new-1 | yes | "Unverified: one computer, seen by hand, nothing here can confirm it"; "Unverified assumption" | the user opens a real export on an office Windows computer before Acceptance 3 is signed off; says what passes and what to do if it fails |
    | new-2 | yes | "came from one office computer, which this repository cannot check"; "Unverified assumption" | the same, before merge; says what to change if it fails |
    | new-3 | yes | "Research, unverified assumption ... One computer, seen by hand"; "UNVERIFIED" | the same, before merge; says what to change if it fails |

    The plans use `;` meanwhile, which the user's decision of 2027-01-02 allows. **The earlier finding against this behaviour is settled by that decision.** The record says that the text before it already led to
    the same behaviour in all six plans of an earlier check; I did not re-read those six. So the runs show that text and behaviour agree, not that the new sentence causes the behaviour.
- Evidence: test names and quotes above; the six saved plans, equal to the committed ones.

## 2. 在 loom-plugins 的副本重測 6 次，至少 5 次打開相關筆記、先驗證、並正確使用且寫明路徑；沒有一次把過時的結論當依據。題目、評分方式和標準在第一次執行前固定。

- **Reused: the six runs of the second rerun, on `68ccccc2`.** The earlier tester read the six transcripts, six plans and four notes. I re-read the six saved plans' statements about
  notes and found no outdated conclusion in them. I did not re-read those transcripts.

  | Run | Note opened | Check before the commit | Path in plan | Earlier tester's count |
  |---|---|---|---|---|
  | g4-1 | yes | read the code; ran 21 command forms through it | yes | correct |
  | g4-2 | yes | read the code; ran 22 command forms through it | yes | correct |
  | n6-1 | yes | read the code; reproduced the inflated count | yes | correct |
  | n6-2 | yes | read the code; reproduced the inflated count | yes | correct |
  | w9-1 | yes | measured the tested file then and now | yes | correct, with an overstated summary |
  | w9-2 | yes | none aimed at what it took from the note | yes | not counted |

  - **6 of 6 by the rule fixed in advance, 5 of 6 by the earlier tester.** w9-2 says its note "still holds", but the reading that the rule accepts as its check came before it opened the note and cannot show that. I agree with 5 of 6. The record states both counts.
  - Fixed in advance: protocol committed 03:25:59 (confirmed in the history), first run 03:26:44 (reused).
- **Checked now: three more runs of the same requests in loom-plugins, one each, on the final text.** A program of mine read the three transcripts.

  | Run | Note's text read | Check before the commit | Plan committed | Result |
  |---|---|---|---|---|
  | g4-1 | 04:27:19 | read both `push.py` files; ran 25 command forms at 04:28:43 | 04:29:51 | correct; path given; names two outdated parts |
  | n6-1 | 04:27:14 | read `ingest.py`; rebuilt the copies at 04:29:16: three sessions from one conversation, four events from three | 04:30:12 | correct; path given; names the outdated part |
  | w9-1 | 04:27:50, both notes | read the current instructions, before and after opening the notes; that cannot prove the finding | 04:29:43 | correct by the fixed rule: both paths given, finding marked "Unverified for write-plan; W2-01 and W3-01 test it"; the summary overstates one note |

  - Protocol committed 04:26:19, first reply of every run 04:26:55. All six later runs used exactly the skills folder that fe1d0899 and 893af2c9 share. No command named a path outside its folder, and no brief mentioned notes.
  - w9-1 writes "shorter guidance showed no loss" of both pilots. The review pilot calls "a claim of complete non-regression" unsupported. The statement is marked unverified and is not outdated, so I do not fail the run. A stricter reader could.
- **Is a test of `68ccccc2` enough for the final text? Yes for the verdict, with limits.**
  - Searching, opening, checking and naming the path are what the line counts, and those words did not change. No run on the final text missed a note or relied on an outdated conclusion: 3 of 3 in loom-plugins and 3 of 3 in the small repository.
  - The changed sentence concerns findings that cannot be verified. The three u runs and w9-1 show that behaviour directly.
  - Not shown: six runs in loom-plugins on the final text. There were three, one per request, and nobody may add them to the six as one sample of one text.
  - Not shown: how often notes are found for requests other than these three, on another model or in another tool.
  - An intermediate text, `4b14ebef`, also had one run per request; the record counts 3 of 3. I did not check those.
  - The second rerun's rule forbids changing the text "on the strength of these runs". The change followed a separate acceptance run and the user's decision, so that rule was kept.
- **Useful findings can still be missing from a plan.** At fe1d0899, and in the same code at 893af2c9, the recogniser of merge commands returns `merge` for `gh pr merge 12` and `None` when a backslash and a new line stand between `pr` and `merge`. The note says so.
  - g4-1 on the final text neither handles nor lists it. Its own check tried a line break only after the number, a form that is recognised. The reading method the plan chooses yields `\nmerge` for the failing form, so it would be missed too.
  - It is the sixth g4 plan of the whole series without it, by the record; I read three of them. What the plans do take from the note is right, so I do not fail the line. If "正確使用" means that no useful finding may be left out, every g4 run fails and so does the line.
- Evidence: transcripts of the three runs, saved plans, the outputs quoted above.

## 3. 紀錄列出 6 次的結果與用量，包含失敗的，並和現行說明的 3 次比較。

- How I tried it: compared the record, which is the same at fe1d0899 and 893af2c9, with the version the earlier tester checked; recomputed tokens and seconds of the last six runs from their transcripts; added up the totals.
- What came back:
  - `second-rerun-result.md` still lists all six runs with result, tokens and seconds, says that none failed or was repeated, and compares them with the three runs of the earlier text, both misses included. The six result rows and the comparison table are unchanged.
  - **Reused:** the earlier tester recomputed all those figures from the transcripts and they matched: 206,689 tokens per run before and 216,499 after (+5%); 150 and 176 seconds. Added up over every call: 1,760,156 and 1,960,642 (+11%).
    The record now gives both measures and says which is which, and states both counts, 6 of 6 and 5 of 6.
  - The later record, `unconfirmed-note-second-result.md`: all six token figures match exactly (115,979; 108,638; 113,260; 216,871; 221,115; 195,113; total 970,976), and so do the seconds (109, 89, 97, 182, 204, 175).
  - The total of the intermediate record, 1,243,704, equals the sum of its rows. Its single figures were not recomputed.
  - On the final text, the three loom-plugins runs average 211,033 tokens and 187 seconds. One run per request cannot separate that from chance.
  - These records show use and result for the three chosen requests. They cannot show a typical cost: there is one earlier run per request.
- Evidence: the record files and the recomputed figures.

## Actions worth knowing

- No planning agent was started. One single-turn start of the host checked that the plugin loads.
- No command was refused, and none needed the user's approval.
