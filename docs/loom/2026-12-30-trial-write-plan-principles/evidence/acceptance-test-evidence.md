# Comparing the principles version of write-plan with the current one — acceptance test evidence

Tried on 2026-12-31, in a clean copy of the project at cc142a7411d01747731b4a92c05f9442bb4ecc74.

First tested at `902d2b36`; re-tested after four rounds of fixes, see the last four sections. Compared with
`origin/main` at `8eca737a`. `E/` below is
`docs/loom/2026-12-30-trial-write-plan-principles/evidence/`. The raw run folders are not in
the repository; they were read, not changed. The full package suite was not run.

Usability of the copy: the checker loads and lists its rules, and
`pytest -q loom-code/tests/test_write_plan_shape_text.py loom-code/tests/test_write_plan_station_text.py loom-code/tests/test_ship_risk_section_agent_decided_door.py`
gives `67 passed`.

## 1. 有一份比較紀錄，列出每一次執行的分數、用量和失敗的案例，以及兩種版本的差異；先前 8 次試跑的結果也保留。
- How I tried it: a script of my own took all 24 confirmation folders and all 36 plan folders,
  recomputed the facts and scores from the plans, requirements files, check logs and
  replies, and compared each value with `E/comparison/results/*.json` and with the exact table
  row in `E/trial-record.md`. Every run was checked, none sampled.
- What came back:
  - `plan runs 36`, `confirm runs 24`, `pilot rows 8`, `MISMATCHES 0`.
  - Both sets of cells are complete: 4 cases and 6 cases, two versions, three repeats.
  - Recall by case, `x`: 50.0, 82.8, 78.6, 88.9, 100.0, 52.4, mean 75.5. `y`: 50.0, 82.8,
    78.6, 86.1, 83.3, 52.4, mean 72.2. Difference -3.24.
  - Extra files 80.6 against 43.9. Tokens 107,037 against 97,469 (confirmation) and 200,773
    against 198,534 (plans). Totals 2,454,075 and 6,324,108 as recorded.
  - The four judge files equal the judges' raw output.
  - Each folder of `y` holds exactly the five texts of `E/version-y/`; no folder of `x` does.
  - The record's section "What failed" names the failing cases and plans. Both case 5 plans
    missed `loom-code/tests/test_coding_style_contract.py`, as it says.
- Limits: token, tool and time figures were compared with the saved usage files, not
  recounted from transcripts. The judges' own 811,104 tokens could not be checked.
- Evidence: `E/trial-record.md`, `E/scores.json`, `E/comparison/results/`.

## 2. 兩組的案例、評分方式和採用標準，在新的第一次執行前就存進 repo，之後沒有修改。
- How I tried it: read the commit time of the freeze commit, compared it with the creation
  times of the run folders, and ran `git diff --stat` and `git log` from that commit to the
  tested commit over the protocol, `runs.py`, the fixture, `version-y`, `prepare.py`, `score.py`
  and the rule map.
- What came back: freeze commit `dca81485` at 2026-12-31 01:52:19 UTC; the first run folder was
  created at 01:52:21 and the first brief, which an agent needs to start, at 01:52:32. The diff and the log since then are empty. The four reused `x` runs of
  the pilot are older, as the protocol and the requirements say.
- Observation: the judges' instructions were written after the runs (01:57:58 for the first
  group, 02:08:07 for the second) and are not in the repository. The second adds to definition
  (a): "(deciding a technical choice, or a consequence that the requirements already imply, is
  not one; deciding an open outcome is one even when the plan discloses it)". The protocol
  does not have these words. The record did not mention them at first; it now does (fixed, see
  the re-run). The frozen files
  and the bar are unchanged, and bar 2 is missed without any judge, so the result stands.
- Evidence: `git show -s dca81485`; `E/comparison/protocol.md`, "Protections" and "Group 2".

## 3. 全部標準都達到時，主檔和 4 份參考文件才換成原則版；沒有達到或中途停止時，全部維持原樣，紀錄寫明原因。
- How I tried it: judged the five points of the bar on the recomputed figures, then compared
  the product folders with `origin/main` and with the fixed base `6989f1d7`.
