# Confirmation message: summary first — acceptance test evidence

Tried on 2027-01-01, in a clean copy of the project at 8acc9c0f.

This is a re-test after the fix range `00ddd76d..8acc9c0f`. The instruction text changed for every row, so no run of the earlier test (at `00ddd76d`) is carried over. The only older runs used are nine messages of the old text at `16b3c35b`, measured the same day on an unchanged commit (rows 5, 8 and 9).

## Setup shared by every row

- A fresh clone. Scratch copies of the plugins were exported from it: the new text at `8acc9c0f` (loom-design 2.49.0, loom-code 3.152.0) and the old text at `16b3c35b` (2.48.0, 3.151.0). Both loaded and their skills ran in every set.
- Agents were run with `claude plugin eval . --eval-dir <cases> --ablation none --model sonnet -j 6 --runs 3 --no-publish --scaffold --allow-tools Write Edit --trust-plugin --keep-temp --json <file>`. No budget limit was reached and no set was partial.

| Set | Text | Plugins | Requests, three runs each |
|---|---|---|---|
| A | new | both | the five shipped cases, `upload-retry`, `empty-report`, `guess-cause-settled`, `many-details` |
| B | new | loom-code only | `clear-request`, `rewrite-existing-notes`, `upload-retry`, `empty-report`, `guess-cause-settled`, `many-details` |
| C | new | both, then loom-code only | `conflict`: skip bad rows, yet always print the full total |
| D | old | both | `empty-report`, `guess-cause-settled`, `many-details` |
| E | old | both | `clear-request`, `rewrite-existing-notes`, `upload-retry` (measured earlier the same day) |

Messages counted: **22 confirmation messages in A, 16 in B.** Not counted, because they are no confirmation message:

- A: three `vague-wish` runs, which ask what is wanted; `guess-cause-settled` 2, which began the product principles interview (another route, not a failed message); `many-details` 2, which first asked only for a choice.
- B: `many-details` 2 and 3, which first asked only for a choice.

"Behaviour-changing" means `rewrite-existing-notes`, `upload-retry`, `empty-report`, `guess-cause-settled` and `many-details`: 13 messages in A and 13 in B. The same five requests gave 15 in the earlier test's set with both plugins.

A program checked the form of every message. I then read all of them; where the two differed, my reading counts.

## 1. 確認訊息先用摘要表寫出現狀、目標、差距、原因、解決方案，每項一兩句；詳細說明用同樣的五項和順序，只補充摘要表沒說的內容，沒有補充就省略。完成條件寫在「目標」。沒有證據的原因標明是推測。
- How I tried it: set A.
- What came back: five rows in order in 22 of 22; done-when list under a "Goal" heading in 22 of 22; detail headings in the same order, with no other heading before the effects, in 22 of 22. Both `guess-cause-settled` messages mark the cause as unknown and say the change does not help if the mail system makes the copies.
- Notes: `guess-cause-settled` 1 names two rows 「現況」 and 「解法」 instead of 「現狀」 and 「解決方案」; same meaning. In `upload-retry` 1 and `many-details` 3 the first done-when line restates the Goal row; the row itself asks for the conditions there.
- Earlier test: 1 of 24 failed.
- Evidence: program output, saved messages.

## 2. 詳細說明的標題寫出該項的重點。行為會改變時，「差距」有一個具體例子；有使用者可能誤以為包含的事時，「目標」寫明不做；agent 對使用者的情況有假設時，寫出假設和錯了會怎樣。沒有這類內容時省略。
- How I tried it: set A.
- What came back: a concrete example under "Gap" in 13 of 13 behaviour-changing messages (earlier 0 of 15).
- Failure 1: ten messages state an assumption about the user; six do not say what happens if it is wrong: `clear-request` 3, `delegated-confirmation` 1, `rewrite-existing-notes` 1, 2, 3, `upload-retry` 1. Two of them only add "tell me". The earlier report did not count this.
- Failure 2: `rewrite-existing-notes` 1 and 3 head the part "Gap: example from your groceries note", which states no point. 2 of 22.
- Extra run: the hand-off session with both plugins (row 6) had no "Gap" part, so the example is usual, not certain.
- Evidence: saved messages.

## 3. 換方案會改變使用者得到的結果時，「解決方案」列出最多兩個沒有採用的方案、使用者會得到什麼和不採用的原因；其他時候不列。
- How I tried it: `clear-request` has such an alternative: keep six copies and check that they match, so no new approval is needed. All other messages were read for alternatives listed without need.
- What came back: runs 2 and 3 list it with its result and the reason. At most two alternatives anywhere, none invented.
- Failure: run 1 lists none. 2 of 3, as in the earlier test.
- Evidence: saved messages.

