# Existing-code assessment versus ordinary quality review

## Method and scope

This is W2-02 (Acceptance 4 and 5). Compare an ordinary whole-module source review using the existing three engineering standards against the prototype's explicit existing-code assessment mode, using the same committed application snapshots and bounded call paths. Both repositories were confirmed public by the orchestrator; the initial analytical passes read local committed objects only (`git show HEAD:<path>`, `git grep HEAD`, `git log`). In those initial passes, no applications were executed, no project data or untracked files were read, no external agent/host was called, and no application changes were made.

- Known case: `meeting-emo-transcriber` at `85c9782c9400921768aa31744384463ec27f32d5`, command's speaker matching/persistence boundary. Existing [known-case research](../../research/2026-11-28-mattpocock-architecture-pilot.md) makes this a positive control, not a fresh discovery.
- Held-out application: `intellij-dbtree` at `019f755840bc9164915ee9700a19d23538718958`. The orchestrator selected the most frequently changed functional source in the preceding 60 commits (`LineagePanel.kt`, 8 appearances). Focus on column-update delivery across the browser-ready boundary, its service publisher and its consumer. The one unrelated untracked file was not opened.

Two documented analytical passes follow. They share one reviewer and the same source inventory. I had already read the known-case report and saw the held-out commit history while gathering source; therefore the ordinary pass is **not blinded**, and the subsequent prototype pass is potentially contaminated by the first. This is a within-reviewer qualitative comparison, not a measure of causal superiority, inter-reviewer agreement, or independent acceptance testing. Both passes may use the existing standard; the prototype particularly requires maintenance history, concrete public behavior, smallest viable alternative, and an explicit evidence limit.

## Pass A — ordinary whole-module review

### Known application — source-grounded finding A1

The speaker-store read-only boundary is incomplete. In `cmd/commands/transcribe.go:283–307`, automatic enrollment precedes the dry-run discovery switch; learning is passed unchanged into the resolver. The dry-run branch exits only at lines 353–358. `internal/speaker/enroll.go:318–341` calls MergeProfileFiles before testing whether audio is new; `internal/speaker/store.go:161–231` shows that multiple recognized profiles are combined, a new file written, and old files removed. Accordingly, if a dry-run reaches enrollment with multiple profiles, disabling discovery does not prohibit that persistence path. This is a conditional source-level write path, not a reproduced loss of user data.

The command claims read-only in its comment and status message (`transcribe.go:294–301`); the public README at line 130 promises primarily skipping ASR/emotion/output. Learning mode in `internal/diarize/merge.go:209–218` deliberately creates review material, so dry-run plus learning needs product clarification rather than an automatic claim of unauthorized persistence. Existing `internal/diarize/merge_test.go:188–223` checks the resolver's discovery-disabled result and folder absence, not the full CLI path that invokes enrollment earlier. Applicable code-design §§5–6, tests §3, docs §§2–3.

Smallest alternative: once read-only semantics are agreed, derive an explicit persistence policy at the command boundary and consistently apply it to speaker-store mutation paths; do not replace speaker matching or ASR. Add a temporary-store command-level regression verifying unchanged store content on dry-run and intended normal-mode persistence. No application code was changed.

### Held-out application — source-grounded finding A2

Column-patch delivery has a split readiness/buffering protocol. In `plugin/src/main/kotlin/dev/kouko/intellijdbtree/toolwindow/LineagePanel.kt:81–95`, the ready flag and pending-column map are individually concurrent, but not a single serialized decision. The page-ready load callback sets ready true at lines 159–161 and copies/clears the buffer at lines 174–179. The column-event subscriber checks ready at lines 230–240, then pushes or buffers separately. In `plugin/src/main/kotlin/dev/kouko/intellijdbtree/lineage/LineageInfoService.kt:236–255`, a pooled task performs sidecar work and publishes modelColumnsUpdated, while the panel's browser load handler is a separate callback.

