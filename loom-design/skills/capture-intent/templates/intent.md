# <title>
originator: <who>            # a person's name or "maintenance-loop"
kind: product | engineering
needs-design: yes | no — <reason>
evidence: [<paths>]          # optional; write-spec/review must read it
status: open                 # open | confirmed <date> | closed <date> — PR #<N> | withdrawn — <reason>; absent = open
intent_confirmed_sha: <sha7> # written at confirmation: `git hash-object` of this file WITHOUT the status: and pin lines
publication: automatic — authorized <YYYY-MM-DD> by <name> # optional; only after explicit user authorization
merge: automatic — authorized <YYYY-MM-DD> by <name> # optional; only after "yes, and merge once it passes"

## Problem
<present pain, who it affects, and consequence; no diagnosis or fix. product: no file paths, function/class identifiers, or script filenames>

## Proposed outcome
<wanted capability or state, how the result behaves with every branch, its condition and its result, and the expected file list; no UI placement or other implementation>

## Acceptance
1. <observable delivery outcomes, not scenarios or implementation; each line provable by independent acceptance testing>

## Constraints
- <already-fixed boundaries, not agent preferences>

## Value case
<optional; product beneficiary, urgency, and GO/NO-GO; omit obvious engineering value>

## Out of scope
- <excluded capabilities, actors, systems, or data; not deferred implementation tasks>

## Open questions
- <unresolved outcome or scope choice; delegate spec and engineering questions> # write `- none` when there are none
