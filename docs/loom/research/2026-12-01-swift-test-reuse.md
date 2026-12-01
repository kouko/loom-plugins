---
title: Swift test reuse in Loom closing review
type: loom-research
status: concluded
created: 2026-12-01
updated: 2026-12-01
tags:
  - loom/research
---

# Swift test reuse in Loom closing review

## Question and scope

Can Loom reuse existing Swift adversarial tests in komado-Refs and komado-Viewfinder without duplicating tests or weakening execution evidence? Identify the refusal, distinguish XCTest from Swift Testing, and recommend a bounded repair direction. No application or checker implementation changes are authorized by this research.

Evidence conditions, set before experiments:

1. Recover the actual Refs review input and reproduce its refusal using current source and installed checker.
2. Inspect both applications' real commands, test frameworks and existing review evidence. A similar language alone does not establish the same integration.
3. Separate program discovery, suite membership, execution routing and passing-result evidence. Test whether adding `.swift` alone suffices.
4. Compare smaller repairs against the existing requirement that a committed artifact actually executes and passes; preserve zero/skipped/wrong-test rejection.

## Method and rationale

Hypothesis-driven diagnosis using local source/configuration, historical output, and read-only calls into the checker. A controlled in-memory suffix change distinguishes suffix discovery from collection. Existing evidence is sufficient to diagnose the pre-execution refusal; running both app suites would add side effects without changing this result. Official Apple documentation and installed tool help establish available structured-result options, not their successful integration with these apps. No external query included private project content.

## Findings

### 1. Actual Refs input is refused before reviewer confirmation

Recovered `/private/tmp/komado-finalize-input.json` records `bash scripts/run-tests.sh` with artifact `komadoRefsTests/Window/ReaderViewModelLoadCancelTests.swift` and a `closing_review_a` confirmation quoting the suite's passing line, at revision `8653d4986df12187c838c5c2cbbb7d71427f3dc2`.

Both source and installed 3.96.0 reproduce:

> finalize.adversarial: adversarial artifact must be committed under docs/loom/2026-11-30-reader-correctness-stability/evidence/probes/ or be a program the package suite already runs

This is a fresh reproduction with the recovered input, not a recovered transcript of the original rejection. The harness permits only Git subprocesses; application execution and attestation generation are never reached.

`adversarial_route` returns `reviewer` even though the command does not name the Swift source argument. That route is intentional for unlisted runners. `suite_collection` then returns `(False, "")`: with no Loom Python suite runner, only Cargo, Go and pytest have collection paths. A shell wrapper or xcodebuild command falls through to the pytest path, which returns false. Finalize rejects before executing anything or reading confirmation.

The isolated reviewer-evidence function accepts the existing confirmation against the historical focused output, normalizing durations. This does **not** establish a fresh full-suite run; it demonstrates that adding the same confirmation again will not repair the earlier refusal.

### 2. Suffix discovery is a separate omission

The central program suffix list lacks `.swift`; the tracked Refs test is mode 100644 without a shebang, so `tree_programs` returns an empty set. Adding `.swift` in memory makes discovery return the file, but membership still returns false and finalize gives the identical refusal. Therefore the earlier suffix observation is valid but is not the immediate cause of this rejection. This omission also affects shared executable-delta/probe discovery and needs focused regression coverage if repaired.

### 3. Both applications expose the collection gap, but their evidence differs

| Condition | komado-Refs repair worktree | komado-Viewfinder main |
|---|---|---|
| Revision | `8653d4986df12187c838c5c2cbbb7d71427f3dc2` | `55e565a86c25d2ae2e307b36c63d686edbd2e4b7` |
| Declared package command | `bash scripts/run-tests.sh` | `xcodebuild test -scheme komadoViewfinder -destination 'platform=macOS' -skip-testing:komadoViewfinderUITests` |
| Local wrapper | build-for-testing; copy debug dylib and ReaderKit; standalone xctest | build-for-testing without signing; copy debug dylib; standalone xctest |
| Framework in sampled reusable test | Swift Testing (`import Testing`) | XCTest (`DropFrameStatsTests: XCTestCase`) |
| Native membership result | false | false, including the native xcodebuild command |
| Prior adversarial evidence | existing Swift file plus reviewer confirmation | three older attestations record shell probes under the evidence store |

