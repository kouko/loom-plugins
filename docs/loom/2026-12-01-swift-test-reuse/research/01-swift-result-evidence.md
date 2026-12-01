---
title: Evidence boundaries for reusable Swift verification
type: loom-research
status: concluded
created: 2026-12-01
updated: 2026-12-01
change: 2026-12-01-swift-test-reuse
tags:
  - loom/research
---

# Evidence boundaries for reusable Swift verification

## Question and scope

PR #195 remains unmerged. Assess whether its Swift-specific source/text recognizer should be retained, replaced by reviewer-only confirmation, or complemented/replaced by structured native result evidence. This research does not authorize changing production code or publishing a revised PR.

Evidence conditions:

1. Establish where the current implementation refuses valid same-name methods, display names and parameterized tests; distinguish safeguards from unnecessary restrictions.
2. Inspect original tool documentation and connected implementations for identity, source attribution, passed/skipped/failed outcomes, retries and incomplete results. A README or a few projects cannot establish industry consensus.
3. Measure installed-tool output on an isolated fixture with repeated method names, shared display names, parameterized cases, skips, a known issue, a real failure and zero selection. Structured availability must be observed, not inferred from schema alone.
4. Compare retained behavior, a smaller reviewer fallback, native-result parsing and a combination against the same constraints: current-run/content binding, no false passing evidence from zero/skipped/wrong tests, preserved supported-collector negatives, and no project-specific paths or global name uniqueness requirement.

## Method and rationale

Bounded source inspection, native feasibility experiment and lightweight trade study. Public English/Japanese searches supply leads; implementation claims require primary source inspection. The initial candidate list is already credible: Apple xcresulttool, Swift Testing JSON events, fastlane scan/trainer and Chromium's Xcode parser. Do not install these third-party tools or run application suites. Use the installed Xcode/Swift toolchain and disposable pure test code under `/private/tmp/loom-swift-result-research`.

The existing research record answers the original rejection, not this compatibility question: [initial diagnosis](../../research/2026-12-01-swift-test-reuse.md). Existing native acceptance remains evidence for its original scope; this study does not rescind its actual observations or claim broader compatibility from them.

## Findings

The inspected implementations support a structured-results-first direction, not a reviewer-only replacement. This is evidence from two maintained implementations, not an industry-wide consensus. PR #195 remains a bounded repair, not general Swift/Xcode support.

### Primary-source comparison

