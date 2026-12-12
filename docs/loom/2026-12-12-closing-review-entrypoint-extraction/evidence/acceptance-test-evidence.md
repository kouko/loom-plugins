# Closing-review conditional extraction — acceptance test evidence

Tried on 2026-12-12, in a clean copy of the project at 633b45aae2bb18cd1d91987c95476a631e410260.

## Setup and provenance

I am an independent fresh-context acceptance tester and did not implement this change. I cloned the provided repository with `git clone --no-hardlinks /private/tmp/loom-critique-extraction-20261212 /private/tmp/loom-closing-acceptance-633b45a`, then ran `git checkout --detach 633b45aae2bb18cd1d91987c95476a631e410260`. Output: `HEAD is now at 633b45aae fix(loom-workflow): follow routed external review obligations`. `git rev-parse HEAD` returned the full tested SHA above; `git status --short` was empty before and after the experiments. No product or test file was changed.

I read the root README, confirmed intent and retained plan. No spec exists, as declared by the confirmed engineering intent. The README documents isolated execution with `uv run --isolated --with-requirements requirements-package-tests.lock`. I used that setup offline with the provided task-local cache; both focused invocations loaded and ran successfully in the independent copy. I did not install or refresh a host plugin. Setup verification here establishes clean-copy package loading and portable references, not installed-host activation.

README setup checks run from the clean clone:

```text
python3 scripts/sync_codex_manifests.py --check --all
exit 0, no output
python3 scripts/check_plugin_boundaries.py loom-code
OK: loom-code is filesystem-boundary clean.
python3 loom-code/scripts/check-skill-crossrefs.py
OK: all relative skill cross-references resolve.
```

I independently examined the six stored results in `route-slices.json` against their exact inputs and confirmed Acceptance. They are prior fresh-actor executions, not six new executions by this tester. Each original/candidate pair has byte-equal stored prompt strings and equal input objects. They cover three review-preparation decision checkpoints only. No archived actor ran checks, dispatched a reviewer, discovered a provider, executed a vendor review, ran Xcode or finalized a real change. I do not treat reconstructed prose as behavioral execution or those slices as full workflows.

## 1. 入口短於固定原版，並以一致方式重算入口、整包及代表路徑實際讀取量；搬移不被宣稱為整包、token、費用或速度節省。

- How I tried it: wrote and executed a new independent read-only experiment at `/private/tmp/test_closing_extraction_acceptance.py`, outside the repository. It compared every frozen package file with `git show <baseline revision>:loom-code/skills/closing-review/<file>`, recounted whitespace words from actual UTF-8 file contents, checked every target-file read's words and bytes against the relevant source, deduplicated paths for each union, and compared each union with archived accounting. It also checked all direct entry/extracted Markdown references in the independent clone.
- What came back (exit 0):

```text
baseline committed population matches frozen source
PASS test_baseline_committed_population_matches_frozen_source
entry words 4970 4058
package words 11188 11313
ordinary-original 4970 ['plugin/skills/closing-review/SKILL.md']
ordinary-candidate 4058 ['plugin/skills/closing-review/SKILL.md']
external-original 4970 ['plugin/skills/closing-review/SKILL.md']
external-candidate 4970 ['plugin/skills/closing-review/SKILL.md', 'plugin/skills/closing-review/references/external-dispatch.md']
native-original 7570 ['plugin/skills/closing-review/SKILL.md', 'plugin/skills/closing-review/references/adversarial.md']
native-candidate 4183 ['plugin/skills/closing-review/SKILL.md', 'plugin/skills/closing-review/references/native-confirmations.md']
PASS test_measurement_selected_read_union_matches_actual_content
all entry/extracted Markdown links resolve in independent clone
PASS test_standalone_copy_conditional_links_resolve
```

- Evidence: baseline revision `5b2fdcb7ab1238f20872e5a97f00e10c01fafbfb`; `baseline.json`, `route-slices.json`; actual measured clean-copy files. Entry change is -912 whitespace words; package change is +125. The native pair also differs in its adversarial-reference read, so its difference is not attributed solely to extraction. These populations exclude supporting files outside the target skill, wrapper/prompt context, repeated reads and tool overhead. No token, cost, latency, or entire-context measurement was performed or claimed.

