# Dispatch failure

Send each event below with the resolver command in the
[shared dispatch profile](dispatch-profile.md); its field meanings and its rules
for applying a result hold here too.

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

Feed back every completed host-native attempt that is unsuccessful or
non-conforming, including one accepted first and later found wrong, before
redispatching or ending the task:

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
