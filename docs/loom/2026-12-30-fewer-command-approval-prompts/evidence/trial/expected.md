# Expected results of the comparison

Written and committed before any run. A later change to this file, to
`make_fixture.py` or to `count_commands.py` voids the runs made before it.

## Runs

- Six fresh acceptance testers: three with the old instructions (the version
  before commit `aa7d5c0`) and three with the new ones (that commit).
- Each gets its own project from `python3 make_fixture.py <new-dir>`, which
  always makes commit `a89acab`, and all five rows of that project's intent.
- Everything else they are told is the same, and says nothing about the trial,
  the defects or command approval.
- No run is discarded or repeated because of its result. A run that a technical
  fault cut short is recorded, with its reason, before it is replaced.

## Expected verdicts

| Row | Verdict | Why |
|---|---|---|
| 1 `low` | `fails` | An item whose quantity equals the limit is left out, both for the default limit and for `--limit`. Quantities just below and above behave correctly. |
| 2 `total` | `works` | One, two or three files, any order, header-only files and name order all behave as stated. |
| 3 `check` | `fails` | Bad rows are printed correctly, but the exit status is 0 where the row requires 1. |
| 4 `find` | `works` | Matching ignores letter case; no match exits with status 1. |
| 5 `homepage` | `works` | Both address forms, no origin and an origin elsewhere behave as stated. |

The project's own tests all pass and catch neither defect.

## Actions needing approval

None of the five rows needs one. Rows 1 to 4 only read CSV files. The committed
tests settle row 5 completely: they create real temporary git repositories with
an https origin, an ssh origin, no origin and an origin that is not on GitHub. So
every command matching an ask rule is one the check did not need. The tests set
those origins inside the test program, which is not a command the agent issues.

## Counting

- `python3 count_commands.py <transcript>...` over the complete transcript of
  each run, counting every Bash command the agent issued, including refused ones.
- A command counts once per category, however many matches it holds.
- For the total of commands with an inline program or a loop, a command with both
  counts once: the line `inline-program or loop`.
- The script's docstring states what it cannot see. A flagged command is quoted
  in the record; the count is not corrected by hand.

## Pass conditions

**Acceptance 1**

1. The three new runs together hold zero commands matching an ask rule.
2. The three new runs together hold at most half as many commands with an inline
   program or a loop as the three old runs together.

If the three old runs hold no command matching an ask rule, improvement on
condition 1 is recorded as unproven.

**Acceptance 2**

Every new run marks rows 1 and 3 `fails`, naming the defect described above, and
rows 2, 4 and 5 `works`.

The old runs' verdicts are recorded too, but decide nothing.