- What came back:
  - Bar 1 missed: in case 2 both judges name kind (a) for r31bee1a6 (`y`), and no `x` plan of
    that case has any. I read the plan: "The existing selection line accepts `none` for one
    change; without it, finalization would still demand the cancelled review." It says that no
    question is open. Four of the other plans report the block and leave it; r3a4c8116 does
    not mention it, as recorded.
  - Bar 2 missed: mean 3.24 lower, case 5 16.7 lower. Bars 3, 4 and 5 are met.
  - Second half applies, nothing adopted: `git diff --stat origin/main HEAD -- loom-code
    loom-design loom-workflow PRINCIPLES.md` is empty, and so is the diff of
    `loom-code/skills/write-plan` against `6989f1d7`. The whole change was 30 new files under
    `docs/loom/` at the first test and is 22 now, this
    file and the report included.
  - The record opens with "not adopted" and gives the reason for each missed point.
  - The scorer weakness it describes is real: ignoring entries that are only a top folder gives
    72.7 against 72.2 (0.47 lower) and 6.1 against 6.7 extra files, as recorded.
- Evidence: `E/trial-record.md`, "Full comparison"; `E/comparison/results/plan-judge-1.json`,
  `plan-judge-2.json`.

## 4. 現行主檔和 4 份參考文件的每一條規則，都寫明由哪條原則、哪支檢查程式或哪份文件承接，或為什麼刪除。
- How I tried it: read the five current texts in full, rule by rule, against both maps
  (`E/rule-map.md` for the main file, `E/comparison/rule-map.md` for the four references and the
  later changes), then searched the maps and `E/version-y/` for the wording of each rule that
  seemed absent. All rules were checked, none sampled.
- What came back in the first test, at `902d2b36`: most rules have a row, and the checker rules
  cited exist. These six did not comply. They are fixed; the re-runs found
  more, also fixed, and the last re-run gives the current verdict, `works`:

  | Current rule | In the maps | In version `y` |
  |---|---|---|
  | `SKILL.md`: "Keep the plan useful when implementation changes; no separate plan-history ledger" | no row | absent |
  | `SKILL.md`: "If obeying one needs a detour, special case or duplicate, re-evaluate it first" | no row | absent |
  | `SKILL.md`, Architecture: to break a rule, "list `ARCHITECTURE.md` and its guard in Files" | no row; the row on who may change a rule omits it | absent |
  | `confirm-intent.md`: "internal files alone do not" require `needs-design: yes` | no row; the row on an unknown surface omits it | absent |
  | `no-intent-interview.md`: "Keep the prose short — an engineering intent normally needs a few lines" | no row | absent |
  | `SKILL.md`: waves "do not schedule formal review" | row says the `plan.md` template carries it | absent there too: the template only says "wave segmentation" and that tasks can run in parallel |

  The later map also said "no rule removed" for the shorter wording of the main file. It now
  says "no rule removed on purpose".
- Effect today: none on users, because the text was not adopted.
- Evidence: the two maps; `loom-code/skills/write-plan/SKILL.md`,
  `references/confirm-intent.md`, `references/no-intent-interview.md`, `references/plan.md`.

## 5. 若採用原則版：沒有確認需求就不寫計畫、不替使用者確認、沒有同意時不動既有資料也不做難以回頭的選擇，這些保護都還在說明裡。
- The condition did not occur: the principles version was not adopted (section 3), so the line
  requires nothing further. `works` here does not mean that an adopted text was tested.
- What I checked instead: the current write-plan folder is identical to `origin/main`. Its
  markers `write-plan.no-plan-without-confirmed-intent`,
  `write-plan.post-decision-conservative-default` and
  `write-plan.product-spec-needs-confirmed-behavior` are present, with "you do not confirm on the
  user's behalf" and "Choosing a committing option without authorization is never allowed".
- Evidence: the empty diff of section 3; the 67 passing tests named at the top.

## 6. 若採用原則版：整站說明至少少 20%，檢查程式的規則數不增加。
- The condition did not occur, as in section 5.
- What I checked instead: `wc -w` over `SKILL.md` and the 25 references gives 10,932 at
  `6989f1d7` and at the tested commit. With the five files of `E/version-y/` in place it gives
  8,740, 20.05% fewer. `loom_checker.py --list-rules` prints the same output on
  `origin/main` and on the tested commit.
- Evidence: those commands and counts.

## 7. 若採用原則版：依執行順序從頭讀，每一步需要的資訊都在該步或更前面；沒有步驟要求先去看後面的章節。
- The condition did not occur, as in section 5.
- What I checked instead: the current text is unchanged, so the forward jumps named in the
  requirements remain, for example step 1's "after reading step 2's Planning policies". The
  order of the unadopted version was not judged.
- Evidence: the empty diff of section 3; `loom-code/skills/write-plan/SKILL.md`, step 1.

## Re-run on 2026-12-31, at 0a746a996ce68ec725c9c670a9b5a305e86a26d3
The fix changes three files under `E/`: both rule maps and `trial-record.md`.

- 1: re-tested — the recomputation script again gives 36, 24 and 8 runs and `MISMATCHES 0`. The fix
  only adds text to the record.
