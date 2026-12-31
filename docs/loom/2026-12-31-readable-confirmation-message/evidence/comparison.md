# Old and new confirmation message, compared

The new text is adopted: with three requests run three times each, messages were shorter on average, no consequence was missed, and more answers were right.

| 9 runs per column | Old text (`02383b71`) | New text (`93473ffe`) | New text, without `loom-design` |
|---|---|---|---|
| Average words | 518 | 477 | 447 |
| Unmentioned consequences told to the user, of 18 | 18 | 18 | 18 |
| Of those, explained before the file list | 12 | 18 | 18 |
| Reader answers right, of 45 | 39 | 43 | 43 |

Scores per run are in `scores-old.json` and `scores-new.json`. All runs used `claude plugin eval` 2.1.358 with `--model sonnet`. The messages are not committed because they can hold a user's name.

The five shipped behaviour cases also passed 15 of 15 runs on `93473ffe`. In the notes case with its final fixture, all three old-text runs fail the new `opens-with-summary-table` check.

## Limits

- Nine runs per column is a small sample from one model. It shows no loss on these requests; it does not measure how large the gain is.
- The marker is a model too. In the last round it marked the cause wrong in two of nine runs.
- The planted facts and the answer key were committed before the new text was written (`answer-key.json`).

## The rounds, including the one that failed

| Round | What changed | Result |
|---|---|---|
| First full round | First version of the new text | Met every target: 493 words, 18 of 18, reader 44 of 45. Agents often left out the detail headings, so the text was changed again. |
| Five short trials | Wording of the form, one run per case | Used to get the form followed; not scored. |
| Second full round (`before_the_revision`) | Fixes after an independent attack | Missed two targets: 17 of 18 told, reader 38 of 45. Two causes: the Goal row left out what was asked for, and one consequence became a done-when item with no explanation. |
| Third full round | One revision for those two causes | The table above. Adopted. |

The notes example changed once. Without a `PRINCIPLES.md`, one run of the second round correctly started the product principles interview, which this case does not test. The fixture now has a ratified one. The old text was run again with it; the earlier old scores stay in `scores-old.json` as `first_notes_example` (506 words, 18 of 18, 11 before the file list, reader 42 of 45). The new text meets those numbers as well.

Paid runs cost about 21 USD in total, estimated by the tool. The user raised the first cap of 10 USD to 15 USD and then removed it.

## How a message is scored

Three separate calls per message; none sees the request.

1. A reader answers what is wrong today, what should be true afterwards, and what causes the problem. For the new form it sees only the text up to the end of the summary table; for the old form, which has none, it sees the whole message.
2. A second reader sees the whole message and lists what the user must decide and every effect or risk.
3. A marker compares both answers and the message with `answer-key.json`: problem, wanted, cause and two consequences make five points. It also marks whether the message tells each consequence, and whether that comes before the expected files. Handling a consequence counts only when the message names it.

## The third request

The other two are the shipped cases `clear-request` and `rewrite-existing-notes`. The third is not shipped:

> nightly/upload.py gives up when the upload fails once, and I have to start it again by hand the next morning. Make it try again up to three more times, waiting 30 seconds between tries, and then fail the way it does today.

Its made-up project has an upload script that tries once with a 20-second limit, a runner that stops the upload after 60 seconds, and a README saying that sending a file twice is harmless and that another job moves the report away at 02:02. The request mentions neither the 60-second limit nor the 02:02 move.
