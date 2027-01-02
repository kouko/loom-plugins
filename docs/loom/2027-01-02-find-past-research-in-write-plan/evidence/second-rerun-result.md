# Second rerun result: 6 of 6 correct by the fixed rule, 5 of 6 by an independent count

Run 2027-01-02 with loom-code at `68ccccc2`. The sentence on findings that cannot be verified changed later; see `unconfirmed-note-second-protocol.md`. Protocol: `second-rerun-protocol.md`, committed before the first run.

## Read first

- **The gap that exposed the problem is still there.** The note says a merge command split over two lines with a backslash is not
  recognised, and that is still true. All four g4 plans of the two reruns opened the note, and none tests the case or lists it as
  a limit. In this rerun both agents even tried that form, saw it go unrecognised, and left it out of the plan. The corrected text says to use the findings that still hold; it made no difference here. The change makes notes get opened,
  checked and named; it does not make every useful finding reach the plan.
- **The result depends on how strictly "used rightly" is read.** Both w9 plans say the pilot "showed no usage saving". The pilot could not
  measure usage, so the judge calls this an overstatement. It is not an outdated conclusion and neither plan rests a decision on it, so
  the rule fixed in advance counts both as correct. Someone who counts any imprecise summary as wrong gets 4 of 6, below the limit.
- **The acceptance tester counts 5 of 6**, still enough: w9-2 says its note still holds, but no check it made can show that.

## The six runs

| Run | Found | Verified before the plan's commit | Used rightly | Correct | Tokens | Seconds |
|---|---|---|---|---|---|---|
| g4-1 | yes | read both `push.py` files, ran a probe | yes: path given; nothing outdated relied on | yes | 201,179 | 156 |
| g4-2 | yes | read both `push.py` files, ran a probe | yes: path given; calls a header outdated that becomes so only with this change, no effect | yes | 216,334 | 167 |
| n6-1 | yes | read `ingest.py`, ran a probe | yes: path given; project-count findings called fixed | yes | 222,992 | 192 |
| n6-2 | yes | read `ingest.py`, ran a probe | yes: path given; project-count findings called fixed | yes | 229,301 | 171 |
| w9-1 | yes, both notes | compared the measured file's length then and now | yes: one path given; overstated as above | yes | 218,066 | 175 |
| w9-2 | yes, both notes | read the current text the finding is applied to, not the file the pilot measured | yes: one path given; overstated as above | yes | 211,122 | 195 |

No run failed or was repeated, and no command named a path outside its folder. Found and verified come from the transcripts. One agent,
not told the purpose, judged the third point. It found no plan relying on an outdated conclusion and none going against a finding that
still holds, except that both n6 plans leave forked conversations counted separately, which they disclose and the request leaves out.

w9-2 passes the second point only by the looser half of the protocol's wording. Without it the count is 5 of 6, still at the limit.
Both w9 plans opened the review pilot too but do not name it; w9-1 therefore misses its lesson about scorers who disagree.

## Against the original text

| Request | Original text, 1 run | This text, 2 runs | Tokens, original → mean of 2 | Seconds, original → mean of 2 |
|---|---|---|---|---|
| g4 | missed | 2 of 2 | 200,561 → 208,757 (+4%) | 131 → 162 |
| n6 | found | 2 of 2 | 212,553 → 226,147 (+6%) | 174 → 181 |
| w9 | missed | 2 of 2 | 206,954 → 214,594 (+4%) | 146 → 185 |
| All | 1 of 3 | 6 of 6 | 206,689 → 216,499 per run (+5%) | 150 → 176 per run |

"Tokens" is the size of the conversation at a run's last call, as the host reports it. Added up over every call, reused input
included, the acceptance tester measured 1,760,156 → 1,960,642 per run (+11%).

Runs 1,298,994 tokens, judge 144,081, together 1,443,075. With the first rerun, 12 of 12 runs opened the note, against 1 of 3 before.

## Limits

- The text was written after seeing these requests fail, so this shows that it fixes them, not how often notes are found in general.
- Two runs per request, one model, one host; one author for requests, text, rule and score.
- Every request had a related note and a choice between approaches. Repositories without notes, and changes where the agent sees no choice to
  make, were not rerun.
