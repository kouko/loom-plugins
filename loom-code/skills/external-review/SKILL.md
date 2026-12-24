---
name: external-review
description: |
  Execute one independent review through a chosen outside coding-agent CLI with an explicit model and effort. The calling review skill keeps its own criteria and verdict checks.
version: 1.0.0
---

# External Review

Use this named skill when an owning Loom review skill needs an outside coding
agent. The owning skill supplies the task packet, keeps its incumbent review,
validates the returned review against its own criteria, and reports a failed
outside leg separately.

`<loom-code>` is `${CLAUDE_PLUGIN_ROOT}` on Claude Code; on any other host it
is the directory two levels above this SKILL.md.

## Confirm the choice

Any one of these authorizes every review round of the active change, retries
included, until the user cancels or replaces it:

- a fixed CLI in the repository's second-vendor setting, for every change;
- a tool the user names for this change;
- an `ask` question or suggestion the user accepts.

A request or suggestion for one artifact, such as the plan, covers only that
artifact's rounds. A request outside a change covers only that request. Without a choice, send
nothing and run no model discovery; a suggestion alone is not a choice.

Before each outside call, use the user's latest choice across the whole
conversation. Ask when the tool or target is unclear, or when the material
would go beyond the active task. Material already sent cannot be recalled.

## Read the executor's procedure

Read the chosen executor's procedure in full and follow it throughout the
review.

| Tool | Executor | Instructions |
|---|---|---|
| Codex | `codex` | [Procedure](references/codex.md) |
| Claude Code | `claude` | [Procedure](references/claude.md) |
| Antigravity | `agy` | [Procedure](references/agy.md) |

## Tell the user

Before the first outside call of each review round and of each retry, model
discovery included, briefly say all of this, even if you said it before:

- which tool and vendor receive the material, and what is reviewed;
- that the review uses that tool's quota or money;
- that the tool may read outside the review folder, and that CLI startup and
  caches may write there.

Then continue in the same turn, without waiting for an answer, through the
owning skill's result validation.

If the host requires its own approval to run the command, request it through
the host's mechanism with the user's request, review target, receiving vendor
and packet scope. Never bypass a host refusal; report the review as incomplete.

## Select a candidate

List candidates with:

```sh
"<loom-code>/scripts/loom-python" --repair --script external_review.py --list-candidates \
  --executor <executor> --scope <absolute-review-root>
```

Select a candidate model and effort explicitly. A list is a present
observation, not a promise that the account has entitlement or quota.
The selected model's provider family must match the requested independent
vendor family. Unknown model families require another explicit choice.

## Execute

Pass the owning skill's complete review packet on stdin, without secrets or
private files. This skill does not substitute a new rubric or output schema.

```sh
"<loom-code>/scripts/loom-python" --repair --script external_review.py \
  --executor <executor> \
  --model <selected-model> --effort <selected-effort> \
  --family <openai|anthropic|google> \
  --scope <absolute-review-root> < <review-packet-file>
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
text. Any other status is a failed outside leg with its concrete reason. Never reuse a preflight as the review,
call a default model, or count a failed leg as a completed review. Downgrade
effort or switch CLI only when the user chooses it.

When a run fails or the owning skill finds its output malformed, tell the user,
then retry once automatically with the same tool, model and effort. Do only the
local diagnostics in `next_action` yourself. If the failure needs an install,
sign-in, wait, or another model or effort, ask the user first and retry only
once that is settled. A failed candidate listing counts as a failed run. Do not retry a
cancellation or host refusal. If the retry also fails, report an incomplete
review: no third run, no provider fallback. Record the failed leg with its
verdict absent.

## Report

Report the requested profile, candidate source, preflight outcome, observed
fields, and `evidence_level` alongside the owning skill's verdict.

Execution flags constrain model actions but do not prove host-wide read or write
confinement. The result reports this filesystem limit. The owning skill must
carry it into the user-facing report.
