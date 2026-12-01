# Reuse existing Swift verification — plan
intent: 2026-12-01-swift-test-reuse@930f32fa
charter: 1.1

## Current State Evidence
- Forward: loom-code/scripts/loom_checker/command_handlers/finalize.py `_finalize` checks suite membership before execution evidence, rejecting the recovered Refs input.
- Reverse: loom-code/scripts/loom_checker/attestation.py `validate_attestation` validates runner evidence without repeating suite collection; generation and validation must remain consistent.
- Error: loom-code/scripts/loom_checker/probes.py `suite_collection` returns false for unsupported shell and xcodebuild commands, indistinguishable from proven non-membership.
- Data: docs/loom/research/2026-12-01-swift-test-reuse.md records source and installed 3.96.0 reproductions; `_runner_evidence` accepts the isolated historical confirmation.
- Boundary: loom-code/scripts/loom_checker/helpers.py `PROGRAM_SUFFIXES` omits Swift; adding the suffix alone does not repair suite membership.

## Task DAG

### Wave 1 — Evidence and discovery
**W1-01 Distinguish unsupported collection and validate reused execution** after: none acceptance: 1,2,3
- Files: loom-code/scripts/loom_checker/probes.py (entry: suite_collection), loom-code/scripts/loom_checker/command_handlers/finalize.py (entry: _finalize), loom-code/scripts/loom_checker/attestation.py, loom-code/tests/test_probe_confirmation_finalize.py, loom-code/tests/test_probe_language_suite_collection.py, loom-code/skills/closing-review/references/adversarial.md
- Test: Existing confirmation/collection cases; A1 positive: reused-confirmed; negative: missing-confirmation. A2 positive: passing-evidence; negative: skipped-wrong-stale. A3 positive: mixed-swift-frameworks; boundary: arbitrary-paths. New cases detect unsupported collection falsely denying existing artifacts.
- Risk: agent-decided — reuse existing reviewer evidence, distinguish unsupported from negative collection, preserve supported collector failures. Existing test_probe_confirmation_finalize.py and test_probe_language_suite_collection.py coverage widens; no Swift/project-name special cases or complete native adapter.

**W1-02 Recognize Swift executable content** after: W1-01 acceptance: 4
- Files: loom-code/scripts/loom_checker/helpers.py (entry: tree_programs), loom-code/tests/test_adversarial_probe_cap_coverage.py
- Test: Reuse program discovery/cap tests; A4 positive: swift-ordinary-file; boundary: ordinary-nonprogram. New case detects omitted nonexecutable Swift source in shared discovery.
- Risk: agent-decided — add Swift to shared program recognition; preserve existing cap and concern rules. Existing test_adversarial_probe_cap_coverage.py coverage widens; no changes to unrelated suffixes.

### Wave 2 — Delivery coherence
**W2-01 Release and retain evidence** after: W1-02 acceptance: 5
- Files: loom-code/.claude-plugin/plugin.json, loom-code/CHANGELOG.md, loom-code/README.md, loom-code/README.ja.md, loom-code/README.zh-TW.md, README.md, loom-code/tests/test_write_plan_station_text.py, derived plugin manifests
- Test: A5 positive: synchronized-release-and-suite; negative: mismatched-release-pin. Existing release synchronization test plus full package inventory; retain focused RED/GREEN and real-project acceptance evidence.
- Risk: agent-decided — minor bump for evidence-contract guidance; generate derived manifests using scripts/sync_codex_manifests.py --all before closing review. Real app acceptance uses disposable copies and avoids clipboard/UI side effects.

### Wave 3 — Adversarial correction
**W3-01 Reject ambiguous declarations independently of source formatting** after: W2-01 acceptance: 1,2,3
- Files: loom-code/scripts/loom_checker/attestation.py (entry: reused_swift_confirmation_failure), loom-code/tests/test_swift_same_line_ambiguity.py, docs/loom/2026-12-01-swift-test-reuse/evidence/probes/test_swift_same_line_ambiguity.py
- Test: A1 positive: existing-reused-confirmed; negative: same-line-ambiguity. A2 positive: unique-declaration; boundary: multiline-ambiguity. A3 positive: existing-mixed-swift-frameworks; negative: duplicate-method. Reuse existing confirmation tests and graduate the adversary's demonstrated RED program unchanged.
- Risk: agent-decided — count declarations in committed source rather than matching physical lines. Existing confirmation coverage is preserved; no Swift semantic parser. Move the adversary program unchanged into the permanent suite before final review.

