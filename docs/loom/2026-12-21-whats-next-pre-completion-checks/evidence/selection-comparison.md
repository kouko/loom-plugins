# Description selection comparison

The 24-query corpus was preserved byte-identical and 11 cases were added
before the description was edited: five pre-completion contexts outside a
Loom change (P13–P17) and six controls (N13–N18: inside an active Loom
change, fact-only, mid-task). `trigger-queries-frozen.json` is that corpus;
`trigger-queries-original.json` is the pre-change file.

Each arm was one fresh context that received only one whats-next description
(baseline: the 369-character text on `main`; candidate: the 422-character
text in this change) plus a menu of recap-state, roadmap, handoff and "none".
Both arms read `selection-queries-blind.json`, which carries only `id` and
`query`. The `expected_select` field was withheld from both arms; the
previous whats-next comparison exposed it and named that as a cue. The
withholding is partial: the ids keep their `P`/`N` prefixes, which still
signal the expected answer to both arms. The acceptance tester's re-run with
shuffled neutral ids reproduced the per-query outcome (see
`acceptance-test-evidence.md`).

The added queries and the description edit landed in one commit (9e353464),
so the order "queries first, description second" rests on the implementer's
report and cannot be confirmed from history.

| Arm | Positives selected | Negatives excluded | Missed positives | False positives |
|---|---|---|---|---|
| Baseline | 12 / 17 | 18 / 18 | P13, P14, P15, P16, P17 | none |
| Candidate | 17 / 17 | 18 / 18 | none | none |

Classification of the 35 cases: improved — P13–P17 (unselected under the
baseline, selected under the candidate); not improved — none; unchanged and
already correct — the other 30, including N4–N6 (continuing an approved
plan) and N13–N18; ungradable — none, both arms returned one conforming
choice for every id.

Limits. This is description-only approximate selection with one generation
per arm, not an independent population rate. It does not establish native
installed-host triggering, full skill loading, or that an agent then runs
the checks. The five new positives were written for this change, so the
baseline missing all five shows the old description does not name this
moment; it is not a measure of how often agents skip verification in real
sessions. Raw choices are `baseline-selection.json` and
`candidate-selection.json`.
