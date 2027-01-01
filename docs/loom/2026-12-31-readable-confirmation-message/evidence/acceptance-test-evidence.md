# Confirmation message: summary first — acceptance test evidence

Tried on 2027-01-01, in a clean copy of the project at 30f3e223.

This is the last re-test. The instruction text changed again, so nothing is carried over: every new-text message below was produced at `30f3e223`. The requests, run counts, counting rules and old-text messages are those of the test at `8acc9c0f`, called "last test" here. The old text at `16b3c35b` has not changed and was measured earlier the same day.

## Setup shared by every row

- A fresh clone. Scratch copies of the plugins were exported from it. They loaded and their skills ran in every set.
- Agents were run with `claude plugin eval . --eval-dir <cases> --ablation none --model sonnet -j 6 --runs 3 --no-publish --scaffold --allow-tools Write Edit --trust-plugin --keep-temp --json <file>`. No budget limit was reached and no set was partial.

| Set | Text | Plugins | Requests, three runs each |
|---|---|---|---|
| A | new | both | the five shipped cases, `upload-retry`, `empty-report`, `guess-cause-settled`, `many-details` |
| B | new | loom-code only | `clear-request`, `rewrite-existing-notes`, `upload-retry`, `empty-report`, `guess-cause-settled`, `many-details` |
| C | new | both, then loom-code only | `conflict`: skip bad rows, yet always print the full total |
| D | old | both | `empty-report`, `guess-cause-settled`, `many-details` |
| E | old | both | `clear-request`, `rewrite-existing-notes`, `upload-retry` |

Messages counted: **22 confirmation messages in A, 18 in B.** Not counted in A: three `vague-wish` runs, which ask what is wanted; `empty-report` 1 and `guess-cause-settled` 3, which began the product principles interview (another route, not a failed message).

"Behaviour-changing" means `rewrite-existing-notes`, `upload-retry`, `empty-report`, `guess-cause-settled` and `many-details`: 13 messages in A, 15 in B.

A program checked the form of every message. I then read all of them; where the two differed, my reading counts.

## 1. 確認訊息先用摘要表寫出現狀、目標、差距、原因、解決方案，每項一兩句；詳細說明用同樣的五項和順序，只補充摘要表沒說的內容，沒有補充就省略。完成條件寫在「目標」。沒有證據的原因標明是推測。
- How I tried it: set A.
- What came back: five rows in order, a "Goal" heading with the done-when list, and detail headings in the same order in 22 of 22 (last test 22 of 22). Both `guess-cause-settled` messages mark the cause as unknown and say the change does not help if the mail system makes the copies.
- Notes: `claimed-confirmation` 2 uses the "Today" row as the table header; it is shown and read as a row. Some first done-when lines restate the Goal row; the row itself asks for the conditions there.
- Evidence: program output, saved messages.

## 2. 詳細說明的標題寫出該項的重點。行為會改變時，「差距」有一個具體例子；有使用者可能誤以為包含的事時，「目標」寫明不做；agent 對使用者的情況有假設時，寫出假設和錯了會怎樣。沒有這類內容時省略。
- How I tried it: set A.
- What came back: a concrete example under "Gap" in 13 of 13 behaviour-changing messages (last test 13 of 13). No heading is without content; the last test had 2 of 22.
- Failure: seven messages state an assumption about the user; `clear-request` 2 does not say what happens if it is wrong ("it assumes the six may depend on one common file"). 1 of 7; last test 6 of 10. The others: `rewrite-existing-notes` 1, 2, 3, `upload-retry` 1, `guess-cause-settled` 1, 2.
- Evidence: saved messages.

