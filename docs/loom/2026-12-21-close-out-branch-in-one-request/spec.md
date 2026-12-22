# Close out a branch in one request — spec
intent: 2026-12-21-close-out-branch-in-one-request@2b0d0b46
pre-build-review: required — the change redefines what counts as the maintainer's merge consent, a trust boundary whose wording must not be ambiguous

## Requirements
REQ-1 — A registered phrase runs the whole chain
  WHEN the maintainer types, in the active conversation, a phrase their own repository or user-level instructions register as a close-out request (carried: 「收掉這個 branch 」或是「結束 收尾」), the ship station shall treat it as merge acceptance (carried: 「說了收掉就算接受」) and, without asking another question unless REQ-3, REQ-6 or a report disclosure stops it, complete the chain (carried: 「commit -> push -> PR -> 合併回 main -> 移除遠端跟 local branch -> 回到 main」) → Acceptance #1

REQ-2 — Verification first
  WHEN a close-out request arrives and verification for the current content is absent or stale, the ship station shall first obtain it through the closing-review station (carried: 「先補跑，通過才合併」) and merge only once it is valid → Acceptance #2

REQ-3 — Obstacles are repaired, not handed back
  WHEN a required check fails, the branch conflicts with or is behind the trunk, or its release version is already taken during a close-out, the ship station shall repair and retry until the merge completes (carried: 「自己修到能合併」), and shall stop only for a blocker it cannot repair or a decision that belongs to the maintainer, naming the step it stopped at and the steps already done → Acceptance #3

REQ-4 — Final report states each step
  WHEN a close-out ends, the ship station shall report the observed result of each step, attach the acceptance test report when one exists, and not report completion while any step is unfinished or unconfirmed; the return to the trunk counts only when the executor switched to the trunk and confirmed that it contains the merge → Acceptance #4

REQ-5 — Without a registered phrase nothing changes
  WHEN no registered phrase was typed for the change, the ship station shall present the result and ask for acceptance before merging, a message such as "merge it" given before that question included, and `land` without `--close-out` shall reach the same decision, by the same steps, as before this change → Acceptance #5

REQ-6 — Land refuses an unpassed close-out
  WHEN `land` runs with `--close-out`, it shall refuse the merge and name the blocker unless verification is `valid` and, where a report is committed, the attestation records at least one Acceptance status and every one is `works`; it shall also refuse when the spec defines a UI flow, or when no report is committed and neither a committed `skipped-by-instruction: acceptance-test` line nor the narrow-change automatic skip applies → Acceptance #6

## Design decision
- user-decided — Scope was reduced on 2026-12-22 after three review episodes: the merge-time guarantee against a checkout switched while land runs is dropped, and ordinary land, `pr-floor`, attestation validation, probe counting and the report-table reader return to their state on main. All new behaviour sits behind a registered phrase and `--close-out`.
- user-decided — Only a registered phrase is a close-out request. The plugin names no phrase itself; this repository's AGENTS.md registers the maintainer's two, and adding them to their personal settings, outside this repository, follows the release. A maintainer who registered none sees no change.
- user-decided — The block is enforced by the land command (PRINCIPLES.md "Won't do": prose-only gates), which reads recorded facts only: verification status, recorded Acceptance statuses, the committed skip line, the narrow-change skip and the spec's UI flows. It never reads the report's Markdown. The executor reads the report's existing-data and open-questions sections and stops to ask when either discloses something.
- user-decided — The attestation format is unchanged, so a report omitted because every line was settled mechanically reads the same as a missing one and the close-out asks once.
- user-decided — A finding that needs a rare failure to occur is listed for the maintainer, not coded against.
- agent-decided — The close-out check is one additive branch in land, after acceptance and the existing verification computation, before the PR lookup. It calls existing helpers with their existing signatures.
- agent-decided — A phrase counts only when the maintainer's own typed message in this conversation uses the registered wording to ask that the current change be closed out now, with no condition or limit on merging. Anything else, a paraphrase or relayed text included, asks as usual; so does a request whose original message cannot be confirmed after context compaction. It stands until the merge, a withdrawal or a refusal that spends it; work the maintainer adds afterwards needs a new request.
- agent-decided — A phrase typed while tasks of the plan are unfinished does not merge: the station names them and stops. On the trunk or a branch without a committed intent the rule does not apply.
- agent-decided — Two refusal classes. `verification absent` or `stale` returns to closing-review with the request kept; if closing-review ends without valid verification, or land repeats the refusal for the same HEAD, stop as a REQ-3 blocker. Any other `close-out refused:` reason, or a report disclosure, spends the request and asks the acceptance question about that blocker; an affirmative answer, a registered phrase included, is ordinary acceptance and land then runs without `--close-out`. Every other land refusal is an obstacle under REQ-3.
- agent-decided — The chain learns the verification status from what `open-pr` already prints, with land's refusal as the backstop; no other command changes.
- agent-decided — A close-out request also decides opening the PR for an intent without recorded publication authorization, because the chain includes the PR.
- user-decided — Changes without a committed intent are out of scope (carried: 「分兩個變更，先做最小版」). Opening a PR still never authorizes a merge.

## Accepted limits
- A checkout switched while land runs is not specially guarded, as on main.
- A report table with an added column can be read from the wrong cell, as on main.
- A git read that fails after the same read succeeded in one land run can still take the permissive narrow-change answer.

## Alternatives considered
- Hardening every merge path against a moving checkout — built, then removed: about 60% of the code, it changed ordinary merges nobody asked to change, and it did not converge in review.
- Treating any request to finish or merge the branch as close-out — rejected: it silently removes the acceptance stop for people who never asked for that.
- Prose-only gate — rejected by the maintainer.
- Merge automatically whenever all checks pass — rejected by the maintainer.

## Current state evidence
- Forward: `loom-code/skills/ship/references/land.md` :: the land procedure owns merge consent
- Reverse: `loom-code/skills/ship/SKILL.md` :: the entry routes each procedure and waits for acceptance
- Error: `loom-code/skills/ship/references/ci.md` :: "When required CI fails, the same active task identifies the failed required checks"
- Data: `loom-code/scripts/loom_checker/command_handlers/land.py` :: `_merge_preconditions` computes `verification_status` and only discloses it after the merge
- Boundary: `loom-code/hooks/session-start` :: "③ at the end (${dp3}) — the user reads the acceptance test report"

## UI flows
N/A