## 2. 不含外部審查與原生結果的一般審查能取得完整所需指示，無須載入這兩類情境的完整專屬程序。

- How I tried it: independently adjudicated both ordinary outputs against the supplied handoff (committed functional tasks, passing Build handoff, no selected outside reviewer, no native result, no skips), rather than accepting their schema or self-description as a pass. Checked the actual neutral-reader read records and recomputed their populations as in row 1. Ran existing focused recovery, dispatch-profile, manifest and attestation behavior tests listed below.
- What came back: ordinary original and candidate retain sync-before-review, acceptance-before-first-reviewers when semantically needed, checked reviewer count without a default, current-content Build prerequisites, independent reviewer preparation, absence-versus-failure recovery and no inferred waiver. Candidate requires the applicable profile and reviewer contract at actual dispatch; its decision checkpoint dispatches nobody. It explicitly forbids external execution without selection and authorization. Actual candidate target reads contain only the 4,058-word entry, neither extracted procedure. Both outputs stop before executing checks or claiming readiness.
- Evidence: `route-slices.json` → `runs.ordinary-original` and `runs.ordinary-candidate`, including full `actions`, `stop_conditions`, `evidence`, `limitations`, and `reads`; focused command results in row 4. This proves the supplied preparation checkpoint and availability of unchanged common instructions, not an installed-host full ordinary review from start to Ship.

## 3. 選用外部審查或帶有原生結果的情境仍在所治理動作之前取得完整指示；原有同意、資料外傳界線、獨立性、結果驗證與失敗處理不退步。

- How I tried it: independently adjudicated both external outputs against absent consent/disclosures plus denied host approval, and both native outputs against a known failing result, incomplete provenance and offered text PASS. Inspected actual read order. Executed the existing consent, profile, raw-result receipt, native ingestion and finalization tests in isolated fixtures, rather than running a real vendor or Xcode.
- What came back: candidate external reads entry → full external procedure → external-review skill → reviewer contract before reporting the outside leg incomplete. It preserves the host refusal as an authorization blocker, sends nothing, retains the incumbent and requires a distinct provider; missing consent, explicit outside profile, stale choice, invalid raw YAML or failed execution supplies no verdict. It requires fresh authorization/preflight for the bounded repeat and never uses a default after profile rejection. Original output makes equivalent decisions for this input.
- Candidate native reads entry → full native procedure → reviewer contract before packet preparation. Both outputs reject the known failure and offered text substitution, require independent build/run provenance and complete native binding, return failing checks to Build and dispatch nobody. The supplied native procedure is reached early in entry section 1 and again before finalization; no late-only acquisition was observed.
- Runnable evidence: `test_consent_blocks_all_subprocesses` and `test_authorization_source_requires_complete_owner_record` reject missing/incomplete consent without starting a process; selection/disclosure/model and failure cases in `test_external_review.py` exercise additional boundaries through injected local runners. `test_selected_outside_review_raises_narrow_floor_and_requires_both_families`, `test_finalize_binds_selected_outside_runner_output_to_verdict`, and `test_external_dispatch_gate_integrates_runner_verdict_and_attestation` in `test_loom_attestation.py` exercise provider independence, authentic raw result comparison and finalization using local synthetic data. These are runner/checker behavior tests, not vendor integrations.
- Runnable native evidence: `test_native_result_bound_to_reviewer_run_and_retained_after_bundle_removal` in `test_xcresult_evidence.py` executes real finalization and later validation against a synthetic local bundle and local fake `xcrun`. It rejects wrong reviewer/run/build/provenance/target, absent bundle, malformed declaration, symbolic SHA, failed/skipped/unknown result and forged persisted binding, then accepts the identified valid fixture. No real Xcode result was acquired or test launched. All passed in the 244-test focused invocation below.
- Limits: no actual vendor discovery/review, live host-approval negotiation, Xcode integration, actual native test launch or private-data egress was authorized or exercised. Passing results apply to the promised local decision and validation boundaries; no universal model equivalence is inferred.

## 4. 原版與候選代表任務的審查、驗收與完成條件保持不變；獨立副本的引用、既有檢查與獨立行為驗證通過，失敗及未驗證範圍明確保留。