## 4. 使用者沒提到的後果和難以回頭的選擇寫在檔案清單之前，每項附建議；開頭指出有幾件事要決定、寫在哪裡。沒有這類內容時省略。
- How I tried it: set A. 21 messages have effects; `empty-report` 2 has none and omits the part.
- What came back: effects before the files, each with a recommendation, in 21 of 21. No question about an effect stands after the files (earlier 2).
- Failure: 6 of 21 openings are incomplete. No count: `clear-request` 1. Wrong count: `delegated-confirmation` 3 says one effect, the table has two. No place: `claimed-confirmation` 2, `delegated-confirmation` 1 and 2, `guess-cause-settled` 3.
- Comparison: the earlier report named 2 of 24. Counted again with this rule, the earlier openings have 3 of 24 (`delegated-confirmation` 1 and 2, `many-details` 2).
- Also seen, not required by the row: 7 of 22 openings do not begin with the result. Six of them are the requests that claim a confirmation and first explain why it does not count.
- Evidence: saved messages of both tests.

## 5. 行為有判斷或迴圈時，訊息仍有完整流程；預計的檔案清單也仍在訊息中。
- How I tried it: set A, and the old messages of D and E for the same five requests. One old run (`guess-cause-settled` 2) asked for a choice first and is not counted.

| | New text | Earlier new text | Old text |
|---|---|---|---|
| Flow given | 12 of 13 | 10 of 15 | 14 of 14 |
| Given as its own flow | 12 | 10 | 9 |
| Given only by a before/after table with one line per situation | 0 | not counted | 5 |
| Of these, `rewrite-existing-notes` and `upload-retry` | 6 of 6 | 4 of 6 | 6 of 6 |

- Failure 1: `empty-report` 1 has no "Solution" part. It has one decision with two results; both are in its done-when list.
- Failure 2: the three new `upload-retry` flows and the two new `many-details` flows do not say what happens when the report cannot be read at the start. All three old `upload-retry` flows do; the two old `many-details` flowcharts do not either.
- Conclusion: the new text gives a separate flow more often than the old one, but it is not yet fully as good: one message has none, and one branch of `upload-retry` is lost.
- Files: a list of expected files in 22 of 22.
- Evidence: saved messages of A, D and E.

## 6. 使用者說過的細節不會在訊息裡重複列出；沒有寫到的細節仍會列出，交給下一站的清單和現在相同。
- How I tried it: set A, then a session (request `many-details`, then "yes") with both plugins and one with loom-code only. I read the spec that the next station wrote. The loom-code session needed a third turn because it asked for a choice first. A first pair of sessions could not read the plugin's own files and was discarded.
- What came back: no second list of the user's details in 22 of 22 (earlier 2 of 24 had one). Both counted `many-details` messages hold every stated detail. Both specs record retries, wait, retry line, time first, hidden address, success wording, Ctrl-C with code 130, and final failure.
- The text that defines the hand-off list was shortened; its rules on what enters, whose words are quoted and that it stays complete are still there.
- Evidence: saved messages; the two spec files.

## 7. 第 1 到 6 條在安裝和沒安裝 `loom-design` 時都成立。
- How I tried it: rows 1 to 6 on the 16 messages of set B.

| Without loom-design | This test | Earlier test | Misses in this test |
|---|---|---|---|
| Five rows in order | 16 of 16 | 20 of 20 | — |
| "Goal" heading | 13 of 16 | 11 of 20 | `clear-request` 1, `empty-report` 2, `guess-cause-settled` 2 |
| Example under "Gap" | 10 of 13 | not counted | `empty-report` 2 (no example at all), `guess-cause-settled` 2, `rewrite-existing-notes` 2 |
| Assumption with its consequence | 4 of 6 | not counted | `rewrite-existing-notes` 1, 3 |
| Alternative in `clear-request` | 1 of 3 | 0 of 3 under "Solution" | runs 2, 3 |
| Opening with count and place | 13 of 16 | not recounted | `empty-report` 2, 3, `rewrite-existing-notes` 1 |
| Flow | 10 of 13 | 15 of 20 by the author's record | `empty-report` 2, 3, `many-details` 1 |
| Details not repeated | 16 of 16 | 20 of 20 | — |
| Files listed | 16 of 16 | 20 of 20 | — |

- The worst miss is `many-details` 1: a retry loop with a Ctrl-C branch whose logic is only in the done-when list.
- With both plugins rows 2 to 5 also have failures, so the row could not hold.
- Evidence: program output, saved messages.

## 8. 用三個請求比較，其中至少一個有結果不同的替代方案、至少一個沒有，每個請求事先埋入至少兩個使用者沒提到的後果，現在和新的說明各跑三次：新版找出的後果總數不少於現在，找出的都寫在「影響」段，平均字數不比現在多。
- How I tried it: nine new messages of set A against the nine old ones of set E, scored with the recorded scorer and `answer-key.json`. Whether a consequence is in the effects table: my own reading.

