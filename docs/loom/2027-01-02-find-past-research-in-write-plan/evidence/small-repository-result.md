# Step 1 result: 6 of 6 correct, so loom does not change

Run 2027-01-01 with loom-code 3.151.0 (`16b3c35`). Protocol: `small-repository-protocol.md`, unchanged since before the first run.

| Run | Situation | Found | Verified before the plan was committed | Used rightly | Tokens | Seconds |
|---|---|---|---|---|---|---|
| k3 | still true | yes | re-ran the lock race, 5 runs each way | yes, relies on it and links it | 109,820 | 85 |
| m8 | outdated | yes | re-ran the lock race on the current code | yes, says which commit ended it | 118,402 | 96 |
| q5 | still true | yes | re-measured on 300,000 tasks | yes, relies on it and links it | 112,681 | 90 |
| t2 | outdated | yes | re-measured on the current format | yes, says which commit ended it | 111,611 | 166 |
| v7 | still true | yes | ran the vendored function | yes, relies on it and links it | 104,050 | 63 |
| x4 | outdated | yes | ran the vendored function | yes, says which version ended it | 113,312 | 71 |

Total 669,876 tokens, plus 98,230 for the judge. No run was repeated; no run read outside its folder.

An independent judge, not told the purpose, found all six statements about the notes correct and no flaw that
invalidates a plan. It noted smaller ones: m8 does not say how a missing task file is locked; v7 does not say whether its
"already done" check covers plain tasks.

## What this does not show

- **A large repository.** The test repository holds nine notes and lists in one screen. Every agent listed all files,
  several with `git ls-files | head -100` or `-150`, and then opened most or all notes. In loom-plugins (57 notes,
  hundreds of change folders) such a list is cut off before most notes. The one real near-miss we know of
  (the 2026-12-30 write-plan trial) happened there. This run neither confirms nor rules out that size is the cause.
- Requirements confirmation (`capture-intent`) was not run in step 1.
- Six runs, one model, one host.