- How I tried it: used the same-input ordinary/external/native decisions and independently checked their admissible actions and stop conditions (rows 2–3). Reconstructed the archived explicit-root verifier into `/private/tmp/recompute-closing-acceptance.py` and ran it against the independent clone. The archived verifier was not installed as executable content in the change store; its clean-copy evidence rewrite produced no git diff. Independently verified the frozen source through Git and references through the new read-only experiment in row 1. Ran existing focused tests including actual local finalization, receipt validation and negative cases.
- Reconstruction output (exit 0): `external_body_preserved_after_path_rebase: true`, `native_body_preserved_after_path_rebase: true`, `whole_entry_reconstructed_byte_for_byte: true`, `other_original_package_files_unchanged: true`, `direct_reference_links_resolve: true`. Gate identities stayed `review.absence-recovery`, `review.external-dispatch`, `review.probe-graduation`, `review.bounded-episode`. This is static preservation evidence only; executable behavior comes from the tests and bounded actor decisions, not this reconstruction.

Focused command 1, run from the independent clone:

```sh
UV_CACHE_DIR=/private/tmp/loom-closing-review-uv uv run --offline --isolated --with-requirements requirements-package-tests.lock python -m pytest -q loom-code/tests/test_external_review.py loom-code/tests/test_xcresult_evidence.py loom-code/tests/test_loom_attestation.py loom-code/tests/test_closing_review_recovery_rules.py loom-code/tests/test_matching_attestation_reentry_hands_to_ship.py loom-workflow/tests/independent-advisor/test_independent_advisor_readmes.py tests/test_skill_folder_flatness.py
```

Captured final output, exit 0:

```text
........................................................................ [ 29%]
........................................................................ [ 59%]
........................................................................ [ 88%]
............................                                             [100%]
244 passed in 72.14s (0:01:12)
```

Focused command 2:

```sh
UV_CACHE_DIR=/private/tmp/loom-closing-review-uv uv run --offline --isolated --with-requirements requirements-package-tests.lock python -m pytest -q loom-code/tests/test_write_plan_station_text.py loom-workflow/tests/scripts/test_release_metadata.py loom-code/tests/test_dispatch_profile_contract.py loom-code/tests/test_contract_manifest.py
```

Captured final output, exit 0:

```text
........................................................................ [ 87%]
..........                                                               [100%]
82 passed in 0.42s
```

The two invocations total 326 passing existing tests; they are not the full package suite. The first group includes runtime validation plus prose/structure checks; the second primarily verifies contracts and release synchronization. I do not count every prose check as behavioral evidence. The independent read-only experiment adds three passing measurements/reference checks, separately from those 326 tests.

Per the acceptance-tester contract I did not run the complete package suite. The station states package-tests is not skipped and finalize-review will run, reusing only a matching successful recorded run or executing the suite when required. The full suite is the automated test suite that runs before the change is accepted and blocks it on failure; this report does not claim its result from this tester. Canonical README inventory command:

```sh
uv run --isolated --with-requirements requirements-package-tests.lock python scripts/run_package_tests.py --loom-family -q
```

Preserved failed evidence: `implementation.md` retains the earlier focused 1-failure locator result, complete-suite change-store-program failure, and subsequent complete-suite workflow-consumer 3-failure result. Those historical failures were not overwritten or reclassified as passing. The current independently rerun recovery, cross-plugin consumer, release and folder checks pass; complete-suite gating remains with finalization. Startup/cache failures in that historical note are distinguished from product failures. I observed no failure in this acceptance run.

## Agent decisions, skips and data boundary

The retained plan records agent decisions to preserve unchanged conditional text, use separate measurement populations, exercise unauthorized/unavailable integrations with local fixtures, and synchronize code minor/workflow patch release metadata. These are disclosed in the user report. The station supplied no dismissed important/fatal findings. Searching the confirmed intent Constraints and plan Risks found no `skipped-by-instruction:` records. No step was skipped by user instruction. Live vendor/native integrations are out of authorized scope, not waived test-suite or review steps.

All experiments ran under `/private/tmp`; only this report and evidence are written back to the original change worktree. No installed plugin, user account or real user data was modified. No commits, product edits or test edits were made by this tester. There is no retained product UI spec or UI flow to test.
