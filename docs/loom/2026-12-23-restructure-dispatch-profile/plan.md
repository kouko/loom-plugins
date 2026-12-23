# Restructure the dispatch profile guidance — plan
intent: 2026-12-23-restructure-dispatch-profile@9aab10cdd
charter: 1.1

## Current State Evidence
- Forward: `loom-code/skills/build/SKILL.md` and `loom-code/skills/closing-review/SKILL.md` require `references/dispatch-profile.md` before every host-native dispatch; `write-plan/references/plan-simplicity.md` does too.
- Reverse: `loom-code/scripts/dispatch_profile.py` consumes the JSON the guide describes; `closing-review/references/convergence.md` tells review to feed conforming verdicts back.
- Error: `loom-code/skills/build/references/dispatch-profile.md` "After execution" holds failure kinds and escalation triggers, 342 of 871 words, read before anything has run.
- Data: `loom-code/scripts/dispatch_profile.py` returns `execution-succeeded` for a success without storing or changing anything.
- Boundary: `tests/test_skill_capability_boundaries.py` requires byte-identical station copies; `loom-code/tests/test_dispatch_profile_contract.py` compares the documented values with the resolver's.

## Task DAG

### Wave 1 — restructure and release

**W1-01 Dispatch guide in work order, failure rules read on failure**  after: none  acceptance: 1, 2, 3, 4, 5, 6, 7, 8
- Files: loom-code/skills/write-plan/references/, loom-code/skills/build/references/, loom-code/skills/closing-review/references/, loom-code/tests/, tests/test_skill_capability_boundaries.py, loom-code release files, derived manifests
- Test: A1 positive: first-read-under-522; negative: limit-still-read. A2 positive: work-order; negative: no-duplicate. A3 positive: failure-reads-rules; negative: no-early-redispatch. A4 positive: rejection-same; boundary: second-rejection-stops. A5 positive: count-passed; boundary: stop-at-two. A6 positive: success-no-call; negative: needs-revision-not-failure. A7 positive: mapped; negative: unmapped-listed. A8 positive: copies-identical; negative: missing-copy-fails.
- Risk: agent-decided: resolver unchanged; whole blocks move, only seams reworded; no new test module; counts are one-off checks. `test_dispatch_profile_contract.py`, `test_dispatch_profile_resolver.py`, `test_skill_capability_boundaries.py`, `test_review_convergence_contract.py` keep every pinned value, following moved text. Minor bump last.

## Simplicity check
- Whole-block moves instead of a rewrite — taken
- No new test module; extend the existing copy, documented-values, resolver and re-look tests to read both files — taken
- No separate rule map; the commit message lists reworded or removed sentences and acceptance testing checks the moved diff — taken

## Questions asked
① — what — 這樣對嗎？

## Risks
1. The trigger for the failure file can be narrower than its old readers; it must cover rejection, unsuccessful, non-conforming, incomplete and redispatched work, and work accepted first but later found wrong, and the adversary compares readers with the base.
2. agent-decided: host rejection moves to the same on-demand file, because it also happens only when a dispatch does not go as resolved.
3. agent-decided: feeding back a success ends, which the user confirmed; `convergence.md` keeps a conforming `NEEDS_REVISION` as a completed review that consumes no failed-reviewer retry.
4. agent-decided: three identical copies stay, because each station's references must resolve inside its own skill; the existing byte-identity test covers the new file too.
5. The redispatch limit of two and its count stay in the first read, since they bind before any redispatch.
6. Another session restructures write-spec and may take the next version; sync main and use the next free number. Complete suites must not run at the same time.
7. Close-out: the confirmation message said 「對」 means merging once review and checks pass; the user answered 「對」. Ask again if a line fails or acceptance testing touches user data.
8. Guidance, scripts and tests together must shrink in lines; added tests need at least as many lines removed.
