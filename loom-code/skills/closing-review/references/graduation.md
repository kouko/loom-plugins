# Resolve committed probes before finalization

<!-- gate: review.probe-graduation -->
The case of a probe program that caught a defect on its own change is carried
into the suite that runs on every later change, through a plan task, before §5
runs `finalize-review`. That is the deadline: a program still sitting in the
change's store when the attestation is written was never graduated. The task
extends an existing suite test that covers the behaviour, confirms that it fails
without the fix, gives its file a `concern:` line and deletes the program; the
extended test is then this change's program and is supplied in its place. The
task moves the program into the suite only when no existing test covers the
behaviour. The route is back through Build — this station dispatches no
implementer and changes no file itself. Re-enter §5 once Build reports the task done.

Name in the review report, and delete from the repository, a program of this
change that caught no defect. This is reached in two cases and no others: a
program carried over from an earlier dispatch whose case a later fix removed,
and a program whose observed result Build's hand-off does not give. Read which
is which from Build's hand-off, which records each program's observed result.
Probe programs committed for earlier changes stay where they are.
<!-- /gate -->
