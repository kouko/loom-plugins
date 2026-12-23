---
name: external-review
description: |
  Execute one consented independent review through an outside coding-agent CLI with an explicit model and effort. The calling review skill keeps its own criteria and verdict checks.
version: 1.0.0
---

# External Review

Use this named skill when an owning Loom review skill needs an outside coding
agent. The owning skill supplies the task packet, keeps its incumbent review,
validates the returned review against its own criteria, and reports a failed
outside leg separately.

`<loom-code>` is `${CLAUDE_PLUGIN_ROOT}` on Claude Code; on any other host it
is the directory two levels above this SKILL.md.

## Read the executor's procedure

Before disclosure or authorization, read the selected executor's procedure
in full. Use its filesystem limits, selection rules, execution settings,
diagnostics and evidence requirements throughout the review. If the executor
is unclear or unlisted, return to the owner for a choice before proceeding.

| Tool | Executor | Instructions |
|---|---|---|
| Codex | `codex` | [Procedure](references/codex.md) |
| Claude Code | `claude` | [Procedure](references/claude.md) |
| Antigravity | `agy` | [Procedure](references/agy.md) |

## Disclose

Show cost, vendor data transfer, the actual filesystem limits, and local CLI
execution before discovery, probe or dispatch. CLI startup and caches may write
files outside the root even when model tools are restricted.

Continue in the same active turn after disclosure for a clear direct request,
through discovery, preflight, execution and the owning review's result validation.
Reuse the existing authorization instead of waiting for another user answer.
Do not end the turn at disclosure or ask whether to send the scoped material.
Report a required second user answer as failed uninterrupted-execution acceptance,
even when the host requires that answer before execution.
Cancellation, ambiguity and material scope expansion still follow the choice
rules below; this continuation rule grants no additional access or retry.

Keep the consent record distinct from host execution approval; it does not
grant that approval. Carry the original user request, exact review target,
destination vendor and minimized packet scope into any required narrowly scoped
host execution request through the host's existing request mechanism. Respect
the host's decision.
Report an actual host refusal as an incomplete review and preserve the refusal
instead of attempting a bypass.

## Authorize

A direct user request with the final selected executor and an unambiguous
active review target authorizes one bounded review without a second yes/no
checkpoint. The owning review flow interprets the full request, including
refusals and corrections, and records its final authorized executor and target.

Otherwise a separate accepted selection is required. The owning flow withholds
approval when the full request cancels, replaces, or leaves the choice
ambiguous, and routes ambiguous requests to its choice point before setting
`approved`. A provider or review target that cannot be determined from the
direct request and active task also needs a choice before dispatch; material
scope beyond that task is not covered by the request. A suggestion alone
supplies no `authorization_source`. Never infer consent from a prior fixed
setting alone.

If the selected executor or root changes, obtain a new choice at the owning
flow's authorization point. A change outside the authorized bounds needs a new
choice.

## Write the consent record

Require a complete consent record for this executor and review root. Do not run
network-backed model discovery, a preflight, or a review until this record
exists. Static local binary checks can occur before authorization is recorded.

The JSON record passed to the script has this shape when the user authorizes
selection within one provider family and effort bound:

```json
{
  "approved": true,
  "authorization_source": {"kind": "direct-user-request", "quote": "<verbatim request>", "target": "<active review target>", "selected_executor": "<executor>"},
  "executor": "<executor>",
  "review_root": "/absolute/review/root",
  "selection_authorized": true,
  "family": "<provider-family>",
  "allowed_efforts": ["high"],
  "disclosures": {
    "cost": true,
    "vendor_egress": true,
    "local_execution": true,
    "filesystem_access_outside_root": true,
    "filesystem_write_not_guaranteed": true
  }
}
```

An exact user selection can instead record `"model": "<id>"` and
`"effort": "<level>"`. The bounded form lets the agent select a model from
current candidates without a second user question.

For a direct request, the quoted text must name the final selected executor,
`selected_executor` must equal `executor`, and the target must be nonempty;
disclosure booleans mean these facts were shown, not that the user separately
acknowledged each one. An accepted suggestion or `ask` answer uses
`{"kind":"accepted-selection","selection":"<executor>","target":"<review target>"}`
as its source.

## Re-evaluate before each script call

Immediately before each owner call to the script for discovery or execution,
re-evaluate the latest user choice across all conversation turns available
then. Refresh the record for the current executor and target, or invalidate a
stale approved record when the user cancels, changes executor, or leaves the
choice ambiguous. One execution call runs discovery, preflight, and review
consecutively. Handle a new user turn received during that call before the next
outside call; material already sent cannot be recalled.

## Select a candidate

List candidates with:

```sh
"<loom-code>/scripts/loom-python" --repair --script external_review.py --list-candidates \
  --executor <executor> --scope <absolute-review-root> \
  --consent-record <path-to-record>
```

Select a candidate model and effort explicitly. A list is a present
observation, not a promise that the account has entitlement or quota.
The selected model's provider family must match the requested independent
vendor family. Unknown model families require another explicit choice.
Do not guess.

## Check the record

The [Execute](#execute) options with `--check-consent` and no packet only check
the record and options: they name the first failing field, launch nothing and
grant no authorization. The script checks required source fields and their
binding to the selected executor, review root, disclosures, model, and effort;
the quote remains audit evidence.

## Execute

Pass the owning skill's complete review packet on stdin. The owner may ask for
code, a plan, or a decision review; this skill does not substitute a new
rubric or output schema.

```sh
"<loom-code>/scripts/loom-python" --repair --script external_review.py \
  --executor <executor> \
  --model <selected-model> --effort <selected-effort> \
  --family <openai|anthropic|google> \
  --scope <absolute-review-root> \
  --consent-record <path-to-record> < <review-packet-file>
```

The script performs bounded discovery, one short preflight, and one bounded
review with the same model and effort.

While the preflight or review runs, the script writes progress lines to its
error stream about once a minute (step, elapsed time, time since the CLI last
produced output) and one closing line when the step ends (total time, longest
silence). Keep that error stream visible while you wait — for example, run the
command in the background and watch its output — and relay each progress line
to the user instead of waiting silently. These lines never carry the packet or
the review text; stdout remains the one JSON result.

`status: completed` means only that the outside process ran and produced review
text; the owning skill still validates that text. Any other status is a failed
outside leg. Never reuse a preflight as the review, call a default model,
downgrade effort, switch CLI, or count a failed leg as a completed review.

Record the failed leg with its verdict absent. A retry is a newly authorized
review with a fresh preflight. Prohibit a silent retry or provider fallback.
Keep the existing consent scope and disclosures for every outside call.

A stale candidate, failed flag, timeout, missing observation, or family mismatch
remains a failure with its concrete reason. A later capability change requires
a fresh preflight.

## Report

Report the requested profile, candidate source, preflight outcome, observed
fields, and `evidence_level` alongside the owning skill's verdict.

Execution flags constrain model actions but do not prove host-wide read or write
confinement. The result reports this filesystem limit. The owning skill must
carry it into the user-facing report.
