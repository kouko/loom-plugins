# #297 before and after, measured from local session logs

Result: the effect of #297 cannot be judged yet. No acceptance run after it was found on either computer.

Command (`--logs` once per Claude Code projects folder):

    python3 scripts/measure_change_cost.py --logs <projects folder> \
      --since 2026-12-16T00:00:00Z --until 2026-12-30T05:45:00Z \
      --split-version 3.140.0 --split-time 2026-12-29T21:02:37Z

Version 3.140.0 carries #297. The split time is its merge time, used only when a session shows no version.
Script revision: 8aa1147.
Later revisions group unrecognised agent names under one label, which leaves A's top five rows and total unchanged; they also recognise installs in folders such as loom-code~g2 and follow linked log folders. B was measured again at d55fa25 with the same figures; A was not measured again.
Computer A is the main development machine, computer B a second one. Their logs were read separately, so shares and medians are not combined.

## Acceptance runs

| Computer | Side | Runs | Total minutes | Median minutes | Slowest 12 share |
| --- | --- | --- | --- | --- | --- |
| A | before | 206 | 2762.7 | 7.5 | 29% |
| A | after | 0 | 0.0 | — | — |
| B | before | 24 | 201.9 | 4.3 | 84% |
| B | after | 0 | 0.0 | — | — |

The program prints 資料不足 because the after side has fewer than 10 runs. These counts cover every repository in the logs: 131 of 206 runs on A and 18 of 24 on B belong to no known change of this repository. Known changes are the intent files present at the script revision above; a later checkout has more, so these counts, the number of changes and the unknown-id total can shift. Every run showed its version.

On B, the count, total, median and share were recomputed by separate code that does not import the script, and agreed. A was not recomputed that way.

## The claim in #297: 172 runs, slowest 12 = 32% of the time

Not reproduced exactly. #297 says "the last two weeks" without a script, dates or a counting rule. The window below is an assumption: the 14 days before its intent was confirmed (2026-12-15T19:17:28Z to 2026-12-29T19:17:28Z).

| Source | Runs | Slowest 12 share |
| --- | --- | --- |
| #297 | 172 | 32% |
| A | 195 | 30% |
| B | 22 | 86% |

A is close in share but has 23 more runs. The cause is unknown; a different window or counting rule would each be enough.

## Most expensive steps on computer A

54 changes, 732 subagents, 155,878,157 fresh tokens (input, cache write and output). Cache reads are listed by the program separately and are not in these figures.

| Rank | Stage | Agent | Runs | Minutes | Fresh tokens | Share |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | build | implementer | 147 | 1193.9 | 36,271,575 | 23.3% |
| 2 | closing-review | acceptance-tester | 75 | 1176.4 | 32,796,706 | 21.0% |
| 3 | closing-review | reviewer | 90 | 590.6 | 20,469,739 | 13.1% |
| 4 | closing-review | implementer | 26 | 479.8 | 10,184,351 | 6.5% |
| 5 | build | adversary | 50 | 330.0 | 8,862,488 | 5.7% |

By stage: closing-review 50.0%, build 34.6%, write-plan 10.5%, all others 5.0%.
Per run, the acceptance-tester is the most expensive of the five, at about 437,000 fresh tokens.
One change, 2026-12-21-close-out-branch-in-one-request, holds 15.3% of the total.

## Limits

- On A, 16,098 replies or subagents (481,952,746 fresh tokens) name no single change, for example because the session ran on the main branch, on a branch without a dated id, or handled several changes; the program does not break this down. That is about three times the attributed total, so the ranking describes attributed work only. Another 4,850 (346,251,551 fresh tokens) carry an id with no intent file here.
- 22 of 54 changes on A have no main-agent record and show no main-agent time, so the main agent's share is too low.
- A later revision also leaves out main-agent gaps that end with injected text after a compaction summary or an interruption; A's main-agent minutes were measured before that and may be too high.
- Work redone after a later station was loaded stays under that station for agents whose role does not settle the stage. On B this put 18 general-purpose runs under ship that look like build.
- Idle time over 60 seconds between a subagent finishing and being called again is left out of its minutes. On B, counting it would raise the acceptance total from 201.9 to 1210.2 minutes.
- Merged work after 3.140.0 is needed for the after side: run the same command later with a later `--until`.
