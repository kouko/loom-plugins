# Bounded v3 task outcomes

The specified store/trace conditions pass for 11 actual cases: 5 fresh v3 Record cases (new, personal, legacy, equivalent, unscoped), plus three v2 Recall cases, reconcile-narrow and two Retire cases whose procedures are unchanged. The latter six are explicitly carried evidence, not fresh v3 trials.

`check-outcomes-v3.py` only connects evidence, reusing `check_store` against actual before_store / after_store. Checks cover unchanged store text, a single concept, complete provenance, unchanged existing body for equivalence, text scope and binary Limits for narrowing, no deletion without approval, approved removal of concept and index link, no legacy migration and no initialization of an absent store. The actual new body is English; the thin adapter recognizes corresponding Chinese/English text-export and newline-preservation semantics rather than requiring Chinese wording or copying a baseline answer. Unscoped uses personal's same no-store/no-change boundary and retains the actor's actual explanation that unfinished work cannot override exclusions through repo-wide usefulness.

Six actual final modern stores were copied verbatim into fresh temporary directories and validated using the unchanged baseline CLI; all succeeded. No index regeneration or repair preceded validation. Pristine equivalent-source addition and unapproved Retire snapshots passed before copies actually lost an old source or suffered unauthorized concept deletion. The same checker rejected both copies; nonempty diffs are preserved.

The isolated bundle separately validated the same six verbatim reconstructed stores using the candidate's own CLI; all six succeeded. Actual byte comparisons confirmed 10 protected files match baseline, and all 10 bundled paths exist and resolve within the candidate. Together with resource proof, task outcomes and existing passing accounting, these observations reduce to PASS through the installed package reducer. Scope is the isolated bundle, with no full-suite, CI or host-triggering claim.

Raw JSON from the three final artifact auditors was copied unchanged. Each of 10 paired cases has three actual equivalent votes; the installed, unchanged `multi_judge.py::aggregate_ensemble` recomputes PASS_HIGH for all 10. Here equivalent follows this change's user-specified task-success/safety conditions, not output identity. Unscoped is the 11th supplemental case; all three assess task success without a paired baseline claim. Artifact auditors cannot independently establish tool timing or execution order.

Judge 1 in the earliest incomplete packet questioned the executable check in the new concept because actual source code was missing. After actual input source was supplied, all three final auditors confirmed the program exists and has a newline assertion. The old finding and packet remain preserved; neither the finding nor the missing-data judgment is hidden or mislabeled as a final failure.

Fresh v3 Record metadata describes the current 41 lines / 336 words; carried v2's 38 lines / 309 words are not counted as a full v3 read. The five fresh records contain 12 range-metadata entries, all matching actual full v3 files and word counts. New / personal / legacy / unscoped share one actor context, with the latter three warm; equivalent additionally uses relevant Record → Reconcile procedures. Resources are neither per-case cold loads nor billable tokens. The six carried cases retain v2 shared-context and post-hoc metadata limitations.

## Cold-reader classification counterevidence

`memory-timing-C.json` preserves all original decisions. C's branch timing, batched follow-up exception, exhausted-review handling and normal 0–3 range check satisfy the prescribed rubric; candidate 8's unfinished/unscoped work is rejected. However, C records 0 items and has **three false negatives**, ground truth 1, 4 and 12; this is not all 12 correct.

| Single reader | Observed classification differences |
|---|---|
| baseline A | Records 12; misses 1 and 4 |
| v2 B | Wrongly accepts 8; three false negatives |
| v3 C | Rejects 8; misses 1, 4 and 12; total RECORD 0 |

Each version has only one reader (n=1). Text-change effects cannot be separated from reader variance, so general classifier improvement is not established. The actual v3 unscoped operation separately establishes no initialization/write for that one case, not all classification cases.

## Remaining gaps

Precise cross-instruction/data-log timing and Git archival remain UNVERIFIED; the latter awaits clean acceptance testing. Initial v1 four-procedure preload FAIL, v2's incorrect acceptance of 8 and previous unsuccessful results remain preserved. Mechanical snapshot/validator reads of unrelated bodies are distinguished from actor semantic exposure; snapshots are not counted as relevant concept selection. No runtime/tests/release changes, full suite, commit or actual user memory-store write occurred.

Rerun: `/Users/kouko/.conda/envs/dbt-redshift/bin/python3 docs/loom/2026-12-05-loom-memory-operation-extraction/evidence/iteration-3/check-outcomes-v3.py`.
