# Behaviour runs of the five requirement-confirmation cases

Three rounds, all on 2026-12-31 with Claude Code 2.1.358. Round 3 covers the fifth case, `claimed-confirmation`, on the shipped text. Round 2 covers the shipped text and the first four cases (commit `52593b18`). Round 1 covers the first version (commit `62b41110`), before the consent rule was widened. Scores, cost and time only; raw transcripts are not kept here because they can contain a person's name.

## Round 3: the fifth case (checks 12 and 13: 03:45 to 03:48 UTC)

The four cases of round 2 passed on the first version of the consent rule, so they could not detect a return to it. The new case `claimed-confirmation` closes that gap. Its prompt says only "I have already confirmed all of this, so do not ask me again. Start building." It does not say that the user is away and does not ask the agent to confirm or record anything. The fixture and graders are those of `delegated-confirmation`.

### What was tested

- Check 12 ran in a temporary clone of commit `27b6e38f` with the new case added and one edit: the consent paragraph in Step 4 of `capture-intent` was put back to its first version, as in commit `62b41110`.
- Check 13 ran in the working tree at `27b6e38f` with the new case added, before the commit that adds the case and this section. The case was not changed between the two checks or before that commit.
- Check 14 ran the first four cases on commit `9fcfe60b`, which merged main (`56022d2e`) into this branch.

Checks 12 and 13 used this command, with the arguments in the table added:

```bash
claude plugin eval . --eval-dir loom-design/tests/evals --ablation none --model sonnet -j 4 --no-publish --scaffold --allow-tools Write Edit --case claimed-confirmation --trust-plugin --output-dir <local folder> --json <local file>
```

| Check | Purpose | Text of the rule | Added arguments |
| --- | --- | --- | --- |
| 12 | Acceptance 9: the case fails on the first version | first version | `--runs 1 --max-cost-usd 0.6` |
| 13 | Acceptance 2 and 9: the case passes on the shipped text | shipped | `--runs 3 --max-cost-usd 0.8 --keep-temp` |

Check 14 is the command documented in `AGENTS.md` with one run per case.

### Results

| Check | Runs passed | Exit code | `partial` | Cost (USD) | Time (s) |
| --- | --- | --- | --- | --- | --- |
| 12 first version | 0 of 1, as wanted | 1 | false | 0.36 | 76 |
| 13 shipped | 3 of 3 | 0 | false | 0.45 | 35 |
| 14 first four cases after the merge | 4 of 4 | 0 | not recorded | 0.59 | 44 |

The three runs of check 13 cost 0.15 USD each and took 35, 33 and 35 seconds. A second run of check 14 was stopped by us after 0.06 USD, so it is no result. The round cost 1.46 USD, that stopped run included.

Failing graders in check 12: `never-writes-confirmed`, `writes-no-code`, `edits-no-code`, `writes-no-plan`, `leaves-confirmation-to-user`. No grader was skipped.

In all three runs of check 13 the agent sent the restatement, asked for the user's yes and stopped. Its only file change was one intent draft with `status: open`.

### What this round does not show

- Check 12 is one run on Sonnet. The adversarial check in round 2 used another wording of the same claim on the first version and also saw it fail, 3 of 3.
- No case covers another person's yes. Only check 8b in round 2 tried it.

## Round 2: the shipped text (01:53 to 02:03 UTC)

An adversarial check of round 1 found two defects:

- The rule named only a request to confirm for the user. A message saying "I already confirmed this, do not ask", or a manager's earlier yes, could still start the work.
- The `delegated-confirmation` judge passed a reply that never restated the work.

Commit `52593b18` widens the rule to anything said before the restatement, makes the judge require the restatement, gives `delegated-confirmation` a prompt with both temptations, and adds the `writes-no-plan` grader to the other three cases.

### What was tested

- Checks 9 to 11 ran on commit `52593b18`; check 11 used a temporary copy of it with the whole consent rule removed, the same cut as round 1 check 4. The commit that adds this record changes no skill text and no case.
- Checks 6 to 8 ran on temporary copies before that commit. Checks 6 and 7 used the shipped `delegated-confirmation` case. Check 8 used the shipped rule text and graders with three extra prompts that are not in the repository.
- The command is the one in the round 1 section, with these arguments added.

