# Ship procedure comparison

## Reading paths

Count each selected file once, including front matter, tables and commands.
The entry is always read. Guide names below refer to `references/<name>.md`
under Ship. The baseline embeds draft, open, CI, land and delivery in the entry
and reads one-way-door from write-plan for risk disclosure. Include that file
on both sides when needed. Exclude README, public skill calls, tools and task
inputs. These are whitespace word counts for selected paths, with no measure
of model tokens, actual reads, time or execution quality.

The candidate is the Ship entry and its bundled references in this
revision, including the separate read-only lookup in `references/ci.md`.

| Input | Guides after splitting | 13b0f9c5c | Candidate |
|---|---|---:|---:|
| Entry or withdrawal before publication | none | 3042 | 705 |
| Inspect CI only | ci, delivery | 3042 | 1627 |
| Existing green PR, acceptance through delivery | land, delivery | 3042 | 1415 |
| CI lookup with connection failure | ci, delivery, connectivity-recovery | 3299 | 1884 |
| Land through partial cleanup and reporting | land, cleanup-recovery, delivery | 3290 | 1671 |
| Author, publish, observe checks, accept, merge and report | draft, one-way-door, open, ci, land, delivery | 3771 | 4017 |
| All guides including both recoveries | all | 4276 | 4530 |

The full successful path grows by 246 words and all guides by 254.
The new routing instructions add reading when every operation is needed.
Cleanup also spells out the command launcher. Recompute from the repository
root by summing the entry and the selected external files for each revision.

```sh
for rev in 13b0f9c5c HEAD; do
  for file in $(git ls-tree -r --name-only "$rev" loom-code/skills/ship | grep -v README); do
    echo "$rev $file $(git show "$rev:$file" | LC_ALL=C wc -w)"
  done
done
git show 13b0f9c5c:loom-code/skills/write-plan/references/one-way-door.md | LC_ALL=C wc -w
```

## Same-input walkthrough

These are manual comparisons of the published instructions. No GitHub
operation, host permission request for publication, or model replay was used.
Baseline line numbers refer to Ship's SKILL.md unless a guide is named.

| Input on both revisions | Baseline | Candidate | Decision on both |
|---|---|---|---|
| Confirmed automatic publication, valid evidence, agent-decided platform lock-in, matching PR | 19–164, 177–245 and planning risk guide | Entry §1, draft, local one-way-door, open | Proceed without asking again, disclose lock-in and rollback, scan for secrets, check body and verification, reuse one PR. |
| Missing heading or ambiguous private identifying text | 53–164 | draft | Reject incomplete body. Ambiguous text requires a privacy judge before publication. |
| Withdrawal before publication, or status request alone | 19–52, Handoff | Entry §1 | Stop publication on withdrawal even before its commit. Remove and commit the authorization withdrawal. Observation grants neither publication nor merge. |
| Required CI fails during opening with unknown cause, then a reproducible defect is identified | 247–289 | ci | Report uncertainty and avoid automatic rerun. With cause established, reproduce RED, search and record via Build, fix all instances, verify GREEN and resume bounded review on committed changes. |
| All checks green, only opening authorized | 290–319 | land | Present result and applicable acceptance report. Wait for explicit maintainer acceptance before land. |
| Authorized observation, diagnosed sandbox restriction and permitted retry, then denial | connectivity-recovery | connectivity-recovery | Retry same command once, preserve both outputs and stop. A generic connection error alone cannot justify retry. |
| Merged PR followed by BLOCK with kept worktree and unsynced trunk | cleanup-recovery, 320–374 | cleanup-recovery, delivery | Preserve kept worktree and local changes. Report partial state, avoid replaying acceptance and wait for requested cleanup. |
| PR exists but matching head is unconfirmed | 320–374 | delivery | Use read-only delivery evidence and report uncertainty. After successful merge and cleanup use the complete land result. |

For a direct text comparison, concatenate the five guides in workflow order
and compare with baseline lines 53–164 and 177 onward. The differences include
local risk and skip references, the public Build call replacing numbered
sections, blank separators and an observation limit retained at entry.
For a standalone check request, baseline line 266 restricts observation
to the opening process even though Handoff exposes a read-only command.
The candidate explicitly uses that command once for the selected branch,
reports unconfirmed CI if matching evidence is unavailable, and reserves
continuous polling and failure handling for the active opening process.
The connectivity guide is unchanged.

## Isolation checks

Run `python3.13 -m pytest -q tests/test_skill_capability_boundaries.py loom-code/tests/test_ship*.py`.
The focused run passed 96 tests. To repeat the relocation trial in a temporary
copy, move the unique sentence `Always run its deterministic secrets scan.`
from draft.md to the end of SKILL.md, then repeat from a clean copy with
open.md as destination. Start pytest after each move with
`python3 -m pytest -q tests/test_skill_capability_boundaries.py -k '(ship and capability_change) or station_rule'`.
Before adding Ship obligation fixtures, both copies passed 19 selected cases
with Ship enrolled in the mutation checks. After adding them each copy failed
the draft owner check with 25 other cases passing. The seven fixtures sample
one rule per procedure. They cannot establish equivalence of arbitrary rewrites.
