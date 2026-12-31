# Shared dispatch profile

This contract alone sets a Loom subagent's model and reasoning effort. A static
pin in an agent contract is invalid; do not ask the user to choose. You judge
the inputs; the resolver computes the route.

## Judge the task

<!-- gate: dispatch-profile.relative-routing -->
Set a `task_evidence` field to true only on checkable evidence, never on role
names or round labels. Repair missing evidence before execution when you can;
leave out only fields still unsupported.

Any one of these makes a task `complex`:

- `changed_consumed_interface` — another module consumes it.
- `multiple_plausible_causes` — after initial diagnosis.
- `trust_boundary` — security or privacy.
- `irreversible_decision` — architecture or data.
- `inconsistent_evidence`

Otherwise, all three together make it `mechanical`:

- `exact_transformation`
- `bounded_targets` — a known, closed set.
- `mechanical_oracle` — a mechanical check decides correctness.

## Fill in the event

```json
{"event": "initial",
 "main_profile": {"model": "standard", "effort": "medium"},
 "task_evidence": {"changed_consumed_interface": true},
 "capabilities": {
   "economy": ["low", "medium"],
   "standard": ["low", "medium", "high"],
   "frontier": ["low", "medium", "high", "xhigh", "max"]},
 "inheritance_guaranteed": true, "completed_redispatches": 0}
```

- `main_profile`: the observed main tier (`economy`, `standard` or `frontier`)
  and effort; `null` for a component you cannot observe, never a guess.
- `capabilities`: only model-effort combinations, host-native efforts included,
  that the host adapter verified immediately before this dispatch; never copy
  the example.
- `inheritance_guaranteed`: true only when the host currently guarantees that
  a spawn without overrides inherits the parent profile.
- `completed_redispatches`: this task's completed executions after the first,
  packet repairs included; changing model or effort does not reset it. At 2,
  never dispatch this task again; only `after-execution` enforces this.

## Run the resolver

Before every host-native dispatch, pass exactly one JSON object on standard
input. On any other host than Claude Code, `<loom-code>` is the directory two
levels above the invoking station's SKILL.md.

```text
# Claude Code
"${CLAUDE_PLUGIN_ROOT}/scripts/loom-python" --repair --script dispatch_profile.py

# Any other host
"<loom-code>/scripts/loom-python" --repair --script dispatch_profile.py
```

Malformed input, including any unknown top-level or `task_evidence` field,
exits non-zero without a decision. Keep returned records in active task context
only.

## Apply the result

Spawn only when `outcome` is `dispatch`, with both fields from `overrides`, or
neither when it is `null`; never reconstruct a partial pair. If the host cannot
apply both, omit both and record `inherited` when inheritance is guaranteed,
otherwise `host-default/unverified`.

When the host rejects the profile, or a host-native attempt is incomplete,
unsuccessful, non-conforming, or later found wrong or unsettled, follow
[Dispatch failure](dispatch-failure.md) before redispatching or ending the task.
