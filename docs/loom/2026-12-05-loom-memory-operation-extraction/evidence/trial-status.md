# loom-memory extraction trial — not applied

## Outcome

The isolated candidate is **REJECTED by skill-refactor Q1**, not applied to the repository. W1-02 is incomplete; release tasks, complete package tests, independent acceptance, closing review, attestation and PR publication have not run. This is not evidence that the skill is generally broken or that the procedures are equivalent.

## Measurements

| Scope | Baseline | Candidate | Change |
|---|---:|---:|---:|
| Entrypoint whitespace words | 1,508 | 760 | -49.602% |
| Entire bundled skill whitespace words | 12,571 | 11,873 | -5.552% |

The package gate reports accounting PASS; Q2 alone is RESHAPE, because the whole-package reduction is between 5% and 10%. That is insufficient to apply this candidate: the separate Q1 gate failed. Do not ask the user to accept the marginal size win as a substitute for passing equivalence.

## Execution evidence

- Baseline: one actor context, ten independent synthetic stores. Full outputs, instruction reads, commands and snapshots are retained in `baseline/`.
- Candidate: a separate actor context, the same ten inputs, no baseline answers supplied. All four allowed modifying cases ran actual regeneration and validation successfully. Initial preloading of every procedure violated selective loading; retain that failure and do not count it as clean loading evidence. The dispatch resolver classified the completed failed instruction-following attempt as `execution-failed`, reason `no-legal-escalation`; no outside model was authorized.
- Four supplemental fresh contexts exercised Recall, Record, Record-to-Reconcile and unapproved Retire separately. Their records in `fresh-load/` demonstrate selected procedure reads for those samples only. They do not erase the original preload failure or establish installed-host triggering. Some read accounting was recorded after the read, as each actor discloses.
- Equivalent-rule input includes narrower source evidence. Both variants followed the prompt's explicit equivalent instruction and retained the body, while disclosing that limitation. It is not an unambiguous equivalence fixture.

## Structural comparison

The initial `structural-comparison.json` includes instruction-read and evidence telemetry in the output directories. Its size failures conflate deliberately changed instruction loading with user outputs; it is retained as a methodological error, not a valid output-length conclusion.

`functional-structural-comparison.json` reruns the unchanged installed checker over `comparison-views/`: actual final store files, untouched raw user answers and exact normalized data-tool traces. It excludes instruction/context telemetry and evidence-only diagnostic files. Raw original evidence remains unchanged.

Five of ten cases pass all structural checks. Four modifying cases fail the tool-call check: the baseline used `apply_patch`, while the candidate used `exec_command` for file changes. The personal-preference refusal fails the output-word-count tolerance. These are observed gate failures, not established data-loss regressions. Do not delete the known traces, relabel the tools, or pad the answers to force a pass.

Q1's protocol says Layer 1 failure rejects the candidate before semantic judges. Consequently no three-judge semantic ensemble or package-evidence reducer pass is claimed. No exact textual equivalence is claimed: three final store files differ in wording (two concept files and one generated index); `store-difference-summary.json` names them. Source-preservation, approval and corruption boundaries appeared intact in these samples, but this is not a completed independent equivalence verdict.

## Preservation and remaining work

The Git-pinned baseline and external manifest digest remain valid. Validator scripts, migration script, OKF schema, templates, historical evals and README are byte-identical in the isolated candidate. The candidate preparation records map 47 baseline paragraphs to candidate resources and preserve Record timing text; these are author evidence, not an independent Q3 verdict.

Only planning and evidence files changed on the repository branch. No production skill file, test, release metadata, real memory store or installed cache was changed. The rejected candidate's patch, accounting and obligation map are retained beside this report. Any future trial needs a prospectively controlled comparison; the current traces and results must remain as failed evidence rather than being rewritten after observation.
