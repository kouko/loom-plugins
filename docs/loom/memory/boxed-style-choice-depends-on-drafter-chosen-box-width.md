---
name: boxed-style-choice-depends-on-drafter-chosen-box-width
description: The width-dependent boxed-style choice is recorded user discretion, not an open determinism defect — the style condition's outcome depends on the drafter-chosen box width, so two drafters can pick different styles for one identical diagram; the user deferred making the choice deterministic on 2026-12-05, keeping 180 columns as the default ceiling, which only a width named in the conversation or the project's instructions replaces
type: gotcha
sources:
  - resource: change 2026-12-04-visualization-boxed-dag-nodes (2026-12-04) — closing-review omission nit in attestation.json: the deferral's only records were inside the merged change store; the decision itself in the acceptance-test evidence (Finding 2, a style-choice discretion on box width, recorded as a follow-up by user decision); durable entry added by change 2026-12-05-boxed-dag-followups (2026-12-05)
---

In `loom-workflow/skills/loom-visualization/templates/12-task-dependencies.md`
(template 12), the boxed-style condition takes the box width the drafter
chooses as an input: the boxed style applies when every description fits in
three lines at the box's width and each layer row fits within the width
ceiling, and a box may be as wide as its layer row allows. The condition's
outcome therefore depends on the drafter-chosen width — two drafters can
pick different styles for one identical diagram.

The user deferred making the choice deterministic on 2026-12-05. The
deferral was recorded only inside change 2026-12-04-visualization-boxed-dag-nodes'
store — the attestation's omission nit, and the acceptance-test evidence's
line recording Finding 2 (a style-choice discretion on box width) as a
follow-up by user decision — which is why this entry exists: the closing
review flagged that after merge the deferral is not findable by anyone who
next touches the style condition. The deferral keeps 180 display columns as
the default width ceiling; only a width the user names in the conversation or
in the project's instructions replaces it — the standing ≲72-column global
instruction does not automatically replace it.

**Why:** Without this record the width-dependent outcome reads as an
oversight: the next person to touch the style condition would either "fix" a
decision the user already made or re-litigate the 180-column default, and
the deferral itself would stay findable only inside a merged change's store —
the exact omission the closing review flagged.

**How to apply:** Someone touching template 12's style condition should
treat the width-dependent choice as recorded user discretion and ask the
user before "fixing" it (making the choice deterministic, or adding
width/grouping rules). Keep 180 display columns as the default ceiling
unless the conversation or the project names another width.