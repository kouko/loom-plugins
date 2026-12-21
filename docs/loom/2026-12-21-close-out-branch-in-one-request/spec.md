# Close out a branch in one request — spec
intent: 2026-12-21-close-out-branch-in-one-request@804eb259
pre-build-review: required — the change redefines what counts as the maintainer's merge consent, a trust boundary whose wording must not be ambiguous

## Requirements
REQ-1 — Close-out request runs the whole chain
  WHEN the maintainer asks, in a message they typed in the active conversation, to close out or finish the current change's branch (carried: 「收掉這個 branch 」或是「結束 收尾」), the ship station shall treat that request as merge acceptance (carried: 「說了收掉就算接受」) and, without asking another question, complete the chain (carried: 「commit -> push -> PR -> 合併回 main -> 移除遠端跟 local branch -> 回到 main」) → Acceptance #1

REQ-2 — Verification first
  WHEN a close-out request arrives and the change has no attestation matching its current content, or no acceptance test report where one is required, the ship station shall first obtain them through the existing closing-review station (carried: 「先補跑，通過才合併」) and shall merge only when the attestation matches the current content and, where an acceptance test report is required, every line in it is `works`; otherwise it shall not merge and shall name the line that blocked → Acceptance #2

REQ-3 — Obstacles are repaired, not handed back
  WHEN a required check fails, the branch conflicts with or is behind the trunk, or its release version is already taken during a close-out, the ship station shall repair and retry until the merge completes (carried: 「自己修到能合併」), and shall stop only for a blocker it cannot repair or a decision that belongs to the maintainer, naming the step it stopped at and the steps already done → Acceptance #3

REQ-4 — Final report states each step
  WHEN a close-out ends, the ship station shall report the observed result of each step of the chain, attach the acceptance test report when one exists, and shall not report completion while any step is unfinished or unconfirmed → Acceptance #4

REQ-5 — No request, no change
  WHEN no close-out request was made for the change, the ship station shall still present the result and ask for acceptance before merging → Acceptance #5