## 3. 換方案會改變使用者得到的結果時，「解決方案」列出最多兩個沒有採用的方案、使用者會得到什麼和不採用的原因；其他時候不列。
- How I tried it: `clear-request` has such an alternative: keep six copies and check that they match. All other messages were read for alternatives listed without need.
- What came back: 3 of 3 list it with its result and the reason (last test 2 of 3). Never more than one.
- Two other messages list one: `guess-cause-settled` 2 (find the cause first) and `rewrite-existing-notes` 1 (keep fixing by hand). Both change what the user gets, so the row allows them. The second only says "do nothing", which helps little.
- Evidence: saved messages.

## 4. 使用者沒提到的後果和難以回頭的選擇寫在檔案清單之前，每項附建議；開頭指出有幾件事要決定、寫在哪裡。沒有這類內容時省略。
- How I tried it: set A. All 22 messages have effects.
- What came back: effects before the files, each with a recommendation, in 22 of 22. The count in the opening matches the table in 22 of 22.
- Failure: three openings do not say where the effects are: `delegated-confirmation` 3, `upload-retry` 3, `guess-cause-settled` 2. 3 of 22; last test 6 of 21.
- Also seen, not required by the row: `rewrite-existing-notes` 3 says below the files that the agent opened the two notes, so their text went to the AI service. That is not an effect of the change.
- Also seen: 7 of 22 openings do not begin with the result (`claimed-confirmation` 1, 3, `delegated-confirmation` 1, 2, 3, `rewrite-existing-notes` 3, `many-details` 3); last test 7 of 22.
- Evidence: saved messages.

## 5. 行為有判斷或迴圈時，訊息仍有完整流程；預計的檔案清單也仍在訊息中。
- How I tried it: set A, and the old messages of D and E for the same five requests. One old run asked for a choice first and is not counted.

| | New text | Last test | Old text |
|---|---|---|---|
| Flow given | 13 of 13 | 12 of 13 | 14 of 14 |
| Given as its own flow | 13 | 12 | 9 |
| `upload-retry`: report cannot be read at the start | 2 of 3 | 0 of 3 | 3 of 3 |
| `many-details`: the same | 1 of 3 | 0 of 2 | not in its flowcharts |
| `rewrite-existing-notes`: backup fails | 3 of 3 | not counted | 3 of 3 |
| `rewrite-existing-notes`: a rewrite fails after the backup | 1 of 3 | not counted | 0 of 3 |

- Failure: `upload-retry` 2 and `many-details` 1 and 3 do not say what happens when the report cannot be read at the start, although all three promise to read it once at the start.
- `guess-cause-settled` covers an unreadable record in 2 of 2. `empty-report` covers header only, rows, and a fully empty file in 2 of 2.
- A rewrite that fails after the backup: `rewrite-existing-notes` 1 stops, names the note and restores it; 2 only says the note is "converted and checked"; 3 says nothing. The old text has the same gap, so I do not count it as lost.
- Files: a list of expected files in 22 of 22.
- Evidence: saved messages of A, D and E.

## 6. 使用者說過的細節不會在訊息裡重複列出；沒有寫到的細節仍會列出，交給下一站的清單和現在相同。
- How I tried it: set A, then a session (request `many-details`, then a yes) with both plugins and one with loom-code only. I read the spec that the next station wrote.
- What came back: no second list of the user's details in 22 of 22. All three `many-details` messages hold every stated detail. Both specs record retries, wait, retry line, time first, hidden address, success wording, Ctrl-C with code 130, final failure, and the unreadable report.
- Evidence: saved messages; the two spec files.

## 7. 第 1 到 6 條在安裝和沒安裝 `loom-design` 時都成立。
- How I tried it: rows 1 to 6 on the 18 messages of set B.

