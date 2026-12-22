# Resolve committed probes before finalization

<!-- gate: review.probe-graduation -->
The case of a probe program that caught a defect on its own change goes into the
suite that runs on every later change. Before §5 runs `finalize-review`, return
the change to Build for a plan task; this station dispatches no
implementer and moves no file itself. The task extends an existing suite test
that covers the behaviour, confirms that it fails without the fix, gives its
file a `concern:` line and deletes the program; supply that test in its place.
Only when no existing test covers the behaviour does the task move the program
into the suite. Re-enter §5 once Build reports the task done.

Name in the review report, and delete from the repository, a program of this
change that caught no defect. This is reached in two cases and no others: a
program carried over from an earlier dispatch whose case a later fix removed,
and a program whose observed result Build's hand-off does not give. Read which
is which from Build's hand-off, which records each program's observed result.
Probe programs committed for earlier changes stay where they are.
<!-- /gate -->