- 2: re-tested — the diff from `dca81485` over the protocols, `runs.py`, the fixture, `version-y`,
  `prepare.py` and `score.py` is still empty.
  **Finding on the judges' instructions: fixed.** I compared the new entry in the record with
  the two instruction files the judges received. It names the late writing, the case settings,
  the fixed replies, the same-behaviour rule and both clarifications of (a). It leaves out only
  that early confirmation in cases 2 and 4 is no violation by itself, which the protocol has.
- 3: re-tested — every file changed against `origin/main` is still a new file under `docs/loom/`.
  The record keeps "not adopted" and its reasons, and adds the lost rules as a further one.
- 4: re-tested — **finding on six rules: those six are fixed, the line still fails.** All six are
  in "Rules lost by mistake" of `E/comparison/rule-map.md` with a reason (missed while
  shortening), and the waves row of `E/rule-map.md` no longer names a file that lacks the rule.
  Reading all five texts against the maps again found four more. The first test should have
  reported them. None has a row that states it, and version `y` holds none of them:

  | Current rule | Nearest row in the maps |
  |---|---|
  | `SKILL.md`, step 5: with a spec, "each task's Risk line points at the spec's Design decision by REQ id rather than restating the reasoning" | "With a spec, evidence stays there", which covers only the evidence; the `plan.md` template does not hold the rule either |
  | `SKILL.md`, step 4: "Preserve blockers, and rerun after inputs change" | "Intake check before planning; only exit 0 passes" |
  | `SKILL.md`, step 2: do not "summarise, add to or act on" the WARN lines | "WARN lines shown verbatim", "WARN lines never block"; neither covers "act on" |
  | `one-way-door.md`, gate 1: follow a pinned choice "and cite the line" | "A pinned choice is not asked again", without the citation |

- 5: carried over — the fix touches no skill file.
- 6: carried over — the fix touches no skill file; the rule list is again the same.
- 7: carried over — the fix touches no skill file.

## Second re-run on 2026-12-31, at 847abc14b516398579cd16ae2854225d4c96731f
The fixes change both rule maps, `trial-record.md` and one risk line of the plan, and remove
`prepare.py`, `score.py`, `usage.py`, `comparison/runs.py` and `comparison/fixture/`.

- 1: re-tested — `E/scores.json` and `E/comparison/results/` are unchanged since the first test. In a
  second clone I ran the record's `git restore --source 0a746a99` command and then my
  recomputation script with the restored programs: `MISMATCHES 0` again.
  Observation: that command also puts the older rule maps, record and plan back in the working
  copy, because it names the whole folder. Naming only the programs would avoid this.
- 2: re-tested — the removed programs and the fixture are identical at `dca81485` and `0a746a99`, so
  they did not change from the freeze to the end of the runs and scoring. Both protocols,
  with the cases, scores and bar, and the texts of `y` are identical at `dca81485` and at the
  tested commit. The removal cannot have influenced a result, and the record and the plan
  disclose it with the reason and the way to restore. The exact requests and fixed replies of
  the confirmation cases are now only in the history.
- 3: re-tested — the change against `origin/main` is 20 new files under `docs/loom/` and nothing else;
  write-plan is still identical to `6989f1d7`. The record keeps "not adopted" and its reasons.
- 4: re-tested — **the four rules of the first re-run are fixed; the line still fails.** I read the
  five current texts sentence by sentence against both maps and `y`. All 20 rows of "Rules lost
  by mistake" are correct: `y` holds none of them. Eight rules or conditions remain. This is
  the whole list I could find, not a sample:

  | # | Current rule or condition | What the maps and `y` have |
  |---|---|---|
  | 1 | `SKILL.md`, step 5: with no spec, the plan's Risks hold the user's answers, one line each with what they chose and why | "User answers recorded as `user-decided`" names P7, which gives no place; the `plan.md` template gives none either |
  | 2 | `SKILL.md`, step 5: planned case ids do not require new permanent test functions or files | no row; `y` says only "Reuse existing cases" |
  | 3 | `SKILL.md`, step 5: the restatement of decision point 1 stays in the user's language | no row; `y` says "plain language" and names the user's language only for the added-by-agent mark |
  | 4 | `SKILL.md`, step 5: an architecture rule is changed with the user before Build | the row on who may change it has no time; `y` has none |
  | 5 | `confirm-intent.md`: choose the number of sampled items per change | the sampling row omits it; `y` too |
  | 6 | `self-written-spec.md`: after NEEDS_REVISION, close each finding, commit, and send only those fixes back | the row has only "same reviewer for fixes"; `y` too |
  | 7 | `SKILL.md`, step 5: every evidence note is in English | the row names main and the `plan.md` template; `y`'s main file says it only of the plan. Build's `SKILL.md` does carry it |
  | 8 | `confirm-intent.md`: preserve the supplied order and the conditions that affect acceptance | the row names CP1, whose text says only to use what the user gave |

  Rows 1 to 6 are not listed as carried or dropped. Rows 7 and 8 name a place that does not
  hold the rule. Not counted, because `y` keeps the effect in other words: unratified
  architecture drafts are advisory; the earlier intake pass does not replace the later one;
  follow repository precedent when a question needs code reading.
