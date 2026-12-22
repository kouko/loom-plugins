---
name: ship
description: |
  Open or reuse a PR awaiting merge; verify checks. Use after closing-review, normally with a matching attestation, or when the user asks in any words to finish or merge the current branch.
version: 1.1.0
---

# Ship

`<loom-code>` is the plugin root, two levels above this SKILL.md.
Ship validates PR-opening state; it does not repeat functional verification.
It does not execute package tests or adversarial probes.
Write the PR body and every message to the user, including the decision
point ③ result and acceptance question, in the user's conversation language
when the host can establish it from the confirmed intent or active
conversation. Repository
conventions still govern committed artifacts. Internal PR-opening reports
remain English.

## 1. Confirm PR-opening authorization

When a factual gap could change a PR-opening decision, identify it and use
`loom-code:engineering-research` as needed; reuse adequate evidence directly.
Return findings or uncertainty to Ship within existing authorization. A missing
observed open PR or check success remains unknown; research does not supply
delivery proof or advance user decisions.

Read the intent and acceptance test report when one was required. A confirmed intent
with `publication: automatic — authorized <YYYY-MM-DD> by <name>` carries that
decision into Ship; do not ask again. Intent prose, status, or contract version
never implies authorization. A legacy intent without that machine-readable field
requires one decision to open the PR before anything leaves the machine.
The user may still explicitly stop opening the PR before the outward action.
On withdrawal, remove its `publication:` field immediately and commit that
withdrawal before another attempt to open the PR; an uncommitted revocation still
denies authorization. Observation never authorizes opening a PR or merge.
Small and engineering-only changes retain branch/PR policy regardless of
workflow simplification. An explicit local-only target permits local delivery
observation, never a claim that a PR awaits merge.

At entry, omit the prose steps the user told you to skip in plain words (spec,
plan, implementer, tdd, acceptance-test). Words that ask to skip independent acceptance testing —
"acceptance testing", or the step formerly called "blind run" — mean the
`acceptance-test` step. At station entry, keep the full flow unless the user
instructed a skip. Automatic narrow-change simplification belongs
to finalization and attestation validation. The default is the full flow:
skip a step only when the user tells you
to in plain words, then tell the user in one line which step is skipped and
continue. When you honour such a skip, write it straight into the PR body's
`Skipped by instruction:` line (PR text procedure); Ship only reads the intent's and plan's
`skipped-by-instruction:` lines and leaves both unchanged, because each
is functional content and an appended line would make the attestation stale.

## Recovery procedures

Before handling a failure or exceptional cleanup state, select its matching
row and read that procedure in full before taking action. These procedures
do not grant operation authorization or override a host refusal. When no
row applies, report the missing condition and stop automatic recovery.

| Recovery | Trigger | Full procedure |
|---|---|---|
| connectivity | A connection failure in a Ship operation or CI observation | [Procedure](references/connectivity-recovery.md) |
| cleanup | A post-merge BLOCK, an unsynced trunk, or cleanup of previously merged changes | [Procedure](references/cleanup-recovery.md) |

## Ship procedures

Read and follow each applicable procedure in full before its action.
For publication, prepare and validate the text, open or reuse the PR once,
then observe CI. Stop on blockers and report unresolved state. To inspect CI
or merge an existing PR, start at the matching row without redrafting the PR.
Opening a PR never authorizes merge. Wait for explicit maintainer acceptance
at decision point ③ before merging, unless a close-out request stands as the
land procedure defines it. Verify delivery before claiming success.

| Procedure | When to read | Guide |
|---|---|---|
| draft | Before composing or changing PR text and checking it for publication | [Prepare PR text](references/draft.md) |
| open | Before opening or reusing the PR, including protection checks | [Open once](references/open.md) |
| ci | When observing checks or handling failures | [Observe and repair CI](references/ci.md) |
| land | After checks pass, before asking for acceptance or acting on it | [Acceptance and merge](references/land.md) |
| delivery | Before reporting delivery, inspecting partial publication or following up after merge | [Handoff](references/delivery.md) |
| close-out | As soon as the maintainer's message is a close-out request, judged by intent as the land procedure defines, before any other row | [Close out in one request](references/close-out.md) |

For PR risk disclosure, read the [one-way door criteria](references/one-way-door.md).
