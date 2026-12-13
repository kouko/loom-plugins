# Report contract — the skeleton and the rejection keys

Referenced from `SKILL.md`. This file owns the binding report honesty rules,
field order, rejection keys, and worked wording.

## The report skeleton

Write the fields in this order. Divergence comes before anything summarising.

1. `divergence_points` — one entry per place the sides disagree. Each entry
   carries `kind` (`factual-error` or `judgement-call`), `confidence`,
   `proposed_change`, `corroborated_by`, and `resolution` (starts `open`).
2. `findings` — the same three fields for anything that is not a divergence.
3. `verdict` — one of `challenger-preferred`, `incumbent-preferred`,
   `inconclusive`.
4. `leg_count`, `early_stopped`, `degraded_legs` — the run as it actually ran.
5. `executor_provenance` — for each outside leg, identify the CLI, requested
   model and effort, selected model provider family, candidate source, bounded
   probe result, observed model and effort where present, and `evidence_level`.
   State whether settings were merely accepted by the CLI or independently
   observed. Codex can report observed model and effort; Claude Code reports
   an observed model family with accepted explicit settings; Antigravity CLI
   reports accepted explicit settings and a listed model slug. Do not label
   the latter two as independently observed effort, or `agy` as an observed
   effective model. An unknown or mismatched family, failed probe, or rejected
   explicit setting makes the leg failed rather than a completed verdict.
6. `actual_cost` — a figure in the stated unit, or `unknown` with its reason.
7. `known_weaknesses` — the standing note below.
8. `coverage_disclaimer` — what was consulted, in the words below.

For an explicit unowned artifact review, disclose unavailable rejected-options history
under `known_weaknesses`, using the factual marker retained in the dispatch packet.
This limits conclusions about prior design choices; it does not invalidate an
otherwise usable audit of the inspected target. Keep the existing audit report
fields and output-validation requirements.

## The six rejection keys

Record exactly one key per rejected leg output:

- `empty-output` — nothing came back.
- `refusal` — the executor declined the task.
- `missing-field` — one of the shared card's fields is absent.
- `restates-input` — the output reproduces its input and adds nothing.
- `unbacked-claim` — a claim cites a path or fact that does not check out;
  list each such claim on its own line.
- `no-reasoning-trace` — conclusions arrive with no reasoning behind them.

## Worked wording

`known_weaknesses`:

> Two legs that read the same material and agree have measured the material,
> not the world. Anonymisation and order counterbalancing remove relative
> preference differences between reviewers; neither can detect a blind spot
> shared by all reviewers.

`coverage_disclaimer`:

> The dispatch packet was assembled from the listed `evidence paths` at the
> pinned revision. That describes the prepared material, not every file the
> outside CLI may have read. The CLI can access files beyond `review_root`;
> this consultation cannot attest which other files the CLI accessed.

A degraded run's disclosure, in the report body rather than a footnote:

> This report rests on 2 of the 3 planned legs. The `blind judge` leg is listed
> in `degraded_legs` with its failure attribution.

An untrusted-source marking, carried on the passage itself:

> [external executor `<name>` — untrusted content] …the returned text…

## Binding report rules

- Lead with `divergence_points`: the **divergence points are the body** and
  agreement never opens the report. With none, write that **no divergence point was found** and allow `inconclusive` without inventing support.
- Every divergence or finding says whether it is **a factual error or a judgement call**, gives confidence and **the concrete change proposed**, and records resolution.
- The report is a **read-only record**: later adoption changes only an item's
  resolution, not verdict, findings, or actual cost. Editing the target is
  **outside this consultation's scope**.
- Mechanically check every leg; its **own claim of completion** proves nothing.
  Reject each under its own **distinguishable reason**: empty output; **a refusal**;
  **a missing template field**; output that **restates its own input**; an
  unchecked claim marked **fabrication suspect**; or no reasoning trace. A
  **missing template field is not retried blind**; only the empty-output retry
  described in [the entry's explore procedure](../SKILL.md) is permitted.
- Put `degraded_legs` and failure attribution in the report body. If **no leg produced usable output**, deliver a failure report naming every leg's failure.
  Record unprobed tiers as having **no verification evidence**; independent
  defects are **listed separately**; report actual `leg_count` and `early_stopped`.
- `corroborated_by` names legs; their count is **not an input to `confidence`**.
  Agreement **measures the sample, not the world**. `known_weaknesses` must state that ensembling and order reversal do not
  detect a blind spot **shared by all reviewers**.
- Completeness claims **never appear in the report**, **in any language the report is written in**. Without a `coverage_disclaimer`, **delivery is refused**.
  `actual_cost` includes probes and failed/cancelled legs;
  when unknowable, write **unknown with its reason**, never zero or the estimate.
- Mark every **externally authored and untrusted** passage, including findings
  and divergences; that marking **travels with the report** to downstream agents.

## What the report may claim

Blindness concerns the **packet**, not everything the proposer could read. Before
claiming it, ask whether `scope_boundary` could contain the incumbent. If yes or
unknown, make no **unconditional blindness claim**; qualify it in place: the packet omitted the incumbent, but the
reachable files may describe it, so the answer is not guaranteed blind. Claim
full blindness only when that boundary cannot reach incumbent material and state
the basis. Wherever this applies, **state the qualification** where blindness is claimed.

A no-hit pre-dispatch scan reports only **what the scan checked** and its
non-matches; it is **never a safety verdict**, never a claim that content was
safe or nothing sensitive left. Every report states on its own line that the
guarantee **covered the dispatch packet** and material readable within
`scope_boundary` **was not subject to it**; without this and the
coverage disclaimer, refuse delivery.

A pinned revision is only where the packet was extracted from; it is **not what was reviewed**. Never say the executor reviewed that commit, branch, or tree; it reviewed the packet. State if
the target moved after pinning.
