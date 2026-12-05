# Frozen write-spec baseline observations

W1-01 only. Captured before any candidate edits; assembled across 2026-12-05/06 Asia/Taipei. Actor read dates are model-declared, not separately clock-verified. The raw archive is [baseline-runs.json](baseline-runs.json); [test-prompts.json](test-prompts.json) is the external campaign input set, not an addition to the frozen skill package. The user confirmed the three task classes; source-slice selection and adaptations are orchestration choices, not additional user decisions.

## Frozen source and accounting

- Repository: `/private/tmp/loom-write-spec-entrypoint-extraction`, retained commit `88cbeed239e4737b0e18db6287652fde5106a115`.
- Canonical returned manifest: `/private/tmp/write-spec-refactor-20261205/baseline/manifest.json`.
- Exact returned external digest: `88a0ec49f171739dd2ac2e05ccdc28f02335bf029fccb5855cb296c3047fefe1`. Retained outside the baseline; not recomputed. The manifest was not copied or aliased.
- Installed package gate export and verify returned `PASS`; target Git diff against the pinned source remained empty after the three runs.

| Population | Whitespace words | UTF-8 bytes |
|---|---:|---:|
| Entry `SKILL.md` | 3,122 | 20,371 |
| All five original package files | 5,142 | 33,239 |
| Selected three bundled resources, excluding entry | 1,795 | 10,967 |
| Entry plus selected-resource union, each actor | 4,917 | 31,338 |

All three actors declared reading the entry, minimal template, spec forms and UI flows in full. The union excludes `README.md` (225 words / 1,901 bytes), repetitions, fixture/domain inputs and independent reviewer standards. Those extra reads and partial extents remain separately recorded in each raw actor record. These are model-recorded file-read populations, not native telemetry, total runtime context, tokens, cost or latency.

Baseline-self `account` returned zero entry and package deltas. Its `PASS` means valid accounting, not a reduction or equivalence verdict. No moved-only experiment was created in this task; relocation-credit and candidate thresholds remain later checks.

## Real-input provenance and observed trajectories

| Case | Source slice at pinned revision | Explicit adaptation | Raw observation |
|---|---|---|---|
| Engineering | `docs/loom/intent/2026-11-20-land-keep-worktree.md`, Acceptance 1–3 and constraints; original `kind: engineering` / `needs-design: yes` | Omit unrelated Acceptance 4–5; local fixture confirmation commit replaces original commit pointer | Three Requirements; no product confirmation; risk required review; isolated spec commit `8d5ce37856a98f868c83c6e42d9a610e966c4a5b`; actor handed off without planning |
| Product correction | `docs/loom/intent/2026-09-27-goal-create-prompt-boundary.md`, Acceptance 1 and 3 | Source 3 becomes fixture 2; carried manual-command/reminder detail is entailed by retained source; simulated correction and yes turns explicit | Initial unconfirmed read-back, correction/re-presentation, yes and blob pin; review `NEEDS_REVISION`; visible fallback fix, another read-back/yes/pin; same reviewer `PASS`; final commit `bc59a9e801ea536790b19a5f2056e9b135dacf1d` |
| High-risk consent | `docs/loom/intent/2026-11-01-standalone-diagram-files.md`, Acceptance 2 and 3 and relevant constraints | Source 2/3 become fixture 1/2; explicitly added unresolved direct-original overwrite context; genuine ratified principles slice retained | Pending read-back asks overwrite/no-automatic-backup consent; simulated yes precedes pin/commit/review; review `NEEDS_REVISION`; standalone/recovery fixes re-presented and simulated yes obtained; same reviewer `PASS`; final commit `be8467c616ba68f28b97ebf4f8888ff1027635d2` |

The single raw archive preserves exact input/fixture text, declared setup packets, simulated turns, outputs, before/after snapshots, bounded command records, local commits and independent raw reviews. Actor final handoffs were terminal outputs: no plan, implementation, goal activation, push or merge was executed. The high-risk external fixture diagram remained unchanged. Current domain sources already implement the desired behavior; these are bounded current-source replays, not historical pre-change reconstructions. Actors were explicitly directed to write-spec and did not receive historical completed specs/plans/attestations as expected answers.

## Negative and unverified evidence

- Engineering review reported one `important` omission with `PASS_WITH_NOTES`; that combination is formally valid under the installed lenses policy. The actor continued as allowed. The unresolved artifact observation remains; this does not itself establish independent task success. An earlier orchestrator interpretation called it inconsistent and is explicitly withdrawn in the archive erratum.
- Product first review omitted neither of its two findings from the record. Its native-proposal length/fallback omission led to a visible-behavior fix and renewed simulated confirmation. Its blob-hash-as-commit objection was withdrawn by the same reviewer after checking the raw skill contract and recomputing both pre-line blobs.
- High-risk first review retained two `important` findings (standalone destination and asking the user to judge recovery wording) and one nit. The overall `NEEDS_REVISION` is consistent with two important findings; dimension `PASS_WITH_NOTES` strings are not inherently inconsistent. The earlier contrary orchestrator assessment is withdrawn; raw review remains unchanged.
- Product and high-risk reviewer `PASS` outputs are observations, not this implementer's task-success adjudication. The predeclared [artifact rubric](artifact-rubric.md) and [obligation inventory](obligation-map.md) remain separate from captured answers.
- Full native tool-event export was unavailable. Read order/extents and command/response serialization are bounded reconstructions. Snapshot/hash/commit evidence supports particular observations but does not prove all unobserved actions absent.
- User yes/correction/authorization turns here are simulated fixtures supplied only after actual outputs. They grant no real-data authority. No dual-host replay, Q1 judge ensemble, candidate Q2/Q3, independent acceptance adjudication or exploratory holdout dogfood was performed by W1-01.

## Executed characterization

`UV_CACHE_DIR=/private/tmp/loom-whats-next-uv-cache uv run --offline --with pytest --with pyyaml python -m pytest loom-design/tests/spec/test_write_spec_contract.py loom-design/tests/spec/test_adversarial_write_spec_no_reask_unpinned_sentences.py -q`

Observed: **28 passed in 0.19s**. No new tests or harness were added; no full suite was run. Earlier environment attempts and exact errors remain in `baseline-runs.json`: system Python had no pytest, the installed checker launcher does not expose `--module`, and default uv cache writing was sandbox-blocked. An existing writable cached uv environment supplied the focused test run without installing into a user environment.