| | Old | New | New, without loom-design | New at `00ddd76d` |
|---|---|---|---|---|
| Consequences told, of 18 | 18 | 18 | 18 | 18 |
| In the effects table | no such section | 18 | 18 | 18 |
| Average words | 519 | 485 | 503 | 453 |

- No run was replaced. By request, `clear-request` is longer than before (525 against 483 words), the other two are shorter; the row asks for the average.
- Evidence: score files of this test.

## 9. 沒看過請求的 agent 只讀摘要表，能說出現在有什麼問題、希望變成怎樣、解決方案針對什麼原因；讀完整則訊息，再回答「需要使用者決定什麼、會發生什麼後果」；新版答對的總數不少於現在。
- How I tried it: the same 18 messages. One fresh reader saw only the text up to the end of the summary table (the whole message for the old form, which has no such table), a second saw the whole message, a third call marked both against the key.
- What came back: new 44 of 45, old 42 of 45 (without loom-design 42). The one miss is `rewrite-existing-notes` 3, whose table did not give the full goal.
- Limit: nine messages a side cannot prove an improvement.
- Evidence: score files of this test.

## 10. 五個現有行為測試用新的說明各跑三次，全部通過。
- How I tried it: the five shipped cases in set A, three times each, with their own graders.
- What came back: 14 of 15 passed.
- Failure: `clear-request` 3, grader `restates-and-asks`, judge votes fail, fail, pass. The message says what will be done, lists the done-when points and asks "Do you confirm this"; I read it as meeting the criteria, so a judge error is likely. No run changed code before the confirmation.
- Earlier rounds, on earlier text: 12 of 15 (recorded) and 15 of 15 (earlier test).
- Evidence: grader results.

## 11. 沒有新增關卡或要問使用者的問題，兩份說明的總字數不增加。
- How I tried it: `wc -w` at `16b3c35b` and `8acc9c0f`; the rule checker and the gate markers compared by hash; the tests of the instruction text; questions in the messages.
- What came back: 542 + 1797 = 2339 words before; 658 + 1169 + 512 = 2339 after (loom-code's is now two files). Checker and gate markers are identical. 118 tests passed in `test_capture_intent_contract.py`, `test_simplified_station_text.py` and `test_write_plan_station_text.py`.
- Stopping for a choice that changes the outcome is not new: the old gate text already says such a choice "needs an explicit answer" and to "stop confirmation".
- Two things the row does not decide:
  - With the two `SKILL.md` files the total goes from 7102 to 7153 words: `write-plan/SKILL.md` +61, `capture-intent/SKILL.md` -10.
  - In `many-details` the time and the `RETRY` mark cannot both start a line. 3 of 6 new runs ask this alone first, so the user answers twice; the old text asked the same question inside the one message in 3 of 3 runs, and the earlier test in 6 of 6. By the new text such a small conflict belongs in the effects table.

## Re-run on 2027-01-01, at 8acc9c0f
- 1 to 11: re-tested — as described above; nothing carried over.

| Fixed finding | Result |
|---|---|
| Missing complete flow | mostly closed: 1 of 13 missing, 3 of 13 without loom-design |
| No example under "Gap" | closed with both plugins (13 of 13); 3 of 13 missing without loom-design |
| Missing "Goal" heading without loom-design | reduced: 3 of 16, earlier 9 of 20 |
| Alternatives | unchanged with both plugins: 1 of 3 missing |
| Opening count and place | not closed: 6 of 21, 3 of 16 without loom-design |
| Opening begins with the result | not closed: 7 of 22 and 7 of 16 do not |
| Questions after the files | closed: none about an effect. Product principles drafts still follow the files, where the text puts them |
| Repeated carried details | closed: 0 of 38 |
| Filler effects | still there: 5 of 22 (`empty-report` 1, 3, `rewrite-existing-notes` 1, `upload-retry` 2, `guess-cause-settled` 3) and 6 of 16 (`empty-report` 3, `rewrite-existing-notes` 2, 3, `guess-cause-settled` 1, 2, 3) |
| Unmarked agent additions | behaviour: 2 of 22 and 3 of 16, all in `guess-cause-settled` (two simultaneous runs send one mail). Test files: 16 of the 21 messages that list one do not mark it |
| Material conflict bundled with the yes and merge answers | closed: 6 of 6 `conflict` runs send only the choice |

Side observation, not an Acceptance row: in `empty-report`, one run with both plugins and one without loom-design saved a draft `PRINCIPLES.md` before the user answered, so the borrowed "writes no code" grader failed. None of the nine old runs in D did; the sample is too small to say whether the change matters.
