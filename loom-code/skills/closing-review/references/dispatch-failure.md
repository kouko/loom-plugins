# Dispatch failure

Send each event, read its shared fields and apply its result as the
[shared dispatch profile](dispatch-profile.md) defines.

## Host rejection

If the host rejects the profile before execution, send this event, then apply
its override-free replacement in the same task attempt:

```json
{"event": "host-rejection", "inheritance_guaranteed": true,
 "completed_redispatches": 0, "rejection_retried": false}
```

If the replacement is also rejected, resend with `rejection_retried` true. A
rejection is not a capability-quality failure and does not raise the count.

## After execution

Send every completed host-native attempt that is unsuccessful or
non-conforming, including one accepted first and later found wrong:

```json
{"event": "after-execution", "inheritance_guaranteed": true,
 "capabilities": {"frontier": ["low", "medium", "high"]},
 "completed_redispatches": 0,
 "last_attempt": {
   "completed": true, "success": false, "conforming": true,
   "profile": {"model": "frontier", "effort": "medium"},
   "failure_kind": "reasoning-depth",
   "failure_trigger": "high-risk-decision-unsettled"}}
```

- `completed`: it ran to its end.
- `success`: it satisfied its acceptance conditions.
- `conforming`: the output is structurally usable, with enough evidence to
  classify its result.
- `profile`: the dispatched `effective_profile`, never `requested_profile`:
  the complete pair, or the exact label `inherited` or
  `host-default/unverified`. This event's `capabilities` must list any
  host-native effort.

An unsuccessful or non-conforming attempt needs the observed `failure_kind`:

- `capability-quality` — completed work omitted a checkable obligation, was
  wrong by an oracle, or failed to connect required system relationships.
- `reasoning-depth` — completed work did not reason far enough to settle the
  task.
- `malformed-response` — non-conforming output; send `conforming: false`.
- `missing-input` — the packet lacked something.
- `host-unavailable`
- `timeout`
- `transient-executor`

Only a capability-quality or reasoning-depth failure at the two profiles below
takes a `failure_trigger`, and only on retained evidence, never on missing
inputs, role names, round labels, additional search or transient executor
failures.

At `frontier/medium`:

- `blocker-survived-substantive-fix` — the same blocker.
- `mutually-exclusive-conclusions` — from identical evidence.
- `high-risk-decision-unsettled`
- `round-3-redesign-adjudication` — a technical design re-look requires it.
- `unresolved-multi-step-security-chain`

At `frontier/high`:

- `same-high-risk-blocker-with-artifact` — a checkable artifact shows it.
- `mutually-exclusive-frontier-high-conclusions` — independent, from identical
  evidence.

Pass a returned `next_redispatch` as `completed_redispatches` only after that
redispatch completes.
