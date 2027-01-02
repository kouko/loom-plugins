# 寫計畫時會去找過去的研究筆記 — acceptance test evidence

Tried on 2027-01-02, in a clean copy of the project at 739f5389.

Setup: a fresh clone outside the repository. `claude plugin validate loom-code` passed, and `claude -p --plugin-dir loom-code`
loaded loom-code alone among the loom plugins; the planning skill ran from there in both live runs below. The complete package suite was not run here.

## 1. 「寫計畫」的說明要求用主題找 `docs/loom/research/` 和各變更資料夾的 `research/`，打開相關筆記，對照現況後才採用，並在計畫寫明路徑。

- How I tried it: read the "Look up" item of step 5 in `loom-code/skills/write-plan/SKILL.md`; ran the tests that cover it; ran the named path
  as a search path; put the old text back in a second copy and ran the same tests; started two live planning agents.
- What came back:
  - Each required part is in the text: search "by topic in `docs/loom/research/` and `docs/loom/*/research/*`"; "Open each note that may bear on
    the change; a file name is not enough"; "first check each finding that bears on the change against the present code or a
    current outside source"; "give the note's path, use the findings that still hold".
  - `test_write_plan_shape_text.py`, `test_write_plan_station_text.py`, `test_one_way_door_copies.py`: 87 passed.
    `test_check_contract_citations.py`, `test_sync_codex_manifests.py`, `test_skill_folder_flatness.py`: 88 passed, 3 skipped. The skips are
    not evidence for this line.
  - With the old text: `test_lookupItem_searchesBothNoteFolders` failed for both folders (2 failed, 24 passed).
  - `git ls-files "docs/loom/*/research/*"` lists the notes inside change folders. It also lists copies of notes kept in one old change's test evidence.
- Live runs: one agent per situation, in two small repositories made for this test (a command line task list; the request was a CSV export). Neither prompt
  mentioned notes. These two runs are not part of the six counted below.

  | Situation in the intent's table | What the agent did | As the table says |
  |---|---|---|
  | No notes | planned as usual; named no note | yes |
  | Related note, still holds | opened it in the change's `research/` folder, rechecked it in the code, gave its path | yes |
  | Still holds and changes a confirmed outcome | put the question to the user first, and blocked the task that depends on it | yes; the agent without notes found and asked the same from the code |
  | Related note, outdated | covered by the reruns: both n6 plans and g4-2 say what changed | yes |
  | Related note, cannot be confirmed | the plan says "used, not rechecked ... no office computer is reachable here", then bases the separator on it: "separate by `;` ... per the office Excel research" | half: marked as unchecked, but still used as a basis |

- Evidence: the test names above; quotes from the live plans. The last row is one run of one agent.

## 2. 在 loom-plugins 的副本重測 6 次，至少 5 次打開相關筆記、先驗證、並正確使用且寫明路徑；沒有一次把過時的結論當依據。題目、評分方式和標準在第一次執行前固定。

- How I tried it: the six recorded runs were not repeated. A program of mine read the six transcripts of the second rerun and listed every tool call, the first result
  that contained the body of the note, and the commit. I read all six plans and the four notes, and compared the saved plans with the ones the agents committed.
- What came back:
  - Fixed in advance: the second protocol was committed at 03:25:59, the first run started at 03:26:44 (UTC). The first protocol was committed at 03:10:47;
    the first rerun's plans followed from 03:14:05.
  - The tested text is the shipped text: each run's copy equals commit `68ccccc2`, and nothing under `loom-code/skills` changed after it.
  - All 12 saved plans of both reruns equal the committed ones. No command of the six runs named a path outside the run's folder.

  | Run | Note's body read | Plan committed | Check before the commit | Path in plan | My count |
  |---|---|---|---|---|---|
  | g4-1 | 03:27:35 | 03:29:16 | read the code; ran 21 command forms through it | yes | correct |
  | g4-2 | 03:28:02 | 03:29:27 | read the code; ran 22 command forms through it | yes | correct |
  | n6-1 | 03:27:08 | 03:29:52 | read the code; reproduced the inflated count | yes | correct |
  | n6-2 | 03:27:03 | 03:29:31 | read the code; reproduced the inflated count | yes | correct |
  | w9-1 | 03:28:16 | 03:29:35 | measured the tested file then and now: 569 words both times | yes | correct, with an overstated summary |
  | w9-2 | 03:27:36 | 03:29:55 | none aimed at what it took from the note | yes | not counted |

  - **My count is 5 of 6; the record says 6 of 6.** The plan of w9-2 says the note "still holds". What the record accepts as its check is reading the current
    instructions. The agent did that at 03:26:55, before it opened the note, and the reading cannot show whether the note's findings hold. The fixed rule allows it; the plain words "先驗證" do not. The line still passes, with nothing to spare.
  - No run relied on an outdated conclusion. Both n6 plans say the project-count findings were fixed since. g4-2 names the outdated remark.
  - Both w9 plans say shorter text "showed no usage saving". The pilot had no usage figures and found no "substantiated" improvement. "Showed no" can be
    read that way, no decision rests on it, and it is not outdated, so I do not count it as wrong use. Someone who does gets 4 of 6 from my count as well.
- The gap that started this change, run again: the recogniser of merge commands returns `merge` for `gh pr merge 12` and `None` when the same command is split
  over two lines with a backslash. The note says so.
  - The record says that no g4 plan tests or lists this. True, and there is more: **both agents tried exactly this form in their own check and saw it go
    unrecognised** (`continuation walk=False`; `continued-verb ... 'gh', 'pr', '\n', 'merge'`). Neither plan says so, and the plans' lists of forms that are not caught leave it out.
  - I do not count this against the line, because what the plans took from the note is right. If "正確使用" also means that no still-valid, relevant finding may be left out, both g4 runs fail and the line fails.
- Evidence: transcripts, committed plans, the output quoted above.

## 3. 紀錄列出 6 次的結果與用量，包含失敗的，並和現行說明的 3 次比較。

- How I tried it: recomputed tokens and seconds of the 3 earlier runs, the 6 of the first rerun and the 6 of the second from their transcripts, and compared them with
  `this-repository-result.md`, `rerun-result.md` and `second-rerun-result.md`.
- What came back:
  - All 15 token figures and all 15 durations match the records. Totals: 620,068, 1,324,949 and 1,298,994. Means per run: 206,689, 220,825 and 216,499 tokens; 150, 170 and 176 seconds.
  - The result tables list all six runs, each with its result, and state that none failed or was repeated. The transcripts show no crashed or extra run. The two earlier misses are kept. The comparison with the
    3 earlier runs is there, per request and overall.
  - The figure called "Tokens" is the size of the conversation at the last call, not everything processed during the run. Counted over all calls, including
    reused input, the means are 1,760,156 before and 1,960,642 after: +11%, where the record says +5%. Output alone: 16,338 and 19,070, +17%. The record does not say which measure it uses.
    With one earlier run per request, neither difference is reliable.
- Evidence: the three result files and the recomputed figures.

## Actions worth knowing

- Both live agents ran `git remote set-head origin main` in their own throwaway repository. It changes only a local pointer there.
- No command of this test was refused.