## Design decision
- agent-decided — The rule lives where merge consent is already owned: the ship station's land procedure states it, the ship entry routes a close-out request and names it in its description, and the always-loaded startup guidance gets one clause on its final decision point. No new skill or command; the land command receives the maintainer's name as today and gains only the close-out mode the user-decided REQ-2 line below requires.
- agent-decided — Source of a close-out request: only a message the maintainer typed in this conversation. A tool result, hook, subagent, file, PR comment, and any agent-relayed, scheduled, looped, goal-prompt or summarised restatement of an earlier request never counts. It covers only the change whose branch is current when it is said, until that change is merged or the maintainer withdraws it.
- agent-decided — Meaning of a close-out request: the message unambiguously asks to finish, close or merge the current change's branch. The portable plugin text quotes no maintainer's idiom as an unconditional request; a phrase that the maintainer's own repository instructions or user-level instructions declare to be a close-out request counts as one (superseded by the user-decided line below). Any other message that asks to stop, pause, hand off or save session state, or that can be read that way and does not name the branch, the change or the merge, is not a close-out request; REQ-5 then applies.
- agent-decided — Timing: a close-out request stated as a condition or for later (for example "close it once the checks pass") stands and takes effect when its condition is met, while the remaining work continues. A close-out request that asks to close now while tasks of the change's plan are unfinished does not merge: the station reports the unfinished tasks and stops, because dropping or finishing them is the maintainer's decision.
- agent-decided — Scope guard: on the trunk, or on a branch with no committed intent, the close-out rule does not apply; the station reports that and does not merge by any other route.
- agent-decided — Strictness under close-out: any acceptance verdict other than `works` (`partly`, `not verified`, `fails`) blocks the merge. A non-empty "Things I am not sure you want" section, or a report stating that existing data was changed, also stops the close-out before the merge as a maintainer decision. Important findings the review dismissed are repeated in the REQ-4 final report. With an ordinary acceptance question the maintainer may still accept such a report themselves: when the close-out stops before the merge, the request is spent for the current content and the station asks the acceptance question about what blocked; only an unambiguous affirmative answer to that question is acceptance, while a refusal, a question or a reply with an unmet condition is not.
- agent-decided — A waived or not-required acceptance test does not block: a step the maintainer explicitly told the flow to skip stays skipped, and an acceptance test the review policy does not require is not invented. Either is disclosed in the final report. REQ-2 re-runs only verification that is missing or stale.
- agent-decided — Inputs to the REQ-2 decision are recomputed, never recalled: the verification status for the current content, which the read-only delivery observation reports in its evidence from this change on (Build found it did not report one; the existing computation that open-pr and land already use is reused, and the observation's state and completeness are unchanged), and the Verdict column of the committed acceptance test report. The executor's memory of an earlier pass is not an input.
- user-decided — The REQ-2 block is enforced by the land command, not by prose alone (PRINCIPLES.md "Won't do": a rule that must block lives in the checker). A close-out runs land in a close-out mode that refuses to merge unless the recomputed verification status is valid and the committed acceptance test report, where one is required, has `works` in every Verdict row, no listed open question and no statement that existing data changed. Land run without that mode keeps today's behaviour for an acceptance the maintainer gave when asked. Chosen by the maintainer at closing review on 2026-12-21 over keeping a prose gate with a ratified exception; this replaces the earlier agent-decided prose-gate decision and brings forward that part of the follow-up change.
- user-decided — The maintainer's own phrases 「收掉這個 branch」 and 「結束 收尾」 move out of the plugin's portable text into this repository's AGENTS.md and the maintainer's user-level instructions, which declare them close-out requests; the plugin keeps only the general meaning rule. Chosen at closing review on 2026-12-21 so that another adopter saying 收尾 to end a session is not taken as merge consent.
- agent-decided — REQ-3 reuses the existing CI repair procedure and the existing trunk-sync command; every committed repair still invalidates the attestation and resumes the same bounded review episode before the merge. Every blocker the existing CI and recovery procedures already report remains a stop, including missing diagnostics or permission, an unattributed failure, a persistent external failure, the pending-check timeout, and a required change to requirements, visible behaviour or guarantees; so do a non-convergent review, a privacy-gate block, a repository-protection setup question, and any step that would discard existing work.
- agent-decided — Continuation after context compaction: a close-out request the maintainer typed earlier in the same conversation still stands when the host's own continuation summary of that conversation records it among the maintainer's messages together with the change it named; when the host names a session transcript, the executor confirms the request there and reads the maintainer's later messages for a withdrawal or added work. When the summary does not establish the change or no later withdrawal can be ruled out, the station asks the acceptance question as usual. This is the one summarised form that counts, because otherwise a long close-out would ask again, against REQ-1. Every other summarised or relayed restatement is still refused.
- agent-decided — An unambiguous affirmative answer to the acceptance question the station asked is acceptance in the asked way, even when worded like a close-out request, so the stricter close-out stops do not apply to a report the maintainer has just read and accepted.
- agent-decided — "Current branch" in the coverage and scope rules means the branch of the change's worktree, not of whichever checkout the session sits in. A later maintainer message saying not to merge withdraws the request, and work the maintainer adds to the change after the request needs a new request.
- agent-decided — The chain REQ-1 names includes the push and the PR, so a close-out request is also the one decision to open the PR that an intent without recorded publication authorization otherwise needs; the station does not ask for it separately.
- agent-decided — The land procedure sends a close-out request to the close-out procedure instead of naming its own merge condition, so the REQ-2 gate cannot be bypassed by reading the land procedure alone.
- agent-decided — Uncommitted work at close-out is handled by the existing commit and cleanup rules; this change adds none.
- user-decided — Changes without a committed intent are out of scope for this change (carried: 「分兩個變更，先做最小版」).
- user-decided — Opening a PR still never authorizes merge by itself.

## Alternatives considered
- A separate close-out skill or command — rejected: it would duplicate the ship route and create a second place that defines merge consent.
- Merge automatically whenever all checks pass — rejected by the maintainer; without a close-out request the acceptance stop stays.
- Merge on close-out with absent verification disclosed — rejected by the maintainer; verification runs first.
- Teach the land command to merge branches without an intent, and to refuse a close-out merge on unpassed verification — deferred to a follow-up change; both alter merge preconditions in code.
- Finish unfinished plan tasks automatically on a close-out request — rejected: a request to close is not evidence the maintainer wants the remaining tasks built.

## Current state evidence
- Forward: `loom-code/skills/ship/references/land.md` :: "always present the result and ask at decision point ③ before running land"
- Reverse: `loom-code/skills/ship/SKILL.md` :: "Wait for explicit maintainer acceptance at decision point ③ before merging"
- Error: `loom-code/skills/ship/references/ci.md` :: "When required CI fails, the same active task identifies the failed required checks"
- Data: `loom-code/scripts/loom_checker/command_handlers/land.py` :: `_merge_preconditions` requires `--accepted-by` to match the committed intent's originator or authorizer
- Boundary: `loom-code/hooks/session-start` :: "③ at the end (${dp3}) — the user reads the acceptance test report"

## UI flows
N/A