Viewfinder contains both `import XCTest` and `import Testing` sources. Its wrapper explicitly excludes UI testing and documents timing differences from CI. Its declared command is **not** the wrapper; treating them as equivalent would misstate project configuration. Existing successful shell-probe attestations demonstrate a different route, not successful Swift-file reuse.

Refs historical focused output starts with XCTest `Executed 0 tests`, then Swift Testing reports `22 tests in 4 suites passed`. Apple's documentation confirms both frameworks may coexist in one bundle. An XCTest-only summary parser would misclassify this output. These are historical observations, not app-suite results from this research.

### 4. Source files, selected tests and results are different evidence

A `.swift` path is not a test identifier. A file may contain several suites or no runnable tests, and suite/type names need not match its basename. Xcode targets here use synchronized folder groups and may contain membership exceptions; directory location alone is not sufficient proof. A compiled bundle can also be stale relative to the reviewed commit.

Apple provides test enumeration and result bundles. Installed Xcode 27.0 help confirms JSON enumeration, `-only-testing`, and xcresulttool test-results commands (schema default 0.4.0). Enumeration shows selection, not execution; result data must still bind to the selected tests and reviewed source. Neither has been run against these applications here. Standalone xctest is not interchangeable with xcodebuild's result-bundle workflow.

## Evidence