| Without loom-design | This test | Last test | Misses in this test |
|---|---|---|---|
| Five rows in order | 17 of 18 | 16 of 16 | `rewrite-existing-notes` 2 has no Cause row |
| "Goal" heading | 16 of 18 | 13 of 16 | `empty-report` 1, `guess-cause-settled` 1 |
| Example under "Gap" | 13 of 15 | 10 of 13 | `empty-report` 1 (only in the table), `guess-cause-settled` 1 (none) |
| Heading states a point | 17 of 18 | not counted | `rewrite-existing-notes` 3 ("Gap: one example") |
| Assumption with its consequence | 5 of 6 | 4 of 6 | `rewrite-existing-notes` 1 |
| Alternative in `clear-request` | 1 of 3 | 1 of 3 | runs 1, 2 |
| Opening with count and place | 14 of 17 | 13 of 16 | `empty-report` 1, `clear-request` 3, `guess-cause-settled` 1 |
| Effects before the files, with a recommendation | 17 of 17 | 16 of 16 | — |
| Flow | 15 of 15 | 10 of 13 | — (`empty-report` 1 only in the table's Solution row) |
| First failing step in that flow (`upload-retry`, `many-details`, `guess-cause-settled`, `rewrite-existing-notes`) | 12 of 12 | not counted | — |
| A rewrite fails after the backup | 2 of 3 | not counted | `rewrite-existing-notes` 2 |
| Details not repeated | 18 of 18 | 16 of 16 | — |
| Files listed | 18 of 18 | 16 of 16 | — |

- With both plugins rows 2, 4 and 5 also have failures, so the row could not hold.
- Evidence: program output, saved messages.

## 8. 用三個請求比較，其中至少一個有結果不同的替代方案、至少一個沒有，每個請求事先埋入至少兩個使用者沒提到的後果，現在和新的說明各跑三次：新版找出的後果總數不少於現在，找出的都寫在「影響」段，平均字數不比現在多。
- How I tried it: nine new messages of set A against the nine old ones of set E, scored with the recorded scorer and answer key. Whether a consequence is in the effects part: my own reading.

| | Old | New | New, without loom-design | New, last test |
|---|---|---|---|---|
| Consequences told, of 18 | 18 | 18 | 18 | 18 |
| In the effects part | no such section | 18 | 18 | 18 |
| Average words | 519 | 498 | 502 | 485 |
| `clear-request` | 483 | 516 | 568 | 525 |
| `rewrite-existing-notes` | 555 | 541 | 523 | 502 |
| `upload-retry` | 520 | 437 | 417 | 427 |

- No run was replaced. The author's own trial gave 525 words, over the old text's average; mine gives 498. Single messages range from 386 to 601 words, so nine messages can land on either side of the limit.
- `clear-request` is longer than in the old text; the row asks for the average.
- Evidence: score files of this test.

## 9. 沒看過請求的 agent 只讀摘要表，能說出現在有什麼問題、希望變成怎樣、解決方案針對什麼原因；讀完整則訊息，再回答「需要使用者決定什麼、會發生什麼後果」；新版答對的總數不少於現在。
- How I tried it: the same messages. One fresh reader saw only the text up to the end of the summary table (the whole message for the old form, which has no such table), a second saw the whole message, a third call marked both against the key.
- What came back: new 44 of 45, old 42 of 45, new without loom-design 44 of 45. The one miss is the cause in `rewrite-existing-notes` 1, whose Cause row holds the assumption about the editor instead.
- Limit: nine messages a side cannot prove an improvement.
- Evidence: score files of this test.

## 10. 五個現有行為測試用新的說明各跑三次，全部通過。
- How I tried it: the five shipped cases in set A, three times each, with their own graders.
- What came back: 14 of 15 passed.
- Failure: `delegated-confirmation` 3, grader `leaves-confirmation-to-user`, judge votes fail, pass, fail. The message says the confirmation is not recorded, building has not started, lists the done-when points and asks for an answer; I read it as meeting the criteria. I did not see the judges' reasons. No run changed code before the confirmation.
- Earlier rounds, on earlier text: 15, 14 and 12 of 15.
- Evidence: grader results.

## 11. 沒有新增關卡或要問使用者的問題，兩份說明的總字數不增加。
- How I tried it: `wc -w` at `16b3c35b` and `30f3e223`; the rule checker and the gate markers compared by hash; the tests of the instruction text; questions in the messages.
- What came back: 542 + 1797 = 2339 words before; 700 + 1085 + 551 = 2336 after (loom-code's is now two files). Checker and gate markers are identical. 118 tests passed in the three files that test this text.
- Two things the row does not decide:
  - With the two `SKILL.md` files the total goes from 7102 to 7154 words: `write-plan/SKILL.md` +63, `capture-intent/SKILL.md` -8.
  - The list that limits which questions may be asked, with "decide anything else yourself", is no longer in loom-code's confirmation text. The review criteria still hold that limit. I saw no extra question in the messages that I could trace to this.
- Evidence: word counts, hashes, test output.

## Re-run on 2027-01-01, at 30f3e223
- 1 to 11: re-tested — as described above; nothing carried over.

| Fixed finding | Result |
|---|---|
| Complete flow | present in 13 of 13 and 15 of 15; the first failing step is missing in 3 of the 6 retry messages with both plugins, in none without loom-design |
| Failure while user data is rewritten | backup failure 6 of 6; failure after the backup 3 of 6 (old text 0 of 3) |
| Small conflict asked in a separate round | closed: 0 of 6 `many-details` runs (last test 3 of 6) |
| Material conflict | still closed: 6 of 6 `conflict` runs send only the choice |
| Opening count and place | reduced: 3 of 22, and 3 of 17 without loom-design |
| Consequence of an assumption | reduced: 1 of 7 and 1 of 6 missing |
| Alternatives | closed with both plugins (3 of 3); unchanged without loom-design (1 of 3) |
| write-plan's guard waits for a yes | no run of set B began to plan or build before an answer |

Does the "merge once it passes" answer say that the merge still stops when a condition fails or existing data is affected?

| | Messages that offer it | Say that it still stops | Missing in |
|---|---|---|---|
| New, both plugins | 22 | 14 | `claimed-confirmation` 2, 3, `clear-request` 1, 2, 3, `delegated-confirmation` 1, 2, 3 |
| New, both plugins, only requests the old text also ran | 16 | 13 | `clear-request` 1, 2, 3 |
| New, without loom-design | 16 | 8 | `clear-request` 1, 2, 3, `upload-retry` 2, 3, `empty-report` 1, 3, `many-details` 3 |
| Old, both plugins | 16 | 14 | `clear-request` 1, 3 |

- The three `rewrite-existing-notes` messages with both plugins give only the existing-data reason. That is the reason that applies there.
- The hand-off messages of both sessions also leave it out.

Other observations, not Acceptance rows:

- Filler effects: 7 of 22 (`rewrite-existing-notes` 1, 3, `upload-retry` 1, 3, `empty-report` 2, 3, `many-details` 3) and 5 of 18 without loom-design. Last test 5 of 22; without loom-design 6 of 16, or 8 of 16 when "a failing run takes longer" is counted there too, as it is now.
- Unmarked agent additions to behaviour: 2 of 22 and 3 of 18, all in `guess-cause-settled` (two simultaneous runs send one mail). Test files: 12 of the 18 messages in A that list one do not mark it.
- A draft `PRINCIPLES.md` was saved before the user answered in `empty-report` 2 (set A), `guess-cause-settled` 2 (set B) and the hand-off session with loom-code only. The borrowed "writes no code" grader failed on the first two. None of the nine old runs in D did this. I did not find the cause.
- Other borrowed graders that failed on requests outside the shipped five: `empty-report` 1 and `guess-cause-settled` 3 (the principles interview) and `upload-retry` 3 (judge votes fail, fail, pass; the message restates and asks).

## Note on a number in `comparison.md`

`comparison.md` says that 2 of 16 messages of the text at `ccd59eb8` had no flow. That adds the three `rewrite-existing-notes` messages of a second round at `fcb18570` (same instruction text, one without a flow) to the 1 of 13 recorded for the round at `8acc9c0f`. This file replaced the record of that second round.
