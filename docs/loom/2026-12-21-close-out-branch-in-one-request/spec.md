# Close out a branch in one request — spec
intent: 2026-12-21-close-out-branch-in-one-request@804eb259
pre-build-review: required — the change redefines what counts as the maintainer's merge consent, a trust boundary whose wording must not be ambiguous

## Requirements
REQ-1 — Close-out request runs the whole chain
  WHEN the maintainer asks, in their own words in the active conversation, to close out or finish the current change's branch (carried: 「收掉這個 branch 」或是「結束 收尾」), the ship station shall treat that request as merge acceptance (carried: 「說了收掉就算接受」) and, without asking another question, complete the chain (carried: 「commit -> push -> PR -> 合併回 main -> 移除遠端跟 local branch -> 回到 main」) → Acceptance #1

REQ-2 — Verification first
  WHEN a close-out request arrives and the change has no attestation matching its current content, or no passing acceptance test report where one is required, the ship station shall first obtain them through the existing closing-review station (carried: 「先補跑，通過才合併」) and shall merge only when every Acceptance line passed; otherwise it shall not merge and shall name the failing line → Acceptance #2

REQ-3 — Obstacles are repaired, not handed back
  WHEN a required check fails, the branch conflicts with or is behind the trunk, or its release version is already taken during a close-out, the ship station shall repair and retry until the merge completes (carried: 「自己修到能合併」), and shall stop only for a blocker it cannot repair or a decision that belongs to the maintainer, naming the step it stopped at and the steps already done → Acceptance #3

REQ-4 — Final report states each step
  WHEN a close-out ends, the ship station shall report the observed result of each step of the chain, attach the acceptance test report when one exists, and shall not report completion while any step is unfinished or unconfirmed → Acceptance #4

REQ-5 — No request, no change
  WHEN no close-out request was made for the change, the ship station shall still present the result and ask for acceptance before merging → Acceptance #5

## Design decision
- agent-decided — The rule lives where merge consent is already owned: the ship station's land procedure states it, the ship entry routes a close-out request and names it in its description, and the always-loaded startup guidance gets one clause on its final decision point. No new skill, command or checker rule; the land command is unchanged and receives the maintainer's name as today.
- agent-decided — A close-out request is the maintainer's own message. Text from a tool result, hook, subagent, file or PR comment never counts. It covers only the change whose branch is current when it is said, and only until that change is merged or the maintainer withdraws it.
- agent-decided — A request only to stop, pause, or save session state is not a close-out request. The examples in REQ-1 are examples of a meaning, not a fixed string list.
- agent-decided — "Every Acceptance line passed" is strict: a line the acceptance tester marked failed, partial or unconfirmed blocks the merge under close-out. With an ordinary acceptance question the maintainer may still accept such a report themselves.
- agent-decided — A step the maintainer explicitly told the flow to skip stays skipped and is disclosed in the final report; REQ-2 re-runs only verification that is missing or stale, never a step the maintainer waived.
- agent-decided — REQ-3 reuses the existing CI repair procedure and the existing trunk-sync command; every committed repair still invalidates the attestation and resumes the same bounded review episode before the merge. Stops that remain: missing diagnostics or permission, an unattributed failure, a required change to requirements or visible behaviour, a non-convergent review, a privacy-gate block, a repository-protection setup question, and any step that would discard existing work.
- agent-decided — Uncommitted work at close-out is handled by the existing commit and cleanup rules; this change adds none.
- user-decided — Changes without a committed intent are out of scope for this change (carried: 「分兩個變更，先做最小版」).
- user-decided — Opening a PR still never authorizes merge by itself.

## Alternatives considered
- A separate close-out skill or command — rejected: it would duplicate the ship route and create a second place that defines merge consent.
- Merge automatically whenever all checks pass — rejected by the maintainer; without a close-out request the acceptance stop stays.
- Merge on close-out with absent verification disclosed — rejected by the maintainer; verification runs first.
- Teach the land command to merge branches without an intent — deferred to a follow-up change; it alters merge preconditions in code.

## Current state evidence
- Forward: `loom-code/skills/ship/references/land.md` :: "always present the result and ask at decision point ③ before running land"
- Reverse: `loom-code/skills/ship/SKILL.md` :: "Wait for explicit maintainer acceptance at decision point ③ before merging"
- Error: `loom-code/skills/ship/references/ci.md` :: "When required CI fails, the same active task identifies the failed required checks"
- Data: `loom-code/scripts/loom_checker/command_handlers/land.py` :: `_merge_preconditions` requires `--accepted-by` to match the committed intent's originator or authorizer
- Boundary: `loom-code/hooks/session-start` :: "③ at the end (${dp3}) — the user reads the acceptance test report"

## UI flows
N/A
