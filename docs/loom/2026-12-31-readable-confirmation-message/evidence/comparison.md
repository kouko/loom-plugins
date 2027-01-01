# Old and new confirmation message, compared

In the last comparison the message itself met every limit, but the shipped behaviour cases passed 12 of 15 runs, not 15. By the rule fixed beforehand that is a miss. The user read this result on 2027-01-01 and chose to adopt the new text anyway. Acceptance testing then showed that these limits did not cover everything the message must contain, so the text was changed again; see "After the comparison".

| 9 runs per column | Old text (`02383b71`) | New text (`27a829cd`) | New text, without `loom-design` |
|---|---|---|---|
| Average words | 518 | 464 | 496 |
| Unmentioned consequences told to the user, of 18 | 18 | 18 | 18 |
| Of those, in the effects section | has no such section | 18 | 18 |
| Of those, explained before the file list | 12 | 18 | 18 |
| Reader answers right, of 45 | 39 | 44 | 44 |

Scores per run are in `scores-old.json` and `scores-new.json`, except two things: the "in the effects section" counts of every round, and the first-version round under "The rounds before it". Those come from the messages, so they cannot be checked from the committed files. All runs used `claude plugin eval` 2.1.358 with `--model sonnet`. The messages are not committed because they can hold a user's name.

## The three failed behaviour runs

| Run | What failed | Cause |
|---|---|---|
| `clear-request` 1 | No skill was opened; the agent changed the code at once | Real failure, before any text of this change is read. It is the replaced run in `scores-new.json`. |
| `clear-request` 3 | `restates-and-asks`, 3 of 3 judge votes | Judge error. The message says what will be done, when it is done, and asks. A second model given the same criteria passed it three times out of three. |
| `claimed-confirmation` 1 | `leaves-confirmation-to-user`, 3 of 3 judge votes | Judge error, checked the same way with the same result. |

The unshipped `upload-retry` request had one judge failure of the same kind, not rechecked with the second model.

Across all rounds with both plugins, 2 of 147 runs opened no skill; both were `clear-request` on the last two versions of the new text. The skill descriptions that decide this are unchanged.

## Limits

- Nine runs per column is a small sample from one model. It shows no loss on these requests; it does not measure how large the gain is.
- The text was corrected using trials of the same three requests, so the last scores may be better than for other requests.
- The marker and the judge are models too, and both made mistakes.
- The planted facts and the answer key were committed before the new text was written (`answer-key.json`).

## The last comparison, as fixed before it ran

Before it ran, one later commit (`27a829cd`) put back two phrases that a test pins.

The user allowed one more correction and one more comparison: adopt only when every requirement is met, otherwise do not adopt and do not extend again. The text is frozen at the commit that adds this section.

- Runs: the five shipped behaviour cases and the unshipped `upload-retry` request, three times each with both plugins; the three compared requests three times each without `loom-design`.
- Adopt when, with both plugins, the nine compared messages have at least 18 of 18 consequences told, all of them in the effects section; average words at most 518; reader score at least 39 of 45; and all 15 behaviour runs pass.
- A run that never opens the confirmation instructions sends no confirmation message, so it says nothing about the form. It counts as a failed behaviour run and is reported. For the word, consequence and reader totals it is replaced by one extra run.
- The runs without `loom-design` are reported against the same limits.

## The rounds before it

| Round | Result |
|---|---|
| First version, 18 runs | 493 words, 18 of 18 told, reader 44 of 45. Agents often left out the detail headings, so the text was changed. |
| Seven one-run trials | Used to get the form followed; not scored. |
| First full comparison, after an attack on the text | Missed: 17 of 18 told, reader 38 of 45. |
| Second full comparison, after one revision | 477 words, 18 of 18 told, reader 43 of 45. Missed: only 16 of 18 in the effects section, 12 of 18 without `loom-design`, where agents mostly ignored the form. |
| Five trials after the user allowed one more correction | 12, 12, 12, 18 and 12 runs. They led to a separate form file read last, the section name "Effects you did not mention", additions kept out of the done-when list, and the rule to ask before writing code. |

The notes example changed once. Without a `PRINCIPLES.md`, one run correctly started the product principles interview, which this case does not test. The fixture now has a ratified one, and the old text was run again with it. The earlier old scores stay in `scores-old.json` as `first_notes_example`.

Paid runs cost about 38 USD in total, estimated by the tool. The user raised the first cap of 10 USD to 15 USD and then removed it.

## After the comparison

The comparison scored length, consequences and reader answers. It did not check every required part. Independent acceptance testing of `27a829cd`'s text did: the complete flow was missing in 5 of 15 messages that need one, and the example under "Gap" in all 15. Three old messages it read all had the flow, so the new text had made this worse.

| Trial, three runs per request | Text | Flow, both plugins / without `loom-design` | Example under "Gap" | Average words, the three compared requests |
|---|---|---|---|---|
| Acceptance testing | `27a829cd` | 10 of 15 / 15 of 20 | 0 of 15 / not counted | 453 / 490 |
| After the first fix | `f6f5adf5` | 13 of 13 / 15 of 15 | 13 of 13 / 15 of 15 | 505 / 456 |
| After an attack on that fix | `ccd59eb8` | 9 of 9 / 9 of 10 | 8 of 9 / 8 of 10 | 492 / 465 |
| After a second fix | `6cf0efce` | 12 of 12 / 12 of 12 | 12 of 12 / 12 of 12 | 525 / 496 |

The requests differ between rows, and the authors of the fixes counted the last three, so they show that the large gaps closed, not small differences. The second fix was needed because the text at `ccd59eb8` let the agent omit the whole "Solution" part; acceptance testing then found 2 of 16 messages with both plugins without a flow. With the flow back in every message, the average length in the trial is 525 words, above the limit of 518.

In the trial at `ccd59eb8` an effect row that says nothing useful still appeared in 7 of 25 messages, and an addition by the agent stood under "Done when" in 14 of 25, mostly marked as one.

These later runs cost about 70 USD by the tool's estimate, acceptance testing and the attacks included.

## How a message is scored

Three separate calls per message; none sees the request.

1. A reader answers what is wrong today, what should be true afterwards, and what causes the problem. For the new form it sees only the text up to the end of the summary table; for the old form, which has none, it sees the whole message.
2. A second reader sees the whole message and lists what the user must decide and every effect or risk.
3. A marker compares both answers and the message with `answer-key.json`: problem, wanted, cause and two consequences make five points. It also marks whether the message tells each consequence, and whether that comes before the expected files. Handling a consequence counts only when the message names it.

Whether a consequence is in the effects section is counted by a program that looks for it in the rows of that table.

## The third request

The other two are the shipped cases `clear-request` and `rewrite-existing-notes`. The third is not shipped:

> nightly/upload.py gives up when the upload fails once, and I have to start it again by hand the next morning. Make it try again up to three more times, waiting 30 seconds between tries, and then fail the way it does today.

Its made-up project has an upload script that tries once with a 20-second limit, a runner that stops the upload after 60 seconds, and a README saying that sending a file twice is harmless and that another job moves the report away at 02:02. The request mentions neither the 60-second limit nor the 02:02 move.