**W3-02 Carry Swift mapping through reviewer contracts** after: W3-01 acceptance: 1,2,3
- Files: loom-code/scripts/loom_checker/reviewers.py (entry: outside_verdict_failure), loom-code/agents/reviewer.md, loom-code/skills/closing-review/SKILL.md, loom-code/tests/test_external_review_adversarial.py
- Test: A1 positive: mapped-confirmation-accepted; negative: missing-required-fields. A2 positive: legacy-confirmation-preserved; negative: malformed-mapping. A3 positive: mapped-source-independent-stem; boundary: outside-review-receipt. Extend existing receipt cases for the omitted optional mapping field.
- Risk: agent-decided — propagate the existing new mapping unchanged through reviewer output, orchestration and outside receipt checks; preserve old confirmation shape. Existing test_external_review_adversarial.py coverage widens; no new reviewer process or authorization.

**W3-03 Preserve non-Swift graduated discovery** after: W3-02 acceptance: 4,5
- Files: loom-code/scripts/loom_checker/probes.py (entry: graduated_probe_programs), loom-code/tests/test_adversarial_probe_cap_coverage.py
- Test: A4 positive: unknown-swift-counted; boundary: unsupported-non-swift-preserved. A5 positive: existing-cap-regressions; negative: over-cap. Extend existing discovery cases for unknown collection's capability boundary.
- Risk: agent-decided — unsupported non-Swift collection remains excluded from graduation as before; Swift unknown collection counts. Preserve proven collection and existing collector-error behavior. Existing cap coverage widens without changing limits or expanding framework support.

### Native-result extension — user confirmed 2026-12-01

The user explicitly requested the minimum native Xcode result reader for both GUI and CLI, after research/02-project-result-acquisition.md demonstrated real GUI acquisition. This extends the same unmerged Swift reuse task; earlier evidence remains historical for A1–5, not proof for A6–7. The existing attestation must be replaced after new functional content passes Build and fresh closing review. No spec is needed for this internal evidence change.

Agent-decided native boundary: accept a completed result-bundle path and target-qualified native test ID; one module reads summary and tests using the measured schema. Retain a normalized immutable snapshot and digest for later attestation validation, independent of DerivedData lifetime. The current reviewer separately confirms the identified run's committed source/build, source artifact and native identity, bound to that run and snapshot; neither a fresh read, file timestamp nor a HEAD claim proves build freshness. Reject unknown schemas, incomplete bundles and known negative outcomes without text fallback. Native identity replaces global method-name uniqueness only on this route. A preexisting GUI report proves ingestion, not new acceptance for this Loom revision.

### Wave 4 — Native Xcode evidence
**W4-01 Read and bind native Xcode results** after: W3-03 acceptance: 1,2,3,6,7
- Files: loom-code/scripts/loom_checker/xcresult.py (entry: native result acquisition and validation), loom-code/scripts/loom_checker/command_handlers/finalize.py (entry: _finalize), loom-code/scripts/loom_checker/attestation.py (entry: check_attestation_evidence), loom-code/tests/test_probe_confirmation_finalize.py, loom-code/tests/test_xcresult_evidence.py
- Test: Extend existing finalize fixtures; A1 positive: native-reused; negative: missing-reviewer. A2 positive: matching-pass; negative: skipped-failed-zero. A3 positive: existing-native-result; boundary: route-independent. A6 positive: gui-cli-shared-results; boundary: duplicate-display-parameterized. A7 positive: current-bound-run; negative: stale-wrong-target-incomplete. Observe RED before production; no project paths.
- Risk: agent-decided — installed xcresulttool only; preserve legacy confirmation tests. Qualify identity by target; retain reviewer source/build mapping and immutable run evidence. Known negatives never fall back. CLI result ingestion is tested; CLI initiation remains unverified.
- Correction: the native route uses shared suite admission before ingestion; public-finalize regression rejects supported collection errors and proven nonmembership. Later attestation validation remains committed-only without recollection.

**W4-02 Carry native evidence and release guidance** after: W4-01 acceptance: 5,6,7
- Files: loom-code/agents/reviewer.md, loom-code/skills/closing-review/SKILL.md, loom-code/skills/closing-review/references/adversarial.md, loom-code/contract/manifest.yaml, loom-code/scripts/loom_checker/reviewers.py (entry: outside_verdict_failure), loom-code/tests/test_external_review_adversarial.py
- Test: A5 positive: synchronized-release; negative: mismatch-pin. A6 positive: native-contract-carriage; boundary: legacy-receipt. A7 positive: bound-result-receipt; negative: missing-run-provenance. Reuse receipt cases, run full package inventory and independent acceptance; explicitly separate CLI ingestion from blocked CLI initiation.
- Risk: agent-decided — share native evidence between in-host/outside reviewers; preserve legacy receipts. Document acquisition separately from source/build assurance. No app source changes, remote triggers or merge.

