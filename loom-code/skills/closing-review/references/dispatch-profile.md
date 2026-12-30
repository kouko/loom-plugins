# Shared dispatch profile

This is the normative, host-neutral contract for choosing a Loom subagent's
model and reasoning effort. Routing must come from this contract alone; a
static model or effort pin in an agent contract is invalid. You observe and
judge the inputs; the resolver computes the route. Do not ask the user to
choose a model or effort.

## Judge the task

<!-- gate: dispatch-profile.relative-routing -->
Set a `task_evidence` field to true only when checkable evidence supports it.
Repair missing evidence before execution when you can; leave out only the
fields still unsupported. Role names and round labels are not routing evidence.

Any one of these fields makes a task `complex`:

- `changed_consumed_interface` — an interface another module consumes changes.
- `multiple_plausible_causes` — two or more remain after initial diagnosis.
- `trust_boundary` — a security or privacy trust boundary is involved.
- `irreversible_decision` — an architecture or data decision is irreversible.
- `inconsistent_evidence` — pieces of evidence contradict each other.

Otherwise, all three fields together make it `mechanical`:

- `exact_transformation` — the change is an exact transformation.
- `bounded_targets` — the places to change are a known, closed set.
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
on any other host it is the directory two levels above the invoking station's SKILL.md.

Malformed input, including any unknown top-level or `task_evidence` field,
exits non-zero without a decision. Keep each returned record in active task
context only.

## Apply the result

Spawn only when `outcome` is `dispatch`. At that spawn, apply both fields from
`overrides`, or neither when it is `null`; never reconstruct a partial pair.
If the host cannot apply both, omit both and record `inherited` when
inheritance is guaranteed, otherwise `host-default/unverified`.

When the host rejects the profile, or a host-native attempt is incomplete,
unsuccessful, non-conforming, or later found wrong or unsettled, read and follow
[Dispatch failure](dispatch-failure.md) before redispatching or ending the task.
