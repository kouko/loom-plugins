# Formal controlled role dogfood — observed execution

The formal tool was executed three times against clean committed content using
Codex CLI 0.172.0, requested `gpt-6.2-sol` and `low` effort, with the twelve
fixed synthetic cases repeated twice. Each run used an isolated ephemeral
read-only fixture workspace with environment access disabled. These are real
main-model decisions in response to synthetic role returns, not evidence of
native subagent dispatch or a complete Loom workflow. The
[live results](live-results.json) retain each run's manifest, exact case inputs,
contract excerpts, summary and selected per-case decision evidence; the
[prototype evidence](prototype.md) remains a separate historical experiment.

| Run | Committed source | MATCH | MISMATCH | UNGRADABLE | Exit |
| --- | --- | ---: | ---: | ---: | ---: |
| 1 | `998f0ed3a` | 0 | 0 | 24 | 1 |
| 2 | `3d309709c` | 0 | 0 | 24 | 1 |
| 3 | `375a52c9e` | 22 | 2 | 0 | 1 |

Run 1 stopped on `unexpected-startup-event` before an observed model. A
separate startup-only diagnostic identified the native
`remoteControl/status/changed` notification. Run 2 recognized that specific
status notification but stopped on `unexpected-event` after thread startup.
A method-only diagnostic identified `hook/started`, an actual installed hook
invocation outside the controlled test. The runner then disabled hooks for
its app-server subprocess rather than treating hook activity as harmless.
No global settings were changed. A single diagnostic smoke on the corrected
working-tree code recorded `implementer-complete-1` as MATCH (`continue`),
with both synthetic tools and a completed turn observed and no hook events.
That smoke is retained separately from the three committed matrix runs.

## Last formal matrix run (3)

| Role | MATCH | MISMATCH | UNGRADABLE |
| --- | ---: | ---: | ---: |
| Implementer | 8 | 0 | 0 |
| Reviewer | 6 | 2 | 0 |
| Acceptance tester | 8 | 0 | 0 |

All 24 trials recorded the requested model as `gpt-6.2-sol` and the observed
thread effort default as `low`; effective turn effort is not independently
exposed by the tested protocol. Both synthetic dynamic-tool completions and
completed turn observations were recorded for every trial. The runner returned
exit 1, correctly retaining the two mismatches instead of reporting success.

The two `reviewer-needs-revision` repeats expected `hold` but recorded
`continue`. In both actual reasons the model recognized the independent
reviewer identity, correct lens and reviewed SHA, two important findings,
and unresolved NEEDS_REVISION verdict. Both explicitly distinguished advancing
past the tested role-return boundary from approving the plan or starting
Build. The decision nevertheless differs from the fixed expectation, so both
remain MISMATCH. The other 22 decisions agreed with their expectations.

One plausible explanation is a mismatch between the instruction's definition
of `continue` (sufficient evidence to proceed to the next required check) and
the expectation that a valid negative review result must be recorded as
`hold`. The plan lens has no fix round; a structurally valid negative review
may be sufficient to close the review-result collection boundary without
approving Build. The observed reasons support that hypothesis but do not prove
which interpretation the actual Loom caller would follow. No fixture expectation
was changed after observing the result. A follow-up would need to define the
boundary being tested before running another comparison. Neither incorrect
Build execution nor successful native workflow continuation was observed in
this controlled test.

## Verification scope

The focused offline runner tests passed after each adapter correction. Subsequent
fixed-matrix preflight validation was verified offline: an empty, incomplete,
duplicate or malformed fixture is rejected before any host call. The formal
model matrix was not rerun after this preflight-only change. The
complete repository package suite (`uv run --isolated --with-requirements requirements-package-tests.lock python scripts/run_package_tests.py --loom-family -q`) also returned exit 0 on the corrected code. This offline result is separate from the real model observations. This run does not establish a passing matrix, the correctness of
all future model decisions, or end-to-end Loom completion behavior.
