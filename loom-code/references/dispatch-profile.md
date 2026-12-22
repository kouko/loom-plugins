# Shared dispatch profile

This is the normative, host-neutral contract for choosing a Loom subagent's
model and reasoning effort. Routing must come from this contract alone; a
static model or effort pin in an agent contract is invalid. You observe and
judge the inputs; the resolver computes the route. Do not ask the user to
choose a model or effort.

## Run the resolver

Before every host-native dispatch, pass exactly one JSON object on standard
input:

```text
# Claude Code
"${CLAUDE_PLUGIN_ROOT}/scripts/loom-python" --repair --script dispatch_profile.py

# Codex CLI, Antigravity CLI
"<loom-code>/scripts/loom-python" --repair --script dispatch_profile.py
```

`<loom-code>` (this plugin's root) is `${CLAUDE_PLUGIN_ROOT}` on Claude Code;
on any other host it is the directory that holds this file's `references/`
directory — two levels above the invoking station's SKILL.md.

Malformed input, including any unknown top-level or `task_evidence` field,
exits non-zero without a decision. Keep each returned record in active task
context only.

## Initial event

```json
{
  "event": "initial",
  "main_profile": {"model": "standard", "effort": "medium"},
  "task_evidence": {"changed_consumed_interface": true},
  "capabilities": {
    "economy": ["low", "medium"],
    "standard": ["low", "medium", "high"],
    "frontier": ["low", "medium", "high", "xhigh", "max"]
  },
  "inheritance_guaranteed": true,
  "completed_redispatches": 0
}
```

- `main_profile`: the observed main model tier (`economy`, `standard` or
  `frontier`) and effort. Send `null` for a component you cannot observe;
  never guess it.
- `capabilities`: the model-effort combinations the host adapter has verified
  immediately before this dispatch, not a copy of the example. Leave out
  unknown ones. Add a host-native effort only when verified for that model.
- `inheritance_guaranteed`: true only when the host currently guarantees that
  a spawn without overrides inherits the parent profile.
- `completed_redispatches`: this task's completed executions after the first,
  packet repairs included. Changing model or effort does not reset it. The
  limit is two, but only `after-execution` enforces it: at 2, never dispatch
  this task again.

## Task classification

<!-- gate: dispatch-profile.relative-routing -->
Set a `task_evidence` field to true only when checkable evidence supports it.
Repair missing evidence before execution when you can; otherwise omit
`task_evidence`. Role names and round labels are not routing evidence.

All three fields together make a task `mechanical`:

- `exact_transformation` — the change is an exact transformation.
- `bounded_targets` — the places to change are a known, closed set.
- `mechanical_oracle` — a mechanical check decides correctness.

Otherwise, any one of these makes it `complex`:

- `changed_consumed_interface` — an interface another module consumes changes.
- `multiple_plausible_causes` — two or more remain after initial diagnosis.
- `trust_boundary` — a security or privacy trust boundary is involved.
- `irreversible_decision` — an architecture or data decision is irreversible.
- `inconsistent_evidence` — pieces of evidence contradict each other.

## Apply the result

Spawn only when `outcome` is `dispatch`. At that spawn, apply both fields from
`overrides`, or neither when it is `null`; never reconstruct a partial pair.
If the host cannot apply both, omit both and record `inherited` when
inheritance is guaranteed, otherwise `host-default/unverified`.

If the host rejects the profile before execution, send this event, then apply
its override-free replacement in the same task attempt:

```json
{
  "event": "host-rejection",
  "inheritance_guaranteed": true,
  "completed_redispatches": 0,
  "rejection_retried": false
}
```

If the replacement is also rejected, resend with `rejection_retried` true. A
rejection is not a capability-quality failure and does not raise the count.

## After execution

Feed back every completed host-native result, including a successful final
attempt, before redispatching or ending the task:

```json
{
  "event": "after-execution",
  "capabilities": {"frontier": ["low", "medium", "high"]},
  "inheritance_guaranteed": true,
  "completed_redispatches": 0,
  "last_attempt": {
    "completed": true,
    "success": false,
    "conforming": true,
    "profile": {"model": "frontier", "effort": "medium"},
    "failure_kind": "reasoning-depth",
    "failure_trigger": "high-risk-decision-unsettled"
  }
}
```

- `completed`: the execution ran to its end.
- `success`: the completed work satisfied its acceptance conditions.
- `conforming`: the output is structurally usable and has enough evidence to
  classify its result.
- `profile`: the dispatched `effective_profile`, never `requested_profile`:
  either the complete pair or the exact label `inherited` or
  `host-default/unverified`. A host-native effort must also appear in this
  event's `capabilities`.

When the result includes `next_redispatch`, pass it as
`completed_redispatches` only after that redispatch completes.

An unsuccessful or non-conforming attempt needs the observed `failure_kind`:

- `capability-quality` — completed work omitted a checkable obligation, was
  wrong by an oracle, or failed to connect required system relationships.
- `reasoning-depth` — completed work did not reason far enough to settle the
  task.
- `malformed-response` — completed output is non-conforming; send
  `conforming: false`.
- `missing-input` — the packet lacked something the task needed.
- `host-unavailable` — the host could not run the agent.
- `timeout` — the execution ran out of time.
- `transient-executor` — a temporary executor error.

Only a capability-quality or reasoning-depth failure at the two profiles below
takes a `failure_trigger`. The resolver trusts it, so send one only when
retained evidence shows it; missing inputs, role names, round labels,
additional search and transient executor failures are not such evidence.

After a completed attempt at `frontier/medium`:

- `blocker-survived-substantive-fix` — the same blocker survived a substantive
  fix.
- `mutually-exclusive-conclusions` — identical evidence led to mutually
  exclusive conclusions.
- `high-risk-decision-unsettled` — medium failed to settle a high-risk
  decision.
- `round-3-redesign-adjudication` — a technical design re-look requires
  adjudication.
- `unresolved-multi-step-security-chain` — a multi-step security chain remains
  unresolved.

After a completed attempt at `frontier/high`:

- `same-high-risk-blocker-with-artifact` — a checkable artifact shows the same
  high-risk blocker.
- `mutually-exclusive-frontier-high-conclusions` — independent conclusions
  over identical evidence are mutually exclusive.
