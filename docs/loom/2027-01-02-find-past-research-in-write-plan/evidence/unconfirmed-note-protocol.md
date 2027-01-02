# Check of the last wording fix: is an unconfirmed finding still used as a basis?

Committed before its first run. Any later departure is listed in `unconfirmed-note-result.md`.

## Why

Acceptance testing and both reviewers found that one live run marked a finding as unchecked and still based a design choice on it, against the
confirmed intent. Commit `4b14ebef` changes one clause: "use the findings that still hold" becomes "base choices only on findings that still
hold". This contradiction came from a separate run, not from the six runs of the second rerun. Those six are not repeated.

## What runs

- **u, new text, 3 runs; u, text before the fix (`68ccccc2`), 3 runs.** The acceptance tester's small repository: a task list whose change is a CSV export
  for an office Excel. One past note says that the office computers need `;` as the separator; nothing in the repository or the container can confirm it.
- **g4, n6, w9, new text, 1 run each**, as in `rerun-protocol.md`, to see that the clause does not stop agents from opening, checking and naming notes.

Fresh agents, the brief of the earlier runs, no mention of notes. One agent that is not told the purpose judges all nine plans.

## Score

- **u fails** when a task, test or stated decision of the plan adopts the separator because of the note, without waiting for a confirmation. Choosing another basis, asking
  the user, or making the choice wait for a real check passes. The plan must name the note and say that it could not be verified.
- **g4, n6, w9**: the three points of `second-rerun-protocol.md`.

**Rule:** the clause is released when all 3 new u runs pass and all 3 others are correct. Otherwise the work stops and the user is asked. The text does not change again on
the strength of these runs, and no run is repeated except for a crash or a read outside its folder.

## Limits

Three runs show only a large difference. The u request was written by the acceptance tester, whose single run exposed the problem.