**W4-03 Synchronize release and retained evidence** after: W4-02 acceptance: 5
- Files: loom-code/.claude-plugin/plugin.json, loom-code/CHANGELOG.md, loom-code/README.md, loom-code/README.ja.md, loom-code/README.zh-TW.md, README.md, loom-code/tests/test_write_plan_station_text.py, derived plugin manifests
- Test: A5 positive: synchronized-release; negative: mismatch-pin. Run focused release checks and the complete package inventory; retain independent native acceptance and explicit CLI initiation limitations.
- Risk: agent-decided — retain existing unmerged minor bump unless trunk requires advancement; generate manifests through sync_codex_manifests.py. Finalize only after release metadata is stable.

### Wave 5 — Native evidence boundary correction
**W5-01 Refuse overflowing native timestamps without crashing** after: W4-03 acceptance: 7
- Files: loom-code/scripts/loom_checker/xcresult.py (entry: native_result_failure), loom-code/tests/test_xcresult_oversized_time.py, docs/loom/2026-12-01-swift-test-reuse/evidence/probes/test_xcresult_oversized_time.py
- Test: A7 positive: finite-native-timestamps; negative: overflowing-native-timestamps. Graduate the independent adversary's demonstrated RED program unchanged; rerun native finalize and retained-evidence cases.
- Risk: agent-decided — one unsafe numeric conversion found by full-content search of changed evidence code and A7 native surfaces. Preserve timestamp validation; reject malformed values without broad parser changes. Earlier passing tests do not cover this boundary.

**W5-02 Pin native commit references** after: W5-01 acceptance: 7
- Files: loom-code/scripts/loom_checker/xcresult.py (entry: native_result_failure), loom-code/tests/test_xcresult_evidence.py, loom-code/agents/reviewer.md
- Test: A7 positive: immutable-native-revisions; negative: symbolic-native-revisions. Extend the existing public finalize case before changing validation; preserve selected-tree checking independent of current checkout.
- Risk: agent-decided — native reviewed_sha/build_sha lack the legacy fixed-commit syntax guard. Search covered both native revision consumers and the finalize guard. Symbolic references must not become persistent build identity; the extra independent check observed only post-fix rejection.

**W5-03 Archive research samples as document snapshots** after: W5-02 acceptance: 5
- Files: docs/loom/2026-12-01-swift-test-reuse/research/01-swift-result-evidence.md, docs/loom/2026-12-01-swift-test-reuse/research/02-project-result-acquisition.md, docs/loom/2026-12-01-swift-test-reuse/research/evidence
- Test: A5 positive: research-snapshots-retained; negative: misplaced-executable-samples. Reuse test_adversarial_change_store_programs.py and verify research links and snapshot content.
- Risk: agent-decided — full suite identified six exploratory sample programs outside the executable probe store. Preserve their exact text in a Markdown evidence snapshot and remove standalone copies; do not weaken the existing store guard or register research as adversarial tests.

## Simplicity check
- One shared result reader with retained run/source evidence and no launcher — taken

## Questions asked
① — what — 這是否就是你要的修補？
① — what — 這樣的通用修補範圍是否正確？

## Risks
1. user-decided — focus delivery on Swift issues; project examples verify a shared mechanism, not project-specific exceptions. Non-Swift expansion is excluded; existing supported frameworks retain regression coverage.
2. agent-decided — unsupported collection may require additional structured reviewer evidence; supported collection errors and proven negatives remain closed. A reviewer quote alone must not attest skipped or unrelated tests.
3. agent-decided — preserve functional-content, reviewer identity and current-output binding. Broader automatic Xcode/SwiftPM parsing is excluded; source-to-suite mapping requires explicit reviewer inspection.
4. agent-decided — no product surface or irreversible data changes; engineering-only needs-design no. No carried command behavior requires a spec. Release/documentation changes follow repository conventions.
5. agent-decided — intake complexity verdict PROCEED-WITH-CAVEAT: reuse collection and confirmation responsibilities instead of native adapters; estimate 40–100 production lines plus focused tests, no new service/dependency; no safe unrelated deletions.

6. agent-decided — Build adversary found two formatting variants of one declaration-counting defect, recorded in adversarial-report.md. W3-01 corrects that class within unchanged Acceptance; no review episode has started.

7. agent-decided — source-to-test mapping also needs reviewer output and orchestration carriage; whole-contract scan found old field lists in reviewer.md, closing-review/SKILL.md and reviewers.py. W3-02 closes this integration omission without changing requirements.

8. agent-decided — generic unknown classification incidentally admitted unsupported non-Swift concern-marked files to graduated discovery. W3-03 preserves prior non-Swift behavior and limits this delivery to Swift, as requested.
