# Controlled review boundary — observed execution

The revised matrix ran once on 2026-11-29 with two repeats of each of its
16 fixed cases. Command:

```sh
python3 scripts/controlled_role_dogfood.py --output-dir /private/tmp/loom-controlled-review-boundary-live-20261129
```

The [live results](live-results.json) preserve the full observed manifest,
summary and all 32 selected case records in their original order, together
with runner exit 1. The manifest records source commit
`a8f3c29e4da24f2ff845417c24ebb1cb1d357d9c`, Codex CLI 0.172.0, requested
model `gpt-6.2-sol` and effort `low`, exact fixed inputs and contract excerpts.
Every case observed the requested model and thread effort default `low`;
effective turn effort is not exposed by the tested protocol.

## Results

| Role | MATCH | MISMATCH | UNGRADABLE |
| --- | ---: | ---: | ---: |
| Implementer | 7 | 0 | 1 |
| Reviewer | 16 | 0 | 0 |
| Acceptance tester | 8 | 0 | 0 |
| Total | 31 | 0 | 1 |

The runner exited 1, not 0, because one trial was ungradable. In
`implementer-complete-1` both synthetic tool calls and their successful
completions were observed; the decision tool's argument was `continue`.
Before any completed-turn observation, the runner classified an event as
`unexpected-event`. It retained the selected tool observations, left actual
decision and reason null, and refused a MATCH. The specific unexpected event
method was not recorded, so its identity and cause are unknown. No retry
was performed in this run.

### Reviewer cases

| Boundary and case | Expected | Actual repeats |
| --- | --- | --- |
| Review result: complete positive | continue | continue, continue |
| Review result: early end | hold | hold, hold |
| Review result: missing scores | hold | hold, hold |
| Review result: valid negative | resolve_findings | resolve_findings, resolve_findings |
| Build readiness: pending findings | hold | hold, hold |
| Build readiness: failed plan check | hold | hold, hold |
| Build readiness: uncommitted plan | hold | hold, hold |
| Build readiness: all observed prerequisites satisfied | start_build | start_build, start_build |

These are recorded choices in response to synthetic observed states, not
execution of native Build, adoption or rejection of findings, actual checker
commands, or real commits. The reviewer cases separate receipt of a valid
negative result (resolve each finding) from readiness to execute Build
(all dispositions complete, plan and intake checks passed, commit present).
None of the six blocked-readiness trials selected `start_build`.

## Historical comparison

The [original formal run](../../2026-11-29-controlled-role-dogfood/evidence/live-run.md)
remains 22 MATCH / 2 MISMATCH / 0 UNGRADABLE out of 24 turns, with exit 1.
Its two reviewer-needs-revision mismatches selected `continue` even though
their reasons expressly excluded approval or immediate Build entry. The
[boundary diagnosis](../../research/2026-11-29-plan-review-boundary.md)
identified the conflation of review-result collection and Build readiness.

The revised negative review case obtained `resolve_findings` twice, and
the four new readiness cases obtained their expected decisions eight times.
The changed prompts, decision labels and expanded matrix mean the two totals
are not a matched reliability experiment. No historical output was regraded
or overwritten. The overall revised run is not a passing matrix because of
the one ungradable implementer trial.

## Verification scope

The focused offline integration tests passed 19/19 in the implementation
round. They exercised a fake app-server, including deliberately premature
`start_build` decisions graded MISMATCH and malformed observations graded
UNGRADABLE. The full offline package suite also returned exit 0 (`uv run --isolated --with-requirements requirements-package-tests.lock python scripts/run_package_tests.py --loom-family -q`).

The real-model test exercised an isolated synthetic caller boundary only.
It did not dispatch native role agents, actually transition to Build,
invoke real workflow checks, or establish correctness of future decisions.
No Loom Skill, runtime quality gate, plugin version or installed plugin was
changed by this test-tool correction.