- [Swift Testing JSON ABI](https://github.com/swiftlang/swift-testing/blob/d6e230d7a8ac4f1095d2dfe56c362a0f3cd5ccac/Documentation/ABI/JSON.md) separates test identity, display name, source location and parameterization. Its event stream represents issues, skips and run boundaries. An ended test is not necessarily successful. Versions differ; underscored parameter-case details are not a stable contract.
- [fastlane scan runner](https://github.com/fastlane/fastlane/blob/26564c140c1b17b712b663f72e9ef24368884659/scan/lib/scan/runner.rb) locates the result bundle and delegates to Trainer. [Trainer's xcresult entry](https://github.com/fastlane/fastlane/blob/26564c140c1b17b712b663f72e9ef24368884659/trainer/lib/trainer/xcresult.rb) checks xcresulttool success before parsing JSON. [TestCase](https://github.com/fastlane/fastlane/blob/26564c140c1b17b712b663f72e9ef24368884659/trainer/lib/trainer/xcresult/test_case.rb) uses nodeIdentifier, argument nodes and individual repetitions, distinguishing failed and skipped outcomes. Its retry policy is a reporting choice, not a policy Loom should silently inherit.
- [Chromium's Xcode parser](https://chromium.googlesource.com/chromium/src/+/HEAD/ios/build/bots/scripts/xcode_log_parser.py), inspected blob a02390afe873ac76fb774d586d8038f979d5095b, uses xcresulttool JSON in its Xcode16 parser and nodeIdentifier for test identity. Text matching remains an interrupted-run recovery path when a bundle is unavailable; that recovery does not establish an ordinary complete passing run.

These examples do not use repository-wide source method-name uniqueness as test identity. They also do not establish that a reviewer can override a known failure or skipped execution.

### Native measurements

Installed environment: Xcode 27.0, Swift 6.4, Testing Library 2084. The disposable package combines XCTest and Swift Testing, with repeated method/display names, two parameter values and explicit negative controls. Retained source snapshots: [fixture](evidence/native-research-sources.md#packageswift), [First](evidence/native-research-sources.md#firstswift), [Second](evidence/native-research-sources.md#secondswift), [Legacy](evidence/native-research-sources.md#legacyswift).

Command family: xcrun swift test --package-path /private/tmp/loom-swift-result-research --scratch-path /private/tmp/loom-swift-result-research/build --disable-sandbox --skip-build --filter FILTER --event-stream-output-path OUTPUT --event-stream-version 6.4. The initial compilation needed host execution because the sandbox denied the standard Clang module cache; that environment error is not a test failure.

| Selection | Process exit | Observed structured evidence |
| --- | --- | --- |
| repeated | 0 | Two distinct function IDs and source locations despite identical Friendly name labels; two parameter-case start/end pairs |
| deliberateFailure | 1 | issueRecorded with isFailure=true and isKnown=false; testEnded still occurs |
| skipped | 0 | testSkipped; no passing function can be inferred from process success |
| NoSuchTest | 0 | Only runStarted/runEnded; no executed test |

Retained [positive events](evidence/positive.jsonl), [failure events](evidence/failure.jsonl), [skipped events](evidence/skipped.jsonl), [zero events](evidence/zero.jsonl) and matching logs in evidence/. Suite events contribute to testStarted/testEnded counts; these are not raw executed-function counts.

The initial mixed run excluding deliberateFailure also records a known issue as isFailure=false/isKnown=true ([events](evidence/events.jsonl), [log](evidence/run-host.log)). Its original process exit was not retained and is not claimed. The log reports XCTest two tests, one skipped, and Swift Testing five tests, one skipped, one known issue. The JSON stream contains Swift Testing records, not the XCTest methods. Therefore this stream is not a universal mixed-framework result collector. The requested xunit output file was absent; this study makes no JUnit coverage claim.

Current fixed English passing-line recognition cannot represent the parameterized Friendly name output. A repository-global func-name uniqueness test also conflates otherwise distinct suites. These are unnecessary restrictions when the native tool supplies a distinguishable ID and source location. The positive measurement proves availability, not a completed Loom adapter.

## Evidence

- Local implementation target at research entry: branch `fix/2026-12-01-swift-test-reuse`, committed PR target `248ba238e266f5424ec81384d9189eee233edb99`.
- `loom-code/scripts/loom_checker/attestation.py::reused_swift_confirmation_failure`: identifier-only mapping, textual source declarations, fixed English passing lines and repository-wide uniqueness for unqualified Swift Testing names.
- `loom-code/scripts/loom_checker/command_handlers/finalize.py::_quotes_whole_lines`: contiguous whole output lines, with durations normalized.
- Installed xcresulttool test-results JSON schemas captured under `/private/tmp/loom-xcresult-{tests,details}-schema.json`; schema is capability evidence, not proof an app run emits every optional field.
- Isolated fixture, commands and measured results are retained above and in evidence/. No private project content was sent in external queries.

## Decision impact

Withdraw the earlier reviewer-only direction as the preferred general solution. Recommend a bounded hybrid revision, subject to the owning intent/plan: structured native evidence for execution identity and outcomes; reviewer confirmation for whether the identified source/build actually verifies the intended concern. Retain current-run and committed-content binding. A schema or source location alone does not supply those guarantees.

| Alternative | Compatibility and correctness | Cost / decision |
| --- | --- | --- |
| Keep current text/source recognizer | Existing two-app acceptance remains valid; normal display/parameterized names and duplicate methods remain restricted | Smallest immediate repair, insufficient for general support |
| Reviewer-only confirmation | Flexible formats; loses deterministic distinctions for known skip/failure/zero cases unless machine constraints remain | Smaller parser surface, weaker reproducibility; not preferred |
| Structured-only | Stronger identity and outcome evidence where available; cannot cover every standalone XCTest/wrapper path demonstrated here | Requires acquisition/version handling; not a universal replacement |
| Structured evidence plus bounded reviewer fallback | Handles known native formats deterministically; preserves explicitly unsupported paths without pretending they were parsed | Preferred direction; fallback must never override known negative results |

Use xcresulttool for xcodebuild result bundles and Swift Testing JSON where its runner exposes it; do not install fastlane or Chromium as dependencies. Implement incrementally, beginning with the measured Swift Testing path, then a separately validated xcresult path. Before implementation, update the acceptance scope and plan to include same-name/display/parameterized cases, skips/failures/zero selection, stale reports and interrupted streams. Unknown versions and incomplete results must not become passing evidence. No production changes, merge or publication were performed in this research.

## Limitations and open questions

No claim of all future Swift/Xcode compatibility. A versioned format can change; identifiers are opaque and must not be reconstructed from their current appearance. Source paths alone do not prove build freshness. xcresult support here is source/schema evidence, not a newly executed Xcode result-bundle experiment. No new iOS, simulator, UI-test, retry, cancellation or truncated-stream behavior was measured. Standalone XCTest acquisition remains unresolved. These gaps limit adapter scope, but do not reverse the preference for structured evidence where available. The source comparison is two implementations, not a survey of the whole industry.
