---
name: ship
description: |
  Open or reuse a PR awaiting merge; verify checks. Use after closing-review, normally with a matching attestation, or when asked to finish or merge.
version: 1.1.0
---

# Ship

`<loom-code>` is the plugin root, two levels above this SKILL.md.
Ship validates PR-opening state; it does not repeat functional verification,
package tests or adversarial probes.
Write the PR body and every message to the user, including the decision
point ③ result and acceptance question, in the user's conversation language
when the host can establish it from the confirmed intent or active
conversation. Repository
conventions still govern committed artifacts. Internal PR-opening reports
remain English.

## Recovery procedures

Before handling a failure or exceptional cleanup state, read its matching row's
procedure in full. These procedures never authorize operations or override a
host refusal. When no row applies, report the missing condition and stop
automatic recovery.

| Recovery | Trigger | Full procedure |
|---|---|---|
| connectivity | A connection failure in a Ship operation or CI observation | [Procedure](references/connectivity-recovery.md) |
| cleanup | A post-merge BLOCK, an unsynced trunk, or cleanup of previously merged changes | [Procedure](references/cleanup-recovery.md) |
| trunk-update | A merge refused because the branch is behind the trunk, a trunk conflict only in release version numbers or the changelog, or a release version already taken | Trunk-sync procedure of `loom-code:closing-review` |

## 1. Confirm PR-opening authorization

When the maintainer's message may ask to finish or merge the change, or the
intent records `automatic, then merge`, first apply the `close-out` row below;
a close-out request also decides opening the PR.

When a factual gap could change a PR-opening decision, use
`loom-code:engineering-research`; its evidence supplies no delivery proof,
authorization or user decision. An unobserved open PR or check success stays
unknown.

Read the intent and any required acceptance test report. A confirmed intent
with `publication: automatic — authorized <YYYY-MM-DD> by <name>` carries that
decision; do not ask again. `automatic, then merge — authorized …`
also carries the merge decision. Intent prose, status, or contract version
never implies authorization. An intent without that field requires one decision
to open the PR before anything leaves the machine.

The user may explicitly withdraw automatic publication: immediately remove that
field and commit before another attempt to publish or merge.
Withdrawing only the merge is itself the confirmation of this edit: immediately
return the field to `automatic`, recompute `intent_confirmed_sha:` with the
command in `loom-code:build`, and commit the intent alone as
`docs(loom): intent <change-id> confirmed` with its `needs-design:` line verbatim
in the body. Do not ask to reconfirm; change nothing else, because requirement
edits still need the user's confirmation. Before publishing, merging or asking
for acceptance again, renew the evidence through `loom-code:closing-review`; this
wording-only reconfirmation keeps its review rounds. An uncommitted revocation
still denies authorization.

Small and engineering-only changes retain branch/PR policy. An explicit
local-only target permits local delivery observation, never a claim that a PR
awaits merge.

The default is the full flow: skip a step only when the user tells you to in
plain words (spec, plan, implementer, tdd, or `acceptance-test`,
independent acceptance testing, formerly called "blind run"). A change that
looks narrow is no reason to skip; finalization decides that. Tell the user in
one line which step is skipped and write it into the PR body's
`Skipped by instruction:` line (`draft` procedure). Leave the intent's and
plan's `skipped-by-instruction:` lines unchanged: editing that functional
content would make the attestation stale.

## Ship procedures

Read and follow each applicable procedure in full before its action.
For publication, complete §1, prepare and validate the text, open or reuse the
PR once, then observe CI. Stop on blockers and report unresolved state. To
inspect CI or merge an existing PR, after §1, start at the matching row without redrafting.
Before merging, wait for explicit maintainer acceptance (③) or a standing
close-out request; the `land` procedure defines both.
Verify delivery before claiming success.

For PR risk disclosure, read the [one-way door criteria](references/one-way-door.md).
To tell the user or the PR what was delivered, use the
[result message format](references/result-message.md).

| Procedure | When to read | Guide |
|---|---|---|
| close-out | As soon as a close-out request stands, in a message or the intent, as the land procedure defines, before any other row | [Close out in one request](references/close-out.md) |
| draft | Before composing or changing PR text and checking it for publication | [Prepare PR text](references/draft.md) |
| open | Before opening or reusing the PR, including protection checks | [Open once](references/open.md) |
| ci | When observing checks or handling failures | [Observe and repair CI](references/ci.md) |
| land | After checks pass, before asking for acceptance or acting on it | [Acceptance and merge](references/land.md) |
| delivery | Before reporting delivery, inspecting partial publication or following up after merge | [Handoff](references/delivery.md) |
