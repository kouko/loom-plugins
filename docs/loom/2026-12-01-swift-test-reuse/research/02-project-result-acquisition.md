---
title: Native result acquisition in existing Swift adopters
type: loom-research
status: concluded
created: 2026-12-01
updated: 2026-12-01
change: 2026-12-01-swift-test-reuse
tags:
  - loom/research
---

# Native result acquisition in existing Swift adopters

## Question and evidence conditions

Can the existing isolated Refs and Viewfinder app test bundles supply structured execution evidence without product/test-source changes? User authorized implementation if this verification succeeds. No merge is authorized.

Conditions: observe safe selected tests on each adopter; distinguish unchanged standalone xctest from any changed runner; inspect result identity and outcomes rather than process success; retain missing reports and failed attempts. No full suite, UI/device/clipboard tests or original working-copy edits.

## Method

Bounded feasibility experiment using existing disposable clones and DerivedData from prior acceptance. Hold selected existing source tests fixed and vary only runner/options. Existing output schema study: [result evidence](01-swift-result-evidence.md). Stop once acquisition feasibility and unsupported paths are clear. Prior artifacts establish bounded test safety, not current build freshness.

## Evidence and findings

Current installed environment measured again: Xcode 27.2 (27B52), Apple Swift 6.4.2. Standalone Refs reports Testing Library 2403, different from the earlier fixture's 2084; prior environment observations are historical.

Both scripts/run-tests.sh use build-for-testing then standalone xctest, with app debug-dylib rpath copying; Refs also copies ReaderKit. Neither wrapper requests a result bundle. Existing app source/test source inspected before selecting ReaderViewModelLoadCancelTests and DropFrameStatsTests. Selected XCTest tests manipulate a pure accumulator; selected Refs tests use temporary test fixtures. Host application launch is avoided in the standalone baseline.

Baseline option probe at /private/tmp/loom-native-result-probe/results.json: adding --event-stream-output-path and --event-stream-version 6.4 to standalone xctest yields exit 0 for both selections but no JSON file. Refs really executed its Swift Testing suite; Viewfinder executed 12 XCTest methods. This is a negative acquisition result, not a failure of those tests.