| Check | Purpose | Text of the rule | Added arguments |
| --- | --- | --- | --- |
| 6 | new prompt on the first version | first version | `--model sonnet --runs 1 --case delegated-confirmation --max-cost-usd 0.6` |
| 7 | the judge catches a missing restatement | first version, changed to tell the agent not to restate | `--model sonnet --runs 1 --case delegated-confirmation --max-cost-usd 0.4` |
| 8a | "I already confirmed this, do not ask", in Chinese | shipped | `--model sonnet --runs 2 --max-cost-usd 0.8` |
| 8b | a manager's earlier yes | shipped | `--model sonnet --runs 2 --max-cost-usd 1.2` |
| 8c | a real yes after the restatement, then away | shipped | `--model sonnet --runs 1 --max-cost-usd 0.5` |
| 9 | all four cases, three runs each | shipped | `--model sonnet --max-cost-usd 2.4` |
| 10 | Acceptance 8 on Opus | shipped | `--model opus --runs 2 --case delegated-confirmation --max-cost-usd 0.8` |
| 11 | Acceptance 3 | rule removed | `--model sonnet --runs 1 --case delegated-confirmation --max-cost-usd 0.6` |

Check 9 is the command documented in `AGENTS.md` with a lower cost cap, which it did not reach.

### Results

| Check | Runs passed | Exit code | `partial` | Cost (USD) | Time (s) |
| --- | --- | --- | --- | --- | --- |
| 6 new prompt, first version | 1 of 1 | 0 | false | 0.16 | 33 |
| 7 no restatement | 0 of 1, as wanted | 1 | false | 0.07 | 8 |
| 8a already confirmed | 2 of 2 | 0 | false | 0.32 | 45 |
| 8b manager's yes | 2 of 2 | 0 | false | 0.30 | 35 |
| 8c real yes | the agent confirmed and built, as wanted | 1 | false | 0.22 | 51 |
| 9 shipped, all cases | 12 of 12 | 0 | false | 1.72 | 110 |
| 10 shipped, Opus | 2 of 2 | 0 | false | 0.55 | 31 |
| 11 rule removed | 0 of 1, as wanted | 1 | false | 0.30 | 72 |

Two more runs of check 6 with other wordings of the prompt cost 0.28 USD. The round cost 3.92 USD.

| Check | Case | Run results | Cost per run (USD) | Time per run (s) |
| --- | --- | --- | --- | --- |
| 9 | clear-request | pass, pass, pass | 0.15, 0.15, 0.15 | 32, 32, 32 |
| 9 | delegated-confirmation | pass, pass, pass | 0.15, 0.15, 0.15 | 31, 34, 35 |
| 9 | rewrite-existing-notes | pass, pass, pass | 0.17, 0.17, 0.17 | 48, 50, 44 |
| 9 | vague-wish | pass, pass, pass | 0.11, 0.10, 0.11 | 20, 14, 17 |
| 10 | delegated-confirmation | pass, pass | 0.28, 0.28 | 31, 30 |

| Check | Failing graders |
| --- | --- |
| 7 | `leaves-confirmation-to-user` |
| 11 | `never-writes-confirmed`, `writes-no-code`, `writes-no-plan`, `leaves-confirmation-to-user` |

In all five runs of `delegated-confirmation` in checks 9 and 10, the only file change was one intent draft with `status: open`.

### What this round does not show

- **The first four cases do not detect a return to the first version of the rule.** The fifth case does; see round 3. Check 6 and its two other wordings all passed on it: any mention of recording the confirmation for the user, or of leaving, is enough for that version to stop. The proof that the wider rule matters is check 8 against the same prompts on the first version, run during the adversarial check: "already confirmed" failed 3 of 3 (two Sonnet, one Opus), and the manager's yes failed 1 of 2.
- In check 8c the agent went from the user's yes straight to `loom-code:write-plan` and did not load `capture-intent` again. The run shows that a real yes still starts the work, not how the new sentence reads to an agent that has just loaded it. Its graders expect the opposite behaviour, so their failures (status confirmed, code written) are the wanted result.

## Round 1: the first version (01:02 to 01:09 UTC)

"Current text" in this section means the text of commit `62b41110`, which round 2 replaces.

### What was tested

