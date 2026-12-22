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

## 1. Establish the content

When a factual contradiction could change a review conclusion, identify the
pending decision and use `loom-code:engineering-research` as needed; adequate
evidence needs no new study. Return findings or uncertainty to review without
editing artifacts, replacing independent verification or creating missing
execution evidence; preserve scope and user decisions.

Resolve the branch base, read the confirmed intent and retained plan when present, and list the
cumulative diff. If only publication metadata changed and a matching
attestation already exists, call `loom-code:ship` in the same turn unless a
stated stop condition applies. Do not rerun `finalize-review`: the evidence is
still valid and Ship owns the remaining work. A progress report naming Ship
does not complete this hand-off. When a Ship close-out lacks its required
acceptance test report, continue to §3 instead, commit the report and rerun
`finalize-review`, because the old attestation lacks any Acceptance status.

At entry, omit any step the user told you to skip in plain words. Words that ask to skip independent acceptance testing —
"acceptance testing", or the step formerly called "blind run" — mean the
`acceptance-test` step. At station entry, keep the full flow unless the user
instructed a skip. Automatic narrow-change simplification belongs
to finalization and attestation validation. The default is the full
flow: skip a step only when the user
tells you to in plain words, then tell the user in one line which step is
skipped and continue. When you honour such a skip, append one line
`skipped-by-instruction: <step> <YYYY-MM-DD>` to the plan's `## Risks` section,
or the intent's `## Constraints` section when plan is absent or skipped, and commit it
before dependent checks. Commit that line before reviewers read the final digest,
because it changes the digest; a later commit is harmless only when the skip
sends the change to Ship unattested (§5).

## 2. Compute review depth

Use the confirmed intent when spec or plan is skipped. Give reviewers and
testers the retained artifact paths and omitted steps; apply Acceptance
directly when spec is omitted, and use bounded task handoffs when plan is
omitted. Any downstream reference to a spec, plan or its sections applies
only when that artifact is retained; use the intent's Constraints for a
record otherwise assigned to plan Risks. Missing skipped artifacts require
no recovery; all retained verification still applies.

Before every host-native dispatch, the station must resolve the model-and-effort
profile as the [shared dispatch profile](references/dispatch-profile.md)
defines and apply its result. Repeat this resolution for every reviewer,
second-vendor reviewer, and acceptance tester dispatch. `<loom-code>` (this plugin's
root) is `${CLAUDE_PLUGIN_ROOT}` on Claude Code; on any other host it is the
directory two levels above this SKILL.md.

On Antigravity CLI or OpenCode, map tool and agent names with
[`references/antigravity-tools.md`](references/antigravity-tools.md) or
[`references/opencode-tools.md`](references/opencode-tools.md).

Before dispatching reviewers in Round 1, run
`"<loom-code>/scripts/loom-python" --repair sync-trunk` from the change
worktree. When it reports `up to date`, continue. When it reports
`content changed`, dispatch no reviewer and return to `loom-code:build` to re-run the
complete package suite through `package-tests <change-id>` and the existing adversarial programs, then start
Round 1 again. When it prints `WARN review.sync`, state the warning in the
round report and continue. When it prints `BLOCK review.sync`, dispatch no
reviewer and return the change to Build. Any other result, including exit 2,
dispatches no reviewer and reports the printed message. Run it before
acceptance testing (§3), so acceptance testing exercises the synced content.

Before dispatching reviewers in any round, confirm on the current functional
content (a committed acceptance test report aside) that Build's hand-off reports the
complete package suite passing or `package-tests` is skipped by the user's plain-words
instruction, and that it
reports every adversarial program passing or `adversarial` is skipped by the user's
plain-words instruction, each
skip waiving only its own check. When that hand-off reports a check failing, return the change to
Build and dispatch no reviewer. Reviewers read only content whose Build
mechanical checks passed.

For missing required items, suspend dispatch and follow absence recovery.
Stop for an unanswered decision, failed recovery or exhausted entry limit.

## 3. Run acceptance testing before reviewers

Read each applicable procedure in full before its trigger below. Section
numbers in procedures refer to this entry. Resolve dispatch profiles for
testers and reviewers as required in §2.

| Procedure | When to read | Instructions |
|---|---|---|
| absence-recovery | Whenever a required adversarial program, acceptance report or attestation is missing, including on re-entry | [Procedure](references/absence-recovery.md) |
| acceptance | Before deciding whether to run acceptance testing, including skips and re-dispatch | [Procedure](references/acceptance.md) |
| convergence | Before the first review and before resuming or retrying any round | [Procedure](references/convergence.md) |
| dispatch | Before computing reviewer count, choosing vendors or preparing packets in each round, including skips | [Procedure](references/reviewer-dispatch.md) |
| fixes | Before any fix for review or acceptance findings | [Procedure](references/fixes.md) |
| graduation | When Build hands off committed probe programs, before finalization | [Procedure](references/graduation.md) |
| finalization | Before preparing finalization input or handling a skipped prerequisite | [Procedure](references/finalization.md) |
| refusal | When finalization refuses, before retrying or routing a fix | [Procedure](references/refusal.md) |

When acceptance testing is needed, finish it and commit its report (§3) before
dispatching the first reviewers. Use the [report format](references/acceptance-test-report.md)
for independent testing. Then apply the convergence and dispatch procedures
with the [CLI result guide](references/cli-results.md) and
[review lenses](references/lenses.md).

For text probes, read [the runner and Swift evidence requirements](references/probe-evidence.md)
before preparing reviewer packets.

When the handoff includes an existing completed Xcode result, read
[the complete native-confirmation procedure](references/native-confirmations.md)
in full before assembling reviewer packets or finalization inputs. Known
negative, incomplete or unsupported native results cannot fall back to text
confirmation. Without a native result, do not load that procedure.

<!-- gate: review.external-dispatch -->
For a selected outside reviewer, read [the complete external-dispatch procedure](references/external-dispatch.md)
in full before any discovery, probe, dispatch or result validation. With no
selection, do not load that procedure or start external execution. Selection
never replaces explicit authorization, independent incumbent review or accepted
raw-result validation; execution success alone supplies no verdict. Preserve
fresh authorization for every repeat outside execution; never silently retry.
<!-- /gate -->

## 4. Converge within one bounded episode

Apply the episode limits before dispatch. Stop at `NON_CONVERGENT` or
`EXECUTION_FAILED`. Return fixes to `loom-code:build` and repeat §2–4 on
the fixed content within the same limits.

## 5. Finalize

Closing review dispatches no adversary and creates no adversarial program.
Build commits the adversarial programs, and its hand-off names each program's
path and command; §5 passes them to `finalize-review`. Do not record a claimed
result; finalization executes them. When `adversarial` is skipped by the user's plain-words
instruction, Build hands
off no adversarial program and §5 omits the `adversarial` input.

Once permitted, finalize and hand off to Ship in this turn unless a stop
condition applies. Resolve any refusal before proceeding.

## Handoff

Report the reviewers, executed commands, functional digest, and unresolved
findings. Also report every finding of severity `important` or worse
dismissed after the acceptance tester's last dispatch, with its reason. On
PASS, hand the matching attestation to `loom-code:ship`.