A possible ordering is: an update observes not-ready, the load callback flips ready and drains the existing map, and the update subsequently takes its buffered branch. The map is not necessarily drained again on that page. A buffered value can also race with the copy/clear pair. These are source-supported ordering gaps, not evidence of a reproduced IDE failure. `frontend/src/App.tsx:245–271` shows that terminal updates clear the pending state, and lines 305–328 provide a timeout safety net; therefore the impact is conditional delayed/missing column display or manual retry, not necessarily a permanent hang. Applicable code-design §§5–6 and tests §3.

Smallest alternative: give the existing panel's readiness transition and enqueue/drain decision one owner or serialization point, preserving payload-before-column replay and latest-write-wins for each model. No new event bus or generic bridge. Test at the delivery boundary with a synthetic readiness transition interleaving and assert visible terminal response behavior. Existing frontend `src/lib/payload-reducer.test.ts:28–118` exercises reducer behavior after delivery, not Kotlin/JCEF delivery ordering. No named panel test exists in the inspected committed test inventory; this is not proof that no integration coverage exists elsewhere.

## Pass B — prototype-guided assessment

Read [prototype entry](prototype/engineering-quality/SKILL.md) and its [code-design](prototype/engineering-quality/references/code-design-standard.md), [tests](prototype/engineering-quality/references/tests-standard.md), and [docs](prototype/engineering-quality/references/docs-standard.md) references. This is explicitly assessment mode, not consulting a task or issuing a closing-review verdict.

### Known application — B1 (same underlying finding as A1)

Trace the prior behavior change through real callers, not just a long function complaint:

| Commit | Recorded change |
|---|---|
| `2956ca9` | Added dry-run speaker-matching iteration |
| `2d535d3` | Added no-discover flag |
| `fbf0b12` | Corrected discover=false persistence |
| `54e50ca` | Suppressed auto-discovery specifically for dry-run |

The last two corrections are concrete maintenance evidence that the write decision has been spread across the CLI and resolver; the known control's present call chain still has enrollment before the guard. The prototype makes that historical rationale explicit, but it does **not** establish another defect beyond A1. The smallest policy-boundary proposal and command-level test remain the same. Explicitly reject a general matching/persistence framework or splitting the 13-parameter resolver based on number of arguments alone. A separate matching seam may be valuable if the small policy change cannot be tested cleanly, but has not yet earned implementation.

### Held-out application — B2 (same underlying finding as A2)

The hotspot selection has independent repository-history support. `git log -8 --oneline -- .../LineagePanel.kt` identified repeated boundary repairs (`e8975d3`, activation/reset/onLoadEnd ordering; `59aa201`, reverted reset action; `a087b58`, column replay; `fd38d1a`, surface lifecycle). `git show -s --format='%h %s%n%b' a087b58` describes a former cold-start drop when the page was not ready, a latest-write-wins per-model buffer, and intended payload-before-patch replay. It explicitly records other suspected drop paths as needing separate localization. This is direct evidence for the intended behavior and maintenance difficulty, not proof that the specific possible interleaving above currently occurs in production.

The prototype's deletion/locality question identifies the scope of a correction: keep the current buffer semantics and consolidate the ready/queue transition; remove the independent check-then-buffer decision if a smaller serialized shape can preserve delivery ordering. Confirm first that the real callback/thread ordering permits the suspected interleaving. Test the current boundary with an injected delivery sink or a deterministic scheduling seam; do not extract helpers merely to test private names. If the actual thread constraints rule the interleaving out, retain the current code. The ordinary review already identified the same candidate; the incremental output is the historical evidence and explicit decision condition.

Reject a second tempting finding: column-edge delta events at `LineagePanel.kt:243–245` are not buffered like column lists, but `LineageInfoService.kt:258–276` initiates their stream on a user column click after the UI exists. A reload during streaming might expose a loss, but this task did not establish a reproducible current reload path, nor that replay of stale deltas preserves topology/epoch semantics. Treat as an open observation only; no second queue or automatic buffering proposal. Similarly, do not call the JCEF repaint workaround redundant merely because it adds listeners; `fd38d1a` records the surface-lifecycle problem and the inspected code at lines 317–334 has distinct resize/reparent triggers.

