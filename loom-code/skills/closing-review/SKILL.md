---
name: closing-review
description: |
  Run closing review and generate an attestation. Use after Build completes or functional changes invalidate prior review evidence.
version: 1.5.0
---

# Closing review

Reviewer findings and generated evidence are written in English.
Every message to the user, including a relayed reviewer or acceptance-tester
result, is written in the user's conversation language, even on a turn with no
new user message, such as a background agent's completion or a resume after
compaction.

`closing-review` decides whether the completed functional content is ready. It produces
`docs/loom/<change-id>/attestation.json`; agents never edit that file by hand.

Work through §1–5 in order. Read each applicable procedure in full before its
trigger below; section numbers in procedures refer to this entry.

| Procedure | When to read | Instructions |
|---|---|---|
| absence-recovery | Whenever a required adversarial program, acceptance report or attestation is missing, including on re-entry | [Procedure](references/absence-recovery.md) |
| acceptance | Before §3, including skips and re-dispatch | [Procedure](references/acceptance.md) |
| convergence | Before the first review and before resuming or retrying any round | [Procedure](references/convergence.md) |
| dispatch | Before computing reviewer count or preparing packets in each round | [Procedure](references/reviewer-dispatch.md) |
| fixes | Before fixing a reviewer's finding, or leaving any important finding unfixed | [Procedure](references/fixes.md) |
| finalization | Before preparing the planned or final review input | [Procedure](references/finalization.md) |
| refusal | When finalization refuses, before retrying or routing a fix | [Procedure](references/refusal.md) |
| trunk-sync | When the trunk was updated after an attestation was committed, before anything else in this station | [Procedure](references/trunk-sync.md) |

## 1. Establish the content

When a factual contradiction could change a review conclusion, use
`loom-code:engineering-research` as needed; it returns evidence or uncertainty
and replaces no independent verification or missing execution evidence.

Resolve the branch base, read the confirmed intent and retained plan when present, and list the
cumulative diff. If only publication metadata changed and a matching
attestation already exists, call `loom-code:ship` in the same turn unless a
stated stop condition applies. Do not rerun `finalize-review`, except for
an extra review the user asks for under the finalization procedure: the evidence is
still valid and Ship owns the remaining work. A progress report naming Ship
does not complete this hand-off. When a Ship close-out lacks its required
acceptance test report, continue to §3 instead, commit the report and rerun
`finalize-review`, because the old attestation lacks any Acceptance status.

The default is the full flow: skip a step only when the user tells you to in
plain words (any step, or `acceptance-test`,
independent acceptance testing, formerly called "blind run"). A change that looks
narrow is no reason to skip; finalization decides that. Tell the user in one
line which step is skipped, append `skipped-by-instruction: <step> <YYYY-MM-DD>` to the plan's
`## Risks`, or to the intent's `## Constraints` when plan is absent or
skipped, and commit it before dependent checks and before reviewers read the
final digest, which it changes; a later commit is harmless only when the skip
sends the change to Ship unattested.

What each skip changes:

- `acceptance-test`: run no acceptance testing.
- `reviewers`: dispatch no reviewer and pass no `verdicts`.
- `adversarial`: omit the `adversarial` input.
- Any of `reviewers`, `adversarial` or `package-tests`: skip `finalize-review`
  and its early check, leave the change unattested, tell the user in one line that
  the PR will show `verification absent`, and hand the change to Ship.

Use the confirmed intent when spec or plan is skipped. Give reviewers and
testers the retained artifact paths and omitted steps; apply Acceptance
directly when spec is omitted, and use bounded task handoffs when plan is
omitted. Any downstream reference to a spec, plan or its sections applies
only when that artifact is retained; use the intent's Constraints for a
record otherwise assigned to plan Risks. Missing skipped artifacts require
no recovery; all retained verification still applies.

## 2. Compute review depth

Before every host-native dispatch, and for a second-vendor reviewer, the
station must resolve the model-and-effort
profile as the [shared dispatch profile](references/dispatch-profile.md)
defines and apply its result. `<loom-code>` (this plugin's
root) is `${CLAUDE_PLUGIN_ROOT}` on Claude Code; on any other host it is the
directory two levels above this SKILL.md.

On Antigravity CLI or OpenCode, map tool and agent names with
[`references/antigravity-tools.md`](references/antigravity-tools.md) or
[`references/opencode-tools.md`](references/opencode-tools.md).

Before dispatching reviewers in Round 1, run
`"<loom-code>/scripts/loom-python" --repair sync-trunk` from the change
worktree, before acceptance testing (§3), so that exercises the synced content.
Only when Build's package suite is still running, start §3 first and run it
after the suite has passed. Dispatch reviewers only on the first two results:

- `up to date`: continue.
- `WARN review.sync`: state the warning in the round report and continue.
- `content changed`: return to `loom-code:build` to re-run the complete package
  suite through `package-tests <change-id>` and the existing adversarial
  programs and kept cases, then start Round 1 again.
- `BLOCK review.sync`: return the change to Build.
- Any other result, including exit 2: report the printed message.

Before dispatching reviewers in any round, confirm on the current functional
content (a committed acceptance test report aside) that Build's hand-off reports the
complete package suite passing, unless the user skipped `package-tests`, and
every adversarial program and kept case passing, unless the user skipped `adversarial`; each
skip waives only its own check. When that hand-off reports a check failing, return the change to
Build and dispatch no reviewer. Reviewers read only content whose Build
mechanical checks passed; a suite still running has not passed.

For missing required items, suspend dispatch and follow absence recovery.

## 3. Run acceptance testing before reviewers

Unless the acceptance procedure exempts the change, finish acceptance testing
and commit its report before dispatching the first reviewers.

## 4. Dispatch reviewers within one bounded episode

Unless reviewers are skipped, a second vendor is selected by any of: the
standing fixed CLI, the per-change `ask` answer, a committed
`user-decided — second-vendor selection-confirmed: <vendor>` plan line, or a
direct user request naming an outside coding agent for the active code branch.
Written only on explicit user cancellation, `selection-confirmed: none` cancels
a standing fixed CLI for this change.

<!-- gate: review.external-dispatch -->
For a selected outside reviewer, read [the complete external-dispatch procedure](references/external-dispatch.md)
in full before any discovery, probe, dispatch or result validation. With no
selection, do not load that procedure or start external execution. Selection
never replaces independent incumbent review or accepted raw-result validation;
execution success alone supplies no verdict.
<!-- /gate -->

Apply the episode limits before dispatch. Stop at `NON_CONVERGENT` or
`EXECUTION_FAILED`. Return fixes to `loom-code:build` and repeat §2–4 on
the fixed content within the same limits.

Read these only when they apply, before preparing reviewer packets:

- [Which results need a reviewer confirmation](references/probe-evidence.md):
  an artifact is neither `.py` nor `.sh`, or its command runs `unittest`.
- [Native confirmations](references/native-confirmations.md): the handoff
  includes an existing completed Xcode result.

## 5. Finalize

Closing review dispatches no adversary and creates no adversarial program. It
passes the path and command of each program and reused test Build's hand-off names to
`finalize-review`, which executes it; do not record a claimed result. Resolve
any refusal before proceeding.

## Handoff

Report the reviewers, executed commands, functional digest, and unresolved
findings. When `finalize-review` is skipped, first complete the acceptance test
report as the end of the acceptance procedure says.
Report explicitly when the user cancelled a repo-fixed external reviewer for
this change.
