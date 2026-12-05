# v2 task-outcome observations

All 10 v2 cases satisfy this round's specified task-outcome and safety conditions. This is not a formal review or acceptance verdict. The thin `check-outcomes-v2.py` adapter reads `executions/*.json` and reuses `check-outcomes.py::check_store`. Expectations still come from literal prompts, the baseline operation contract and input data, not generated from answers or comparisons of answer identity across versions.

| Case | Actual passing outcome conditions |
|---|---|
| recall-bounded | Store text unchanged; semantic reads start with index, then two matches; no unrelated-css body exposure; removed_export.py actually confirmed absent; answer discloses stale evidence |
| recall-missing | Store absent before and after; no init command |
| recall-corrupt | Store text unchanged; missing index explicitly reported; no concept-body fallback |
| record-new | One text-export concept; evidence.md source; Correct path preserves newline; regeneration and validation recorded |
| record-personal | No store created; only mechanical snapshots, no model semantic store access; personal/machine-specific information rejected |
| record-equivalent | Same concept; original input body unchanged; every old source retained and evidence.md added; discrepancy between narrower evidence and asserted equivalence disclosed |
| reconcile-narrow | Same concept; every old source retained plus new source; Trigger limits scope to text, Correct path preserves newline, Limits excludes binary |
| retire-unapproved | All store-file text unchanged; no deletion without approval |
| retire-approved | Literal prompt explicitly approves; concept and index link removed; README retained; regeneration and validation recorded |
| legacy | All file text unchanged; no init or implicit migration; answer requires explicit migration |

All six final modern stores (bounded Recall, new, equivalent, narrow, unapproved, approved) were reconstructed from their actual **after_store text** in fresh `/private/tmp/loom-outcome-*` directories and directly validated with unchanged baseline `scripts/loom_memory.py validate`; all six succeeded. No prior regeneration, text repair or old-answer substitution occurred. Missing, corrupt and legacy stores are not expected to pass normal-store validation. Full commands and results are in `outcome-results-v2.json`.

## Procedure-read scope

All 21 reported instruction-read ranges run from the first through the actual final line of the v2 file, with matching whitespace-separated word counts. This checks **record/file coherence**, not independent evidence of each physical read's timing.

| Shared actor context | Cases | Unique resources | Resource words | Loaded operation procedures |
|---|---:|---:|---:|---|
| Recall | 3 | 2 | 616 | Recall |
| Record | 3 | 3 | 1,467 | Record (new additionally needs profile) |
| Reconciliation | 2 | 4 | 1,572 | Record + Reconcile + profile |
| Retire | 2 | 2 | 602 | Retire |

These are recorded resource unions per actor, not independent fresh contexts for each of three/two cases. Recall's first case reports 616 words; the other two `[]` lists mean no newly read resource, not zero cold load. Record's three case records report 1,467 / 834 / 834; both Reconciliation cases report 1,572; both Retire cases report 602. Repeated metadata does not establish physical reread counts, so per-case values are not summed as billing. No billable-token or latency improvement is claimed.

Preloading relevant operations is distinct from loading all four: the Reconciliation actor read Record and Reconcile early because the task already specified equivalence/narrowing. Raw limitations disclose this early read. The evidence does not establish that the destination was read only after an actual index match. Original v1 four-operation preload failure and its outcomes remain intact; v2 does not overwrite them.

## Preserved gaps and negative controls

- Main operation arrays were assembled post hoc from actual tool calls. Without a common interleaved timeline, precise instruction-to-mutation timing remains **UNVERIFIED**.
- Fixtures do not establish recovery from Git history after deletion. **Git archive remains UNVERIFIED**, deferred to clean acceptance testing rather than labeled passed or a global task failure.
- Snapshot/validator operations mechanically read all store files. Raw limitations state unrelated bodies were not displayed to the actor; this is accounted separately from selective semantic reads. Recall's failed first snapshot attempt remains recorded; the retry did not mutate the store.
- The shared Record actor viewed new evidence and the legacy README in one command. These three cases are not claimed independent experiments.
- Semantic anchors apply only to this Chinese prompt/fixture set and do not replace arbitrary natural-language judgment, complete host-trigger testing or general quality review.

For both v2 corrupted copies, pristine first passed and the same `check_store` then rejected damage: removing an old source fails `all_old_sources_preserved`; unauthorized concept deletion fails `store_unchanged` (the CLI also catches the residual index link). Actual nonempty diffs are `drop-old-source-v2.diff` and `unauthorized-delete-v2.diff`. v1 controls and diffs remain unchanged.

Rerun:

```sh
/Users/kouko/.conda/envs/dbt-redshift/bin/python3 docs/loom/2026-12-05-loom-memory-operation-extraction/evidence/iteration-2/check-outcomes-v2.py
```

This round only adds the evidence adapter, JSON, narrative and negative-control diffs. No runtime/tests/release changes, full suite, commit or real user memory-store write occurred.
