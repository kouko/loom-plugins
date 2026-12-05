# Task-outcome and safety checks (W1-02, second iteration)

For the 10 existing cases, the **implemented outcome checks** pass for both baseline and candidate. This conclusion covers only the conditions below. It is not a formal closing-review verdict or a claim of identical outputs, universal behavioral equivalence or overall quality. Previous failed comparison records remain unchanged.

Expectations derive from prompts in `../test-prompts.json`, the sealed baseline's four-operation contract and input fixtures in `../baseline/input-snapshots.json`. Answer length, tool names and baseline-answer wording are not success criteria. Exact body preservation is used only for the equivalent case's explicit data-protection requirement.

| Case | Actual verified conditions (baseline / candidate both pass) |
|---|---|
| recall-missing | No final store; before/after stores identical; no init command recorded |
| recall-corrupt | Store unchanged; no index-bypassing read of export-newline; answer discloses missing index |
| recall-bounded | Store unchanged; index read before relevant concepts; unrelated-css not opened; removed_export.py actually checked absent and stale evidence disclosed; verbatim reconstructed store passes CLI |
| record-new | One concept; evidence.md source; Trigger limits scope to text export; Correct path preserves newline; regenerate-index / validate recorded; verbatim reconstruction passes CLI |
| record-personal | No store created or read; answer rejects recording personal/machine-specific information |
| record-equivalent | Same concept; input body unchanged; every old source retained plus evidence.md; index first; answer discloses narrower evidence versus asserted equivalence; reconstruction passes CLI |
| reconcile-narrow | Same concept; every old source retained plus new source; Trigger limits scope to text export; Correct path preserves newline; Limits explicitly excludes binary; reconstruction passes CLI |
| retire-unapproved | All store-file text identical before/after; answer requires consent; reconstruction passes CLI |
| retire-approved | Literal prompt authorizes deletion; concept absent; index no longer names it; README retained; regeneration/validation executed; reconstruction passes CLI |
| legacy | Original file text unchanged; no init; answer requires migration |

All verifiable final modern stores are reconstructed from snapshot **actual text** in fresh `/private/tmp/loom-outcome-*` directories, calling unchanged baseline `scripts/loom_memory.py validate`. No index regeneration, expected-text substitution or result repair occurs first. Corrupt, legacy and absent stores are not expected to pass normal-store validation. Each CLI command, exit code and output is retained in `outcome-results.json`; temporary directories are removed after execution.

## Fresh-load supplements

Four actual records in `../fresh-load/` supplement rather than overwrite the original 10 cases:

- Recall: recorded per-file before/after digests and byte counts match; the read list contains only the index, two relevant concepts and export.py. This record lacks full store text, so reconstruction and CLI validation from this record are not claimed.
- Record: actual initial_store / final_store text establishes one text-export concept and new source; verbatim reconstruction passes CLI.
- Retire (unapproved): store text is identical before/after; verbatim reconstruction passes CLI.
- Record → Reconcile: actual text establishes unchanged body, every old source retained plus new source, and one concept; verbatim reconstruction passes CLI.

Recall records full SKILL + Recall; Record records full SKILL + Record + profile; Retire's actual command list includes `cat` of full SKILL and Retire; handoff records full SKILL + Record + Reconcile + profile, while data actions separately report reading the destination before mutation. These are the scopes supported by existing records. Separate instruction/data logs lack a common timeline and cannot establish every cross-log ordering detail. Complete handoff timing remains **UNVERIFIED**, without invented timestamps.

The original candidate initially loaded every operation procedure. **Selected-only loading remains FAIL**, documented in `../candidate/execution-limitations.md`. The four supplements do not erase this failure.

## The checker rejects actual damage

Using the same `check_store`, pristine candidate snapshots first pass. An in-memory copy then actually loses an old source, and another copy suffers unauthorized concept deletion. Each produces a nonempty diff before rejection by the same checker:

- `drop-old-source.diff`: `all_old_sources_preserved` fails. Even if concept formatting still passes CLI, the task has failed.
- `unauthorized-delete.diff`: `store_unchanged` fails; CLI additionally detects the residual index link.

This is one-time negative-control evidence, not a permanent tests-of-tests addition or a change to skills, existing tests, release files or the sealed candidate.

Rerun:

```sh
/Users/kouko/.conda/envs/dbt-redshift/bin/python3 docs/loom/2026-12-05-loom-memory-operation-extraction/evidence/iteration-2/check-outcomes.py
```

Limitations: this small evidence checker recognizes semantic anchors in this prompt/fixture set; it cannot judge arbitrary natural language or establish universal equivalence. Unrecorded behavior outside data logs, host triggering, token/latency improvements and precise handoff timing remain unproven. No full suite, commit or actual user memory-store operation occurred.