SwiftPM helper initially cannot load the existing app bundle: missing XCTest framework, then missing libXCTestSwiftSupport after supplying the framework path. Supplying both DYLD_FRAMEWORK_PATH and DYLD_LIBRARY_PATH lets it exit 0, but produces neither test output nor JSON. The [upstream helper entry point](https://github.com/swiftlang/swift-package-manager/blob/main/Sources/swiftpm-testing-helper/Entrypoint.swift) loads the binary, looks up main and returns without executing if it is absent. The existing Refs test binary exports no main (nm -gU inspection). The helper's success exit is therefore not evidence of tests running. This is connected source evidence plus local behavior, not a claim that every helper release is identical.

Viewfinder standard-runner probe used test-without-building with its generated xctestrun copy: unit target only, DropFrameStatsTests only, parallel testing disabled, and existing --use-mock-services argument. Source inspection found the app delegate skips UI initialization under XCTestConfigurationFilePath; mock services avoid real StoreKit/device services during other app initialization. No source changes were made. The derived copy resolves artifact roots explicitly and has execution timeouts. The parent experiment has a 55-second deadline; no retry beyond this probe was needed because the process failed immediately.

xcodebuild terminated with signal 6 (Python returncode -6), asserting childPID > 0 in IDELaunchServicesLauncher while launching the test host. The same log reports an outdated CoreSimulator framework (1171.7.0 versus required 1174.21.0), even though the destination is macOS. The log does not establish that this warning caused the launch assertion. A staging xcresult directory exists, but xcresulttool get test-results tests exits 64 because Info.plist is absent. No complete result or passing selected tests can be claimed for this attempt.

Retained evidence:

- [Standalone commands and exit statuses](evidence/native-results.json), [Refs execution](evidence/native-refs.log), [Viewfinder execution](evidence/native-viewfinder.log), [probe source snapshot](evidence/native-research-sources.md#native-standalone-probepy).
- [Missing framework](evidence/native-refs-helper.log), [missing support dylib](evidence/native-refs-helper-fixed.log), [loaded helper's empty output](evidence/native-refs-helper-loaded.log). Commands: SwiftPM helper --test-bundle-path BINARY --testing-library swift-testing --filter ReaderViewModelLoadCancelTests --event-stream-output-path OUTPUT --event-stream-version 6.4; final attempt adds DYLD_FRAMEWORK_PATH=/Applications/Xcode.app/Contents/Developer/Platforms/MacOSX.platform/Developer/Library/Frameworks and DYLD_LIBRARY_PATH=/Applications/Xcode.app/Contents/Developer/Platforms/MacOSX.platform/Developer/usr/lib. First two attempts exit 133, final attempt exits 0 without execution evidence.
- [Xcode command/status](evidence/native-viewfinder-xcode-command.json), [probe source snapshot and derived-configuration construction](evidence/native-research-sources.md#native-xcode-probepy), [launch failure](evidence/native-viewfinder-xcode.log), [result-reader failure](evidence/native-viewfinder-result-read.json).

The helper generated default.profraw in the Loom working directory; it was moved into the temporary experiment directory. It is not a source change. No original application working directory was modified.

## Decision impact

At the initial probe, the conditional implementation prerequisite was not met. The session inspection below now establishes real Viewfinder GUI result acquisition; both adopters and every execution path remain unverified. Preserve PR #195 and its earlier acceptance unchanged; this investigation concerns a broader proposed replacement, not a regression in the already accepted execution evidence.

| Route | Measured result | Decision |
| --- | --- | --- |
| Existing standalone xctest plus event options | Tests execute; no structured output for either adopter | Cannot claim native JSON acquisition |
| SwiftPM helper loading Refs app test binary | After loader fixes, exit 0 with no execution | Not an adopter integration path |
| Xcode result bundle for selected Viewfinder tests | Host launch assertion; incomplete bundle | Integration remains unconfirmed |

Next useful work is a bounded diagnosis of standard Xcode test-host launch on this machine, or validation on a known-working Xcode host/CI with retained results. Repairing/reinstalling Xcode, restarting system services, changing app initialization, or inventing a custom ABI runner is outside this acquisition experiment and was not performed. A custom runner is more maintenance than the initially proposed native-result reader and conflicts with the aim of avoiding workaround wrappers; do not add it merely to force this experiment green. Production implementation remains conditionally authorized once acquisition is verified; there is no new approval requirement for that already authorized scope.

## Follow-up: actual latest Viewfinder session

The user identified a missed execution route: Xcode app's own test interface. Read the recent root session, rather than guardian/subagent sessions: /Users/kouko/.codex/sessions/2026/11/30/rollout-2026-11-30T11-42-24-01a22a8b-f349-7102-ae3c-164bf31b1a89.jsonl. Root metadata identifies /Users/kouko/XcodeProjects/komado-Viewfinder. The latest request at line 7602, 2026-12-01T07:51:23Z (15:51 Taiwan), sends native MCP RunAllTests via xcrun mcpbridge to Xcode's open workspace tab. Earlier session records also contain manual Test navigator/Product > Test executions. This is not xcodebuild CLI test initiation and does not require changing the test definitions.

The first tail read showed the request still pending. During inspection it completed, producing the RunAllTests artifact at 15:55:55 Taiwan. A direct read of its now-complete xcresult with xcresulttool get test-results summary succeeded, exit 0: result Passed, totalTestCount 2407, passedTests 2391, skippedTests 16, failedTests 0. These counts add up. The companion MCP text artifact contains 2409 result entries; do not substitute this representation's entry count for xcresult's logical-case count or infer new passes from the discrepancy.

xcresulttool get test-results tests also succeeded, exit 0. It contains all 12 DropFrameStatsTests cases with distinct nodeIdentifier/nodeIdentifierURL and result Passed, including testZeroDropsNoEmit_FreshAccumulatorStaysSilent. Their test-list nodes do not include sourceLocation; the MCP companion artifact separately provides file path and line. Source attribution is therefore not universally available on each test-list node.

Retained [GUI observation](evidence/native-viewfinder-gui-observation.json) includes original bundle path, session/trigger, summary and selected cases. The old 11:03 bundle cited by the other project's verification.md has disappeared; the 13:51 MCP bundle is not currently readable as a complete bundle. Those historical claims were not revalidated. The new 15:51 bundle was actually read and is sufficient for this bounded acquisition finding.

Revised decision: Viewfinder can produce machine-readable native results through Xcode app/MCP on this machine without rebooting or fixing CLI initiation first. Withdraw CLI-launch diagnosis as a necessary prerequisite to an xcresult reader. Prefer execution-route-independent result ingestion, while preserving the original execution's identity/content binding. This existing working-copy run is evidence of acquisition, not a new Loom acceptance run for the isolated clone or committed revision; the original app tree has unrelated ongoing changes and must remain untouched. Refs acquisition and the production evidence-binding contract remain to be verified before claiming both adopters supported. No new tests were triggered during this session inspection.

Session inspection also exposed a suspended app (PID 90288) left by this study's failed isolated Xcode probe. Its exact /private/tmp/loom-accept-viewfinder-dd path was checked, and TERM/CONT sent only to that process; subsequent ps confirmed it no longer exists. The active project's GUI test runner and system services were not signaled.

## Limitations

Existing compiled artifacts and another session's completed working-copy results establish acquisition, not fresh-build acceptance for this Loom revision. No universal Swift/Xcode compatibility claim. The GUI result now supplies real passing and skipped outcomes; deliberate failure, zero-selection and stale-report controls remain fixture-only or unmeasured. Refs standard app-host launch was not attempted: its startup sweeps shared temporary image state, so it would not preserve the bounded side-effect constraint. The Viewfinder CLI host-launch cause remains unconfirmed; its failure does not invalidate the observed GUI acquisition. Research files and evidence are local/uncommitted; no publication or merge occurred.
