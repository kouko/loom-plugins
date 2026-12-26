# Measurements: complete package suite, before and after

Taken 2026-12-26 on one 16-CPU Mac. Before: `a616d0f29`. After: `91aa6dba7`,
the first complete version. Acceptance testing then showed that its pause test
checked less than before. `0f886c547` restored the full check, so the totals of
the final version are the ones in `acceptance-test-evidence.md`, not these.

Method: two clones; the command of `docs/loom/KICKOFF-DEFAULTS.md`; each run
started only when the one-minute load was at most 6 and no other package-test
process ran. A run is marked disturbed when another one appeared meanwhile.

## Total time

| Order | Version | Seconds | Exit | Disturbed |
|---|---|---|---|---|
| 1 | before | 161.2 | 0 | yes, not counted |
| 2 | after | 97.6 | 0 | no |
| 3 | before | 159.3 | 0 | no |
| 4 | after | 91.2 | 0 | no |
| 5 | before | 162.7 | 0 | no |
| 6 | after | 82.8 | 0 | no |
| 7 | before, repeat of 1 | 183.7 | 0 | no |

Median before 162.7 s, after 91.2 s: 44% shorter. Run 7 did not alternate with
an "after" run, and light git and script work ran beside it. With run 1 in its
place the median is 161.2 s and the result 43%.

## Seconds per group, after

| Group | Run 2 | Run 4 | Run 6 |
|---|---|---|---|
| workflow-mermaid, first | 1.9 | 2.2 | 2.1 |
| design | 8.3 | 7.7 | 7.3 |
| workflow-shell | 12.7 | 10.8 | 10.6 |
| workflow-python | 34.1 | 31.6 | 31.1 |
| code | 95.1 | 88.3 | 79.9 |

## Each technique

Single runs under other load, so they show direction only.

| Technique | Before | After |
|---|---|---|
| Install tests skip ignored folders (whole file, 4 workers) | 15.1 s | 1.7 to 2.5 s |
| One git call for program markers (change-store test) | 42.4 s | 15.0 s |
| Reused process answers in the two pause tests, final version | 24.1 s, 26.7 s | 5.4 s, 5.9 s |
| Groups together (sum of groups against wall time, run 6) | 131.0 s | 82.8 s |

No technique was dropped.

## Same tests, same results

- Every one of the 4,319 collected tests and shell commands of the old version is in the new one; 10 were added.
- The three "after" runs gave identical counts: 2,968 passed and 3 skipped in `code`, and the same count in every other session.
- 39 mutations of the stop check, on two hosts, gave the same result with the old and the final pause test.
- Old and new `tree_programs` agree on all 4,174 files under `docs/loom`.
- The 0.5-second test took at most 0.16 s beside the `code` group.
