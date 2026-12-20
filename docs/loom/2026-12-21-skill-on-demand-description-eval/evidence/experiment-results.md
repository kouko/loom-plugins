# Description selection experiment

Retain the current production description. The challenger demonstrated no target-selection gain and did not satisfy the frozen development adoption rule. No production, test, release or version file changed.

## Frozen inputs and execution

Snapshot manifest SHA-256: `f09a4700a0f0fa78c560d27c739c5b9ac5000c225c53bdca29f4a91fa13d943e`. All 35 source hashes and all six input hashes matched before the first trial and after completion. Sealed files were initially hashed as bytes, without reading their content. Source snapshots, cases, protocol and literal expected selections were never edited during trials after the recorded `a29a561e` pre-trial freeze; W1 had documented delivery, router and language corrections before any observation.

`trial-freeze.json` records the exact 196-character baseline (K), the exact initial 190-character challenger (M), randomized neutral arm order M then K, packet paths and hashes. Only the target description varied. There was no second wording revision: observed disagreements involved an auxiliary visualization helper rather than the target boundary. `development-observation.md` records that decision. Every discordant initial development pair was repeated twice; `repeat-freeze.json` preserves the inputs. `final-decision-freeze.md` froze retention and the reporting-only challenger before either final file was opened. Final results cannot rescue this development-ineligible challenger.

There were 48 fresh native selector contexts: 24 initial development runs, eight prescribed repeat runs and 16 final runs. Each received one neutral packet path, one unlabeled request and the entire ordered 35-row name/description catalog. Each selector was spawned with `fork_turns: none`, no model/effort overrides, and the identical delivery instruction recorded in `initial-trial-settings.json`. No actual skill query or task execution was requested. The driver executed sequentially and never received or scored expected selections. The initial six selectors were dispatched directly by the implementer; the remaining 42 were dispatched by its execution-only driver.

The installed dispatch oracle was invoked before each selector and fed each completion. Observable portable main model and effort were null, capabilities empty, inheritance guaranteed: every selector resolved to `inherited`, no overrides. Successful feedback was `routed`; this denotes structurally usable selection-only completion, not agreement with the expected answer. No model name or backend setting was invented. The native agent identifier is its canonical task name. Individual selector tool traces were not exposed to the dispatcher, so initial-read/no-further-tools compliance is based on the instructions and observed returns rather than a complete independent tool audit.

## Scores against the unchanged literal oracle

Full correctness requires an allowed leaf, permits only the listed optional routers, and permits no selection when the oracle says none. Target misses and false positives are scored separately. No router was selected in any returned answer. All names were explicit full catalog names; no ambiguous normalization was needed. Every raw return was manually read against its parsed selection. None was malformed.

| Split / round | Arm | Full correctness | Target misses / required | Target false positives / forbidden | Non-target mismatches / runs |
|---|---|---:|---:|---:|---:|
| Development 1 | K | 12/12 | 0/6 | 0/6 | 0/12 |
| Development 1 | M | 10/12 | 0/6 | 0/6 | 2/12 |
| Development 2, discordant cases only | K | 1/2 | 0/0 | 0/2 | 1/2 |
| Development 2, discordant cases only | M | 1/2 | 0/0 | 0/2 | 1/2 |
| Development 3, discordant cases only | K | 2/2 | 0/0 | 0/2 | 0/2 |
| Development 3, discordant cases only | M | 1/2 | 0/0 | 0/2 | 1/2 |
| Final, reporting only | K | 7/8 | 0/4 | 0/4 | 1/8 |
| Final, reporting only | M | 7/8 | 0/4 | 0/4 | 1/8 |

Zero over zero means that no required-target case belonged to that repeat population; it is not a measured success rate. Repeated cases are not additional unique requests.

| Split / round | K zh-TW | M zh-TW | K English | M English |
|---|---:|---:|---:|---:|
| Development 1 | 6/6 | 5/6 | 6/6 | 5/6 |
| Development 2 | 0/1 | 0/1 | 1/1 | 1/1 |
| Development 3 | 1/1 | 0/1 | 1/1 | 1/1 |
| Final | 4/4 | 4/4 | 3/4 | 3/4 |

These are full-selection counts. Within each language in initial development, each arm has misses 0/3 required and false positives 0/3 forbidden. Within each language in final, each arm has misses 0/2 required and false positives 0/2 forbidden. Each repeat round contains one forbidden case per language, so each arm has false positives 0/1 and misses 0/0 within each language.

All initial development pairs except development-10 and development-12 matched correctly in both arms. On development-10, M/K full correctness across rounds was false/true, false/false, false/true. On development-12 it was false/true, true/true, true/true. Thus the initial auxiliary differences did not persist in all three observations, and no challenger advantage appeared. In final, both arms matched on seven cases and both added the same auxiliary helper on final-sealed-07. There was no baseline-correct final selection lost and no target-boundary regression, but this final tie cannot establish development eligibility.

Every non-target mismatch was an added `loom-workflow:loom-visualization` beside the correct engineering-quality or critique leaf. These are disagreements with the narrow frozen allowed list, not established errors in skill-on-demand selection or real-host behavior. The visualization description covers clear coding-chat prose, and inherited host guidance can encourage it for substantive answers. Neither the oracle nor the target wording was retrospectively revised to accommodate these observations. No causal worsening claim follows from the arm difference.

## Evidence and limits

`trial-NNN-raw.txt` preserves all exact final text, including failures. `packet-inputs.json` preserves each exact packet JSON string; its UTF-8 bytes reproduce the per-run packet hash. Catalog hashes use UTF-8 `json.dumps(catalog, ensure_ascii=False)` with Python's default separators, without a trailing newline. Packet serialization uses the three ordered keys instruction/request/catalog, `ensure_ascii=False`, indentation two, plus a final newline. The delivery instruction, newline and neutral packet path constitute the prompt; packet hashes refer to the exact packet payload, not a provider-internal serialized chat envelope, which is unavailable. No permanent evaluator was added.

`parsed-selections.json` records names and separate metrics per run; `paired-scores.json` records every paired comparison. `prompt-and-output-hashes.json` preserves each exact delivered prompt (one newline before the path, no trailing newline), its SHA-256 and the raw-output SHA-256. `initial-trial-settings.json` and `driver-ledger.json` retain profile inputs/results, identifiers and availability separately from scoring. Frozen mapping/order files connect all raw runs to their cases and arms. The original request and expected files remain the independent oracle.

This is a bounded synthetic description-selection simulation. Installed global metadata and higher-priority host instructions still exist; the supplied catalog cannot replace them. Model identity/settings and independent tool traces are unavailable, order was frozen rather than counterbalanced, and native model nondeterminism remains. No statistical reliability, real-host automatic loading, execution quality, discovery quality or network permission claim is supported. Focused production tests were not run because no production or test files changed; root-level build verification remains the orchestrator's responsibility.
