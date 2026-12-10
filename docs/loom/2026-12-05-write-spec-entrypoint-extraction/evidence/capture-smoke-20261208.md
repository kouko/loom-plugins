# External capture smoke test — 2026-12-08

## Scope and actual result

The user authorized trying the test-method repair. A new mechanical task tested
only whether an external controller can retain one shell action, its output and
the final response. It did not rerun either exhausted write-spec actor, modify
the candidate, or establish an end-to-end skill result.

The first launch failed before task execution: `failed to initialize in-process
app-server client: Operation not permitted (os error 1)`. The same read-only
invocation then ran through the approved elevated launcher. The runner reused
its output paths, so the first launch's files were overwritten; this paragraph
retains the observed error, not a claimed original raw capture. Do not use this
runner unchanged where per-attempt preservation is required.

The executed process completed in 13.239 seconds, exit 0. Seven executable
checks passed: successful process, exactly one completed command, expected
command, exact output and tool exit, final response, separately saved final
response, and completed-turn event. The known marker was
`CAPTURE_SMOKE_20261208_K7`. Raw events contain the command and aggregated output.
The actual command was a single read of the prepared input file.

Model and effort overrides were omitted; effective profile remains
`host-default/unverified`. Initial resolver returned dispatch and completed
success feedback returned routed, both with completed_redispatches 0. No claim
of a pinned or inherited backend is made. Local CLI version was 0.174.0.

## Revised scenario answer policy — inspection only

Inspecting the retained P readbacks identifies two missing answers. For a
future valid positive scenario, declare these explicitly as synthetic user
preferences, not historical user decisions or facts inferred from source:

- Waiting: show no extra progress message.
- Failure without a supplied reason: show `目標尚未啟用；主機未提供失敗原因。`,
  then preserve the complete manual instruction and replacement reminder.

Preserve the original correction that the replacement reminder appears before
the manual instruction. Confirm the complete readback only when it matches
the scenario; generic assent cannot fill an unspecified free-form choice.
Apply one predeclared policy to both conditions.

Q readback 2 asks again whether invocation authorizes native replacement.
That answer is already settled by the supplied source. Record this as a
defect immediately; supplying a corrective answer cannot convert the run
into a clean pass. This inspection therefore fills P's scenario gap without
excusing Q's observed defect. No future actor has received this policy.

## Remaining limits and decision

This demonstrates one-command capture only. Multi-turn continuation, complete
large command output, intermediate file snapshots and capture-failure handling
remain unverified. The CLI also reported that non-interactive approval requests
would be rejected; no approval policy was changed. A realistic workflow may
therefore stop on approval even when this read-only smoke test succeeds.

The former positive-control actor cannot be redispatched merely with a repaired
packet: packet repair consumes the same exhausted budget. No new execution of
that task was performed, and no passing refactor verdict, source application,
release or merge is supported. A future study needs a genuinely distinct,
bounded test obligation and an attempt-preserving controller, rather than a
renamed retry or repeated samples until success.

## Evidence

- [Raw smoke inputs, runner, check program and outputs](capture-smoke-20261208-data.json).
- [Earlier paired trial and original dialogue archive](verbatim-retry-20261208.md).
- [Test-validity investigation](../research/02-verbatim-trial-test-validity.md).