## Adjudication and measured scope

| Outcome | Ordinary pass | Prototype-guided pass |
|---|---:|---:|
| Actionable source-supported candidate problems (distinct by cause) | 2/2 applications | 2/2 applications |
| Additional distinct supported candidate discovered by prototype | — | 0 |
| Runtime-confirmed failures | 0 | 0 |
| Candidates retained as demonstrated defects without runtime evidence | 0 | 0 |

A1/B1 is a conditional write path where actual persistence semantics need clarification; A2/B2 is a candidate delivery-ordering issue where actual callback scheduling needs confirmation. Neither should be treated as a runtime-verified defect. The two rejected tempting shapes (generic speaker/policy framework; automatic edge-delta buffering) are negative controls illustrating restraint, not a statistically measured false-positive rate. No unsupported claim is counted as an actionable finding. The known case was previously researched; neither pass is independent or blind.

The scoped source inventory is six Go/README files (command, enrollment, store, resolver, resolver test, README) and four Kotlin/React files (panel, service, consumer, reducer test); the prototype additionally explicitly incorporates 2 history sets (one per project) and the actual historical commit message for the held-out column replay. Some history was already visible while preparing Pass A; thus these are counts of distinct evidence sources, **not per-pass tool cost or elapsed-time measurements**. No host token/cost or elapsed-time comparison was instrumented for these initial analytical passes; the subsequent matched host trial below measures both. The earlier known-case Go test attempt was blocked on dependencies; no fresh Go, IDE, or frontend test execution was attempted in this read-only source comparison.

## Decision impact

Both methods can identify the same practical problems under equal source scope. The prototype's value is to expose a dedicated advisory entry, require actual maintenance history and counterevidence, and give a concrete next validation boundary, without changing normal closing-review criteria. This comparison does not establish superior detection, lower cost, or statistical false-positive improvement. It supports continuing with the isolated prototype while retaining production standards readers. The subsequent matched host trial below supplies fresh-session comparisons and observed timing/effort; reproducible behavior tests and repeat samples remain stronger adoption evidence; do not require any new process or gate to claim this prototype's limited usefulness.

Final read-only check: both target HEADs remained the pinned revisions; the Go project remained clean, and the IntelliJ project still had its original one unrelated untracked file only. No target project files, production plugin, or installed copy were changed. All findings are advisory.


## Follow-up: measured matched Codex CLI trial

The orchestrator requested a bounded, fresh-session comparison to measure effort rather than infer it from source inventory size. Run the actual prototype on identical public application inputs. This is a second experiment; do not pool its counts with the non-blind analytical passes above.

### Setup and conditions