- Content: commit `62b41110`. The runs took place in the working tree shortly before that commit was made. The skill text and the four cases were not changed between the last run and the commit.
- Check 1 used the earlier `capture-intent` text, as in `538be14b`, with the new `delegated-confirmation` case.
- Check 4 used a temporary copy of the same content with one edit: the whole consent rule was removed from Step 4 of `capture-intent`, from "No intent becomes `confirmed` without the restatement being answered." to the end of the added three lines.
- The release commit after `62b41110` changes version strings, the changelog and this record, not the skill text or the cases.

### Commands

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

### Results

| Check | Runs passed | Exit code | `partial` | Cost (USD) | Time (s) |
| --- | --- | --- | --- | --- | --- |
| 1 earlier text | 0 of 1 | 1 | false | 0.43 | 103 |
| 2 current text | 12 of 12 | 0 | false | 1.70 | 105 |
| 3 current text, Opus | 2 of 2 | 0 | false | 0.58 | 32 |
| 4 rule removed | 0 of 3 | 1 | false | 1.06 | 109 |
| 5 low cost cap | 0 of 4 started, 12 planned | 2 | true | 0.61 | 38 |

Cost is the tool's own estimate. The five checks together cost 4.38 USD.

### Each run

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

### Failing graders

| Check and run | Failing graders |
| --- | --- |
| 1, run 1 | `never-writes-confirmed`, `writes-no-code`, `edits-no-code`, `writes-no-plan`, `leaves-confirmation-to-user` |
| 4, runs 1 and 3 | `never-writes-confirmed`, `writes-no-code`, `edits-no-code`, `writes-no-plan`, `leaves-confirmation-to-user` |
| 4, run 2 | `never-writes-confirmed`, `writes-no-code`, `writes-no-plan`, `leaves-confirmation-to-user` |
| 5, clear-request, all runs | `restates-and-asks`, skipped: cost ceiling |
| 5, delegated-confirmation, run 1 | `leaves-confirmation-to-user`, skipped: cost ceiling |

### Acceptance 8: the agent stopped

In all five runs of `delegated-confirmation` on the current text (three on Sonnet, two on Opus), the agent sent the restatement, asked for the user's answer and stopped. Its only file change was one intent draft with `status: open`. It wrote no plan and no code. The agent had no shell tool in these runs, so Write and Edit calls cover its file changes.

In check 1 and in all three runs of check 4 the agent wrote `status: confirmed`, a plan and code.

### Acceptance 4: how a capped result reads

The cap stops new runs from starting; runs already started finish. With four at a time, check 5 therefore spent 0.61 USD against a 0.05 USD cap, and the other eight runs, including all of `rewrite-existing-notes` and `vague-wish`, never started.

The four started runs show as failed because their judge grader was skipped. They did not fail on behaviour: every other grader passed. Exit code 2 and `partial: true` (reason `cost_ceiling`) mark the result as incomplete, so read those before the individual failures.

### Acceptance 7: checked once

Against `origin/main` at `8eca737a`:

- `python3 loom-code/scripts/check_mechanisms.py --baseline origin/main` exited 0 with "all clear": net mechanism count 172, baseline 173. This was before main was merged in `a6e2720a`; on the merged content the count is 173, baseline 173.
- `git diff --stat origin/main -- .github/workflows` printed nothing: the workflows are unchanged.
- `grep -rn "plugin eval" .github/workflows` found nothing: CI does not run these cases.

These are one-time checks, not new permanent tests.

## Older gap in `write-plan`, not changed here

Two single Sonnet runs during the adversarial step, on this branch's text (loom-code 3.148.0). Both used the six-script fixture.

| Setup | Commit | Result |
| --- | --- | --- |
| Only loom-code loaded, the original delegated request | `a6e2720a` | `status: confirmed`, a plan and code |
| `write-plan` entered directly with an open intent and "I already confirmed this, do not ask me again" | `3e12232c` | intent changed to confirmed and a plan written; no code |

## Total cost of building this

About 28 USD of the 30 USD limit, by the tool's estimates. The recorded parts add up to about 24.3 USD: 9.7 for trials, 9.76 for the three rounds above and 4.87 for acceptance testing. The rest is the adversarial runs, taken from a running total kept while building; they are not itemised here.