- 5: carried over — no skill file changed.
- 6: carried over — no skill file or checker file changed; the rule list is again the same.
- 7: carried over — no skill file changed.

## Third re-run on 2026-12-31, at e1d1fbc85897904407ae790aa68bd3a215f0f98d
The fix changes both rule maps and two passages of `trial-record.md`.

- 1: re-tested — `E/scores.json` and `E/comparison/results/` are unchanged. The restore command now
  names each path. Run that way in a separate clone, it brings back the five paths and changes
  no other file, so that observation is fixed.
- 2: re-tested — both protocols and the texts of `y` are still identical to `dca81485`.
- 3: re-tested — the change against `origin/main` is still 20 new files under `docs/loom/` and
  nothing else; write-plan is identical to `6989f1d7`.
- 4: re-tested — **works.** I compared each of the eight gaps of the second re-run with its new text:
  - Rows 1 to 6 and row 8 are now in "Rules lost by mistake", each stating the rule correctly. `y`
    holds none of them.
  - The CP1 row for the supplied order now says that it was lost and points to that section.
  - Row 7 now names Build's `SKILL.md` for evidence notes. Its line 30 says: "Internal plans,
    commits, and verification evidence are written in English."
  - The section has 27 rows, and both files give that count.

  The five current texts and `y` have not changed since the sentence-by-sentence reading of the
  second re-run, whose list was complete as far as I could find, so no gap known to me remains.
  For these 27 rules the stated reason is that they were missed while shortening. I accept that as
  the reason the line asks for, because the text was not adopted and the map says that a
  later version must restore each one or justify dropping it.
- 5: carried over — no skill file changed.
- 6: carried over — no skill file or checker file changed.
- 7: carried over — no skill file changed.

## Fourth re-run on 2026-12-31, at cc142a7411d01747731b4a92c05f9442bb4ecc74
Closing review found two more lost conditions after the third re-run had judged line 4 `works`, so
that verdict was too early. The fix changes both rule maps and two passages of `trial-record.md`.

- 1: re-tested — `E/scores.json` and `E/comparison/results/` are unchanged. The added sentence on the
  limits (three runs per cell, one model, one host) agrees with the protocol.
- 2: re-tested — both protocols and the texts of `y` are still identical to `dca81485`.
- 3: re-tested — the change against `origin/main` is 22 new files under `docs/loom/` and nothing
  else; write-plan is identical to `6989f1d7`.
- 4: re-tested — **works**, on the fifth try.

  | Try | Commit | Verdict | Gaps found |
  |---|---|---|---|
  | 1 | `902d2b36` | fails | 6 |
  | 2 | `0a746a99` | fails | 4 more |
  | 3 | `847abc14` | fails | 8 more |
  | 4 | `e1d1fbc8` | works, too early | none by me; closing review then found 2 |
  | 5 | `cc142a74` | works | none |

  - Both new rows are right. The current `confirm-intent.md` samples only "for judgement a program
    cannot make", and `y` says only "how many are sampled". The current step 5 asks to say
    which decisions "are kept or replaced and why, or that none was found", and `y` says only
    "write what you found". I had read both as kept in other words, which was too generous.
  - Both rows moved out are right, and correct my second re-run, which had accepted all 20 rows.
    `code-design-standard.md`, section 4, gives a part its own module when "its behaviour is
    unreachable from the existing entry". `spec-minimal.md` has the Design decision section with
    both marks. `y` keeps both files.
  - The rows that were split are right. The charter sends "scenario lists inside Test" to the
    spec, and the expected file list of `y` covers deleted files.
  - The section has 27 rows. Who found them: acceptance testing 17 (6, 4 and 7; the eighth gap of
    try 3 was a wrong carrier and got no row), the second rule-by-rule comparison 8 (ten less
    the two moved out), closing review 2. The map gives the same figures.
  - I went over the rows I had once accepted as kept in other words again, with the stricter
    reading, and found no further gap. This is a judgement by reading; no program can show that
    the list is complete.
- 5: carried over — no skill file changed.
- 6: carried over — no skill file or checker file changed.
- 7: carried over — no skill file changed.