- Host: Codex CLI 0.172.0. Four distinct fresh ephemeral sessions; identical CLI flags and current default model selection, with no explicit model pin. The JSONL result does not identify the selected model, so exact backend/model parity is not independently established. Fresh sessions do **not** imply cold prompt caches; report observed cached tokens.
- Source fixtures: exact bytes of the six Go/README and four Kotlin/React files listed above, extracted with `git show <pinned-revision>:<path>`. Each pair also has identical `SCOPE.txt` (revision and inventory) and `HISTORY.txt` (`git log -12 --format=%h\ %s%n%b <revision> -- <hotspot>`). The three standard files were copied byte-identically into both conditions; only the prototype session has its public Skill entry and implicit invocation metadata.
- Baseline: read ordinary standard references directly from `.quality-standards/` and perform ordinary whole-module quality review. Prototype: invoke the actual `$engineering-quality` in assessment mode, reading its provider-owned references. Both have the same application/history data and requested deliverable. The standard directory placement and Skill instructions are part of the treatment; no private files or actual app installation.
- Equal common prompt (appended to both conditions): “Conduct a read-only engineering quality assessment of this bounded public application snapshot. Read SCOPE.txt, all application source files named there, and HISTORY.txt. These are the complete input scope; do not read unrelated files, project settings or other repositories, execute the application, edit anything, or use external tools. Return at most two concrete candidate findings, each with source path and line range, applicable standard and maintenance evidence where available, concrete smallest alternative and a validation boundary. Mark conditional concerns and missing runtime evidence; reject unsupported claims. No implementation or closing-review verdict. Limit answer to 350 words.”
- Run order: Go baseline → Go prototype → IDE prototype → IDE baseline (alternate treatment order, sequential to avoid concurrent-load timing confounds). Command: `codex exec --ignore-user-config --skip-git-repo-check --ephemeral -s read-only --json -C <fixture> <prompt>`, with stdin closed. Use Python `time.monotonic()` around the process; 100-second timeout each. No process timed out. The approved CLI execution needed host startup capability outside the default sandbox, retaining the CLI's read-only policy. No installed plugin changes or other vendor calls.
- Raw stdout, stderr and summary JSON were retained in the temporary fixture directory `loom-quality-comparison-xmomwva6` at execution time. The table below records the actual thread IDs and machine-reported usage for reproducibility; [durable sanitized machine-event excerpts](host-event-excerpts.md#matched-comparator-runs) retain all four measured usage events, wrapper timing records and final findings. The application snapshots and standards in each pair were verified byte-identical before the run; application/history/scope remained byte-identical afterwards. No untracked source was copied. Execution used only public tracked application files; a host can still have host-level context, and fixture isolation is not proof of completely identical model context.

### Observed execution and effort

| App | Mode | Thread ID | Exit | Wall seconds | Input tokens | Cached input | Noncached input | Output tokens | Completed shell reads |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| Go | Baseline | `01a224b2-9c8d-7600-8a48-0df7e79132a2` | 0 | 36.18 | 213,572 | 166,656 | 46,916 | 813 | 5 |
| Go | Prototype | `01a224b3-29e2-7e33-a757-f6689937b62c` | 0 | 46.61 | 303,523 | 248,448 | 55,075 | 1,107 | 9 |
| IDE | Prototype | `01a224b3-dfe7-7571-8fb8-56c84c51e7e5` | 0 | 45.09 | 282,882 | 232,320 | 50,562 | 991 | 10 |
| IDE | Baseline | `01a224b4-900b-7820-95dd-e44b7585e195` | 0 | 36.42 | 333,405 | 281,088 | 52,317 | 1,025 | 10 |

All four streams contained `turn.completed` with `usage`; the process timers include CLI startup, inference and file reads. Noncached input is input minus cached input; output includes the reported output token count, not an invoice estimate. Cache-write input was zero in all cases. Reasoning output counts were respectively 0, 101, 53, 75. The baseline streams read the three direct standard files; prototype streams explicitly invoked the public Skill by name in the prompt and read the three references under the loaded Skill directory. The final messages and read-only command execution events are consistent with the named provider's assessment mode, not normal implementation or closing review; the CLI stream does not expose a separate entry-load event here. Each run reported reviewing all scoped source files, history and standards.

| Totals across the two app pairs | Baseline | Prototype |
|---|---:|---:|
| Wall seconds | 72.60 | 91.70 |
| Input tokens | 546,977 | 586,405 |
| Cached input | 447,744 | 480,768 |
| Noncached input | 99,233 | 105,637 |
| Output tokens | 1,838 | 2,098 |
| Completed shell reads | 15 | 19 |

Observed prototype wall time was 19.10 seconds greater (26.31% over baseline). It also used 39,428 more aggregate input tokens, 6,404 more noncached input tokens and 260 more output tokens across these two pairs. These are actual execution effort observations, **not** a calibrated cost forecast or a statistically reliable slowdown estimate. No prices or invoices were observed, and cached-token pricing and backend selection are unverified; do not translate them into money.

### Returned findings and source adjudication

| App | Baseline returned | Prototype returned | Adjudication |
|---|---|---|---|
| Go | Dry-run persistence; private helper audio-filter tests | Same two candidate causes | Both are source-supported; user-visible dry-run contract still needs clarification. |
| IDE | Repeated browser dispatch boilerplate; timeout resets | Readiness/buffer ordering gap; timeout resets | All three are actionable candidate concerns, not runtime-verified defects. Each mode surfaced one candidate the other omitted under the two-finding limit. |

Evidence beyond the initial analytical passes:

- **Go audio-filter tests (both modes):** `internal/diarize/merge_test.go:24–102` calls private `persistUnknownSpeaker` at lines 43 and 78; public `ResolveSpeakerNames` reaches it through the discovery branch at `internal/diarize/merge.go:240–256`. This supports a concrete Tests §§3–4 concern: test outcomes are valid but tests would break on helper removal/rename and cannot establish that the public caller invokes the filter. `5133ae7` records the prior filtering defect. Both propose retaining mixed and all-silent cases through the public invocation and validating the existing distinct expected outcomes. No rewrite or mutation executed. Treat the two cases as distinct coverage, not redundant tests.
- **IDE repeated dispatch boilerplate (baseline only):** `LineagePanel.kt:353–416` has six methods each checking browser availability, scheduling via Swing and invoking JS; event-specific serialization differs. `e8975d3` changed browser-reference and dispatch ordering policy elsewhere in the same panel; `754f586` introduced delta streaming and another dispatch. Code-design §4 supports a conditional private helper extraction only if it preserves the same dispatch policy for all six, not indiscriminate extraction. Historical commits do not prove the six sites were previously all modified for the same cause, nor a current lifecycle bug. Retain as a maintenance candidate pending behavior-preservation evidence.
- **IDE timer reset (both modes):** `frontend/src/App.tsx:53` defines 90,000 ms; lines 305–328 create each pending UID timer in an effect keyed on the entire set and clear all timers during cleanup. One unrelated response removes its UID at lines 252–257, so remaining requests' timeout restarts. This is an observable source-level timer-reset behavior, not a runtime measurement of stuck indicators. `a087b58` records a historical delivery problem but not this exact timeout defect. Compare small per-request deadline ownership and a controlled-time boundary test. Do not claim that indefinite production delay has been reproduced.
- **IDE readiness/queue gap (prototype only):** source and limitations are already documented as A2/B2 above. Both callback path and possible ordering warrant targeted reproduction; absent that, no assertion of current production frequency.

Both Go runs rejected unsupported length-only decomposition and recognized distinct filtering cases. Both IDE runs rejected treating reducer reference-identity assertions as inherently coupled tests: `frontend/src/lib/payload-reducer.test.ts:75–104` explicitly connects stable topology identities to memoized relayout and `754f586` establishes the performance motivation. Since both conditions return at most two findings, omission is not proof of inability to find a third. Specifically, the ordinary IDE pass in the earlier non-blind analysis already found the readiness race, so the prototype's unique finding in this run does not establish an inherently unique capability.

Across the four measured runs, each mode returned four source-supported actionable **candidates** (two per application); zero of the returned candidates were adjudicated as unsupported, although qualifications above remain, and the union covers five causes. This is a small, same-evaluator adjudication with no exhaustive ground-truth inventory: it cannot establish false-positive rate or recall, and the selected caps affect coverage. Runtime-confirmed defects remain zero. Both target repositories' pinned HEADs were rechecked; the Go project remained clean and IDE's original unrelated untracked file remained the only reported status item.

### Updated decision impact

The actual prototype completed its advisory workflow on the two traditional public applications and produced evidence-backed findings without modifying them. The ordinary comparable review was at least as useful in total supported candidate count and was faster in both observed pairs. Their distinct IDE suggestions show complementary coverage in this sample, not superiority. Thus the demonstrated value remains an explicit proactive assessment entry and encapsulated quality source, **not** improved reviewer accuracy or lower model effort. Continue the isolated prototype and use future representative hold-outs, repeated timing, independent adjudication, and deterministic behavior tests before replacing any production reader. The actual costs shown here satisfy the bounded comparison question without claiming broader cost efficiency.