- Checker source revision: `dee532d9faafae3701ceb155977d85255a059519`; installed Codex plugin manifest version 3.96.0. Both were directly exercised; no claim about other hosts or active-session refresh.
- [Reproduction harness](evidence/2026-12-01-swift-reuse-check.py), [source results](evidence/2026-12-01-swift-reuse-source.json), [installed results](evidence/2026-12-01-swift-reuse-installed.json). Run: `python3 /Users/kouko/.herdr/worktrees/loom-plugins/swift-xctest/docs/loom/research/evidence/2026-12-01-swift-reuse-check.py /Users/kouko/.herdr/worktrees/loom-plugins/swift-xctest/loom-code/scripts`. The [recovered input](evidence/2026-12-01-refs-review-input.json) and [historical focused output](evidence/2026-12-01-refs-focused-output.txt) are retained beside the harness. It still depends on the recorded local repositories and revisions; it is not a portable fixture.
- [Program discovery](../../../loom-code/scripts/loom_checker/helpers.py), `PROGRAM_SUFFIXES` and `tree_programs`; [collection](../../../loom-code/scripts/loom_checker/probes.py), `suite_collection` and `_direct_pytest_collects`; [routing and attestation validation](../../../loom-code/scripts/loom_checker/attestation.py), `adversarial_route` and `validate_attestation`; [finalize](../../../loom-code/scripts/loom_checker/command_handlers/finalize.py), `_finalize` and `_runner_evidence`.
- At research time, Refs main was `4d19f3fe7a21476147d430a2fd9d9a614e648d21`; its active repair was a separate worktree. Inspected `/private/tmp/komado-reader-stability-worktree/docs/loom/KICKOFF-DEFAULTS.md`, its test source, xcodeproj and `/Users/kouko/XcodeProjects/komado-Refs/scripts/run-tests.sh`.
- Inspected `/Users/kouko/XcodeProjects/komado-Viewfinder/scripts/run-tests.sh`, `docs/loom/KICKOFF-DEFAULTS.md`, `.github/workflows/test.yml`, `komadoViewfinderTests/Unit/Utilities/DropFrameStatsTests.swift`, its xcodeproj, and attestations for `2026-10-01-cmtime-conversion-safety`, `2026-10-01-video-drop-frame-diagnostics`, `2026-10-03-cmtime-migration-dynamic-latency`.
- `/private/tmp/komado-closing-a-focused.log`: XCTest zero-test summary followed by Swift Testing 22 passing tests; treated as historical, independently of the current environment.
- Installed environment: `xcodebuild -version` → Xcode 27.0 / 27A266a; `xcrun swift --version` → Apple Swift 6.4. Tool help: `xcodebuild -help`; `xcrun xcresulttool help get test-results tests`. `xcrun xctest -help` is not a supported help flag: it reports a missing bundle and prints usage; it did not run tests. No environment dump is retained here.
- [Apple: adding tests](https://developer.apple.com/documentation/xcode/adding-tests-to-your-xcode-project.md): framework coexistence, functions and suites.
- [Apple: running tests](https://developer.apple.com/documentation/xcode/running-tests-and-interpreting-results.md): test identifiers, selection, result bundles.
- [Apple: Xcode 15 release notes](https://developer.apple.com/documentation/xcode-release-notes/xcode-15-release-notes.md): test enumeration and JSON output. Official Markdown content inspected on 2026-12-01.

## Decision impact

Recommend a bounded extension of the existing reviewer fallback for **unknown suite membership**, together with separate `.swift` discovery coverage. The checker should distinguish unsupported collection from a supported collector proving non-membership. For unsupported commands, a reviewer would need to establish the committed source-to-test mapping and actual passing execution from this run, not merely repeat a basename. Preserve command success, reviewed-content binding, reviewer identity and output binding. This is a proposed contract change, not a validated implementation.

| Alternative | What it resolves | Limitation / decision |
|---|---|---|
| Leave current behavior | No new checker complexity | Refs reuse remains blocked; not sufficient for the requested outcome |
| Add `.swift` only | Program discovery | Experiment proves it does not unblock reuse |
| Existing shell probe in evidence store | Existing supported artifact route; Viewfinder has historical examples | Only legitimate when the shell itself supplies meaningful adversarial verification; copying/wrapping tests solely to evade membership adds duplicate evidence and may stale review |
| Bounded reviewer fallback plus suffix correction | Unknown membership and program discovery using the current review model | Recommended next implementation scope; requires explicit mapping/execution evidence and negative tests |
| Native xcodebuild / SwiftPM result adapters | More automatic selection and result checking | Larger scope: source mapping, multiple frameworks, build freshness, tool versions and custom standalone wrappers; not demonstrated by documentation alone |
| Combine fallback with future adapters | Fallback for wrappers, machine checks for supported commands | Reasonable later expansion if repeat usage justifies it; unnecessary to build all adapters for this one incident |

A shell wrapper's exit zero alone is not sufficient evidence for a Swift artifact. Do not change every unknown membership answer to true, accept a file based on its extension, or parse only the first aggregate summary.

Future acceptance should exercise both real command shapes and both frameworks, including zero tests, all skipped, another suite passing, a file outside the target, stale build products, multiple suites per file, filename/suite-name mismatch, parameterized tests, known-issue results, and confirmation from the wrong revision/reviewer/output. Positive cases must finish finalize-review and validate the resulting attestation. Current source does not repeat suite_collection in attestation validation; any new evidence contract must remain consistent between generation and validation.

## Limitations and open questions

No application suite, build, UI automation or clipboard test ran. Full fresh application results, the old testmanagerd hang, current standalone timing failures and adapter feasibility remain unverified. No SwiftPM application was supplied; do not claim SwiftPM coverage. The isolated suffix trial is not a production patch. The recovered input/log have retained snapshots; rerunning still requires the same local repositories and revisions. No original rejection transcript was found; fresh reproduction establishes the same current failure, not its historical invocation. No functional edits, release, commit or PR were made.

Implementation-time context update (2026-12-01): another workflow removed `/private/tmp/komado-reader-stability-worktree` and advanced Refs main to `941f08a93fd86b228d0bf5b6dfaa5864122992e3`. The retained measurements above remain historical observations; the original harness now requires restoring its named worktree. New acceptance inputs are isolated clones at `/private/tmp/loom-swift-reuse-refs` (941f08a) and `/private/tmp/loom-swift-reuse-viewfinder` (55e565a), not reruns claimed from the vanished tree.
