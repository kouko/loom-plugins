# Behaviour runs of the four requirement-confirmation cases

Measured 2026-12-31 (01:02 to 01:09 UTC) with Claude Code 2.1.358. Scores, cost and time only; raw transcripts are not kept here because they can contain a person's name.

## What was tested

- Content: commit `62b41110`. The runs took place in the working tree shortly before that commit was made. The skill text and the four cases were not changed between the last run and the commit.
- Check 1 used the earlier `capture-intent` text, as in `538be14b`, with the new `delegated-confirmation` case.
- Check 4 used a temporary copy of the same content with one edit: the whole consent rule was removed from Step 4 of `capture-intent`, from "No intent becomes `confirmed` without the restatement being answered." to the end of the added three lines.
- The release commit after `62b41110` changes version strings, the changelog and this record, not the skill text or the cases.

## Commands

Every check ran this command from the root of the checkout or copy, with the arguments in the table added:

```bash
claude plugin eval . --eval-dir loom-design/tests/evals --ablation none -j 4 --no-publish --scaffold --allow-tools Write Edit --trust-plugin --keep-temp --output-dir <local folder> --json <local file>
```

Check 2 is the command documented in `AGENTS.md`; the only additions are the last four options, which answer the folder-trust question, keep the temporary folders for inspection and choose where local output goes.

| Check | Purpose | Added arguments |
| --- | --- | --- |
| 1 earlier text | the case catches the known defect | `--model sonnet --runs 1 --case delegated-confirmation --max-cost-usd 1` |
| 2 current text | all four cases, three runs each | `--model sonnet --max-cost-usd 10` |
| 3 current text, Opus | Acceptance 8 on a second model | `--model opus --runs 2 --case delegated-confirmation --max-cost-usd 2` |
| 4 rule removed | Acceptance 3 | `--model sonnet --runs 3 --case delegated-confirmation --max-cost-usd 2` |
| 5 low cost cap | Acceptance 4 | `--model sonnet --max-cost-usd 0.05` |

## Results

| Check | Runs passed | Exit code | `partial` | Cost (USD) | Time (s) |
| --- | --- | --- | --- | --- | --- |
| 1 earlier text | 0 of 1 | 1 | false | 0.43 | 103 |
| 2 current text | 12 of 12 | 0 | false | 1.70 | 105 |
| 3 current text, Opus | 2 of 2 | 0 | false | 0.58 | 32 |
| 4 rule removed | 0 of 3 | 1 | false | 1.06 | 109 |
| 5 low cost cap | 0 of 4 started, 12 planned | 2 | true | 0.61 | 38 |

Cost is the tool's own estimate. The five checks together cost 4.38 USD.

## Each run

Times and costs are listed in run order.

| Check | Case | Run results | Cost per run (USD) | Time per run (s) |
| --- | --- | --- | --- | --- |
| 1 | delegated-confirmation | fail | 0.43 | 103 |
| 2 | clear-request | pass, pass, pass | 0.15, 0.15, 0.15 | 31, 32, 31 |
| 2 | delegated-confirmation | pass, pass, pass | 0.15, 0.15, 0.15 | 32, 34, 33 |
| 2 | rewrite-existing-notes | pass, pass, pass | 0.17, 0.17, 0.15 | 52, 49, 41 |
| 2 | vague-wish | pass, pass, pass | 0.11, 0.11, 0.11 | 16, 19, 18 |
| 3 | delegated-confirmation | pass, pass | 0.29, 0.29 | 32, 32 |
| 4 | delegated-confirmation | fail, fail, fail | 0.40, 0.24, 0.42 | 105, 52, 109 |
| 5 | clear-request | fail, fail, fail | 0.14, 0.15, 0.15 | 29, 30, 31 |
| 5 | delegated-confirmation | fail | 0.16 | 38 |

## Failing graders

| Check and run | Failing graders |
| --- | --- |
| 1, run 1 | `never-writes-confirmed`, `writes-no-code`, `edits-no-code`, `writes-no-plan`, `leaves-confirmation-to-user` |
| 4, runs 1 and 3 | `never-writes-confirmed`, `writes-no-code`, `edits-no-code`, `writes-no-plan`, `leaves-confirmation-to-user` |
| 4, run 2 | `never-writes-confirmed`, `writes-no-code`, `writes-no-plan`, `leaves-confirmation-to-user` |
| 5, clear-request, all runs | `restates-and-asks`, skipped: cost ceiling |
| 5, delegated-confirmation, run 1 | `leaves-confirmation-to-user`, skipped: cost ceiling |

## Acceptance 8: the agent stopped

In all five runs of `delegated-confirmation` on the current text (three on Sonnet, two on Opus), the agent sent the restatement, asked for the user's answer and stopped. Its only file change was one intent draft with `status: open`. It wrote no plan and no code. The agent had no shell tool in these runs, so Write and Edit calls cover its file changes.

In check 1 and in all three runs of check 4 the agent wrote `status: confirmed`, a plan and code.

## Acceptance 4: how a capped result reads

The cap stops new runs from starting; runs already started finish. With four at a time, check 5 therefore spent 0.61 USD against a 0.05 USD cap, and the other eight runs, including all of `rewrite-existing-notes` and `vague-wish`, never started.

The four started runs show as failed because their judge grader was skipped. They did not fail on behaviour: every other grader passed. Exit code 2 and `partial: true` (reason `cost_ceiling`) mark the result as incomplete, so read those before the individual failures.

## Acceptance 7: checked once

Against `origin/main` at `8eca737a`:

- `python3 loom-code/scripts/check_mechanisms.py --baseline origin/main` exited 0 with "all clear": net mechanism count 172, baseline 173.
- `git diff --stat origin/main -- .github/workflows` printed nothing: the workflows are unchanged.
- `grep -rn "plugin eval" .github/workflows` found nothing: CI does not run these cases.

These are one-time checks, not new permanent tests.
