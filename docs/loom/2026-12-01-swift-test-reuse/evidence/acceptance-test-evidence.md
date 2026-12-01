# Reuse existing Swift verification — acceptance test evidence


## Full native adopter finalization — 2026-12-01

Both actual full app clones completed source checker finalize-review successfully, including selected native package tests and adversarial reuse executions; validate_attestation returned [] for both. The tested Loom remains ef73d333ba6f65fe98a25ab797e141b2acb9d687. Existing original source paths were used without test duplication or a new runner wrapper. The temporary Python driver only constructs genuine review input, calls the checker, and validates emitted JSON; its execution command is not substituted for native test commands.

Commands: isolated uv Python /private/tmp/loom-native-finalize.py refs and viewfinder (same dependencies as focused command), executed with authorized Xcode service access. It invokes /private/tmp/loom-accept-swift/loom-code/scripts/loom_checker.py finalize-review 2026-12-01-native-reuse-acceptance --input /private/tmp/loom-native-<project>-review-input.json in the respective app clone; LLVM_PROFILE_FILE directs generated profiles to /private/tmp. The printed identifiers a19ee2ccd52dfe2395d9b279c4263f5a0bd95236 (Refs) and 1cd660edfce8846f23b0de9a8145b27b61764779 (Viewfinder) are the emitted attestations' content_digest values, not Git commits. Read-only verification after finalization confirmed that app clone HEADs remain 6ec08166e74e74b8c3026f8ba5136c189f4c86fd and f781aa348acfd1429a4ae4d77947dddf7e7d7a40 respectively; finalization did not create Git commits or change those HEADs.

Actual independent fixture reviewer /root/native_mapping_review inspected original committed source, Xcode build membership, SwiftCompile logs, current native output and fixture-only deltas. Acceptance tester /root/acceptance independently inspected mapping and delta as the other genuine reviewer. Both vendor codex, inherited exact model unobservable. These are actual fixture reviews, not full-app review or the Loom change's closing-review verdicts. Native reviewer approved the contiguous Refs last-test/suite quote. Exact whole-line confirmation has a bounded supported format: Swift Testing requires both a unique test declaration and suite-pass line; the accepted adjacent lines are shown below. Durations are normalized by existing checker; no wrapper changed output. No failure/retry was needed.


### refs: actual finalize command result, genuine input and emitted attestation

```json
[
{
  "fixture_head": "6ec08166e74e74b8c3026f8ba5136c189f4c86fd",
  "returncode": 0,
  "stdout": "wrote docs/loom/2026-12-01-native-reuse-acceptance/attestation.json for a19ee2ccd52dfe2395d9b279c4263f5a0bd95236\n",
  "stderr": "finalize-review: package-tests started\nfinalize-review: package-tests passed\nfinalize-review: adversarial started\nfinalize-review: adversarial passed\nSuggested next step: Commit the generated verification evidence, then follow the authorized PR-opening workflow.\n",
  "validation": []
},
{
  "verdicts": [
    {
      "reviewer": "/root/acceptance",
      "vendor": "codex",
      "model": "inherited-exact-model-unobservable",
      "lens": "code",
      "verdict": "PASS",
      "findings": [],
      "notes": [
        "Personally inspected fixture-only delta, native safe selected tests, source mapping and actual passing build/test logs. No full-app or Loom-change code review verdict implied."
      ]
    },
    {
      "reviewer": "/root/native_mapping_review",
      "vendor": "codex",
      "model": "inherited-exact-model-unobservable",
      "verdict": "PASS",
      "lens": "code",
      "dimension_scores": {
        "security": "PASS",
        "architecture": "PASS",
        "correctness": "PASS",
        "naming": "PASS",
        "tests": "PASS",
        "refactoring": "PASS",
        "cross-task-coherence": "PASS",
        "external-surface-grounding": "PASS",
        "principles-conformance": "N/A \u2014 No project PRINCIPLES.md found.",
        "architecture-conformance": "N/A \u2014 No ratified ARCHITECTURE.md found.",
        "deliberate-simplification": "PASS",
        "deletion-first": "PASS"
      },
      "findings": [],
      "notes": [
        "Reviewed installed engineering-quality baseline, tests, code-design and docs standards.",
        "Only the disposable selected-suite command changed. Committed original test source is unchanged; Xcode synchronized test membership and SwiftCompile output identify its original path in komadoRefsTests.",
        "Handed native output shows 23 Swift Testing tests in four suites passing. XCTest's separate zero-test report does not negate those executions. Source remained unchanged between build/run and the metadata-only target commit."
      ],
      "reviewed_sha": "941f08a93fd86b228d0bf5b6dfaa5864122992e3",
      "review_target_sha": "6ec08166e74e74b8c3026f8ba5136c189f4c86fd",
      "probe_confirmations": [
        {
          "artifact": "komadoRefsTests/Window/ReaderViewModelLoadCancelTests.swift",
          "reviewed_sha": "6ec08166e74e74b8c3026f8ba5136c189f4c86fd",
          "quote": "\udbc4\udc5b Test test_sequentialLoad_url_replacesState() passed after 0.001 seconds.\n\udbc4\udc5b Suite ReaderViewModelLoadCancelTests passed after 0.024 seconds.",
          "source_to_test": {
            "suite": "ReaderViewModelLoadCancelTests",
            "test": "test_sequentialLoad_url_replacesState"
          }
        }
      ]
    }
  ],
  "findings": [],
  "adversarial": [
    {
      "command": "xcrun xctest -XCTest komadoRefsTests.ReaderViewModelLoadCancelTests,komadoRefsTests.ReaderViewModelThumbnailTests,komadoRefsTests.PageScrubberModelTests,komadoRefsTests.PageCachePrefetchTests /private/tmp/loom-accept-refs-dd/Build/Products/Debug/komadoRefs.app/Contents/PlugIns/komadoRefsTests.xctest",
      "artifact": "komadoRefsTests/Window/ReaderViewModelLoadCancelTests.swift",
      "confirmation": {
        "reviewer": "/root/native_mapping_review",
        "reviewed_sha": "6ec08166e74e74b8c3026f8ba5136c189f4c86fd",
        "quote": "\udbc4\udc5b Test test_sequentialLoad_url_replacesState() passed after 0.001 seconds.\n\udbc4\udc5b Suite ReaderViewModelLoadCancelTests passed after 0.024 seconds.",
        "source_to_test": {
          "suite": "ReaderViewModelLoadCancelTests",
          "test": "test_sequentialLoad_url_replacesState"
        }
      }
    }
  ]
},
{
  "schema": "loom-attestation/v2",
  "change_id": "2026-12-01-native-reuse-acceptance",
  "content_digest": "a19ee2ccd52dfe2395d9b279c4263f5a0bd95236",
  "executions": [
    {
      "kind": "package-tests",
      "command": "xcrun xctest -XCTest komadoRefsTests.ReaderViewModelLoadCancelTests,komadoRefsTests.ReaderViewModelThumbnailTests,komadoRefsTests.PageScrubberModelTests,komadoRefsTests.PageCachePrefetchTests /private/tmp/loom-accept-refs-dd/Build/Products/Debug/komadoRefs.app/Contents/PlugIns/komadoRefsTests.xctest",
      "artifact": "",
      "result": "pass",
      "command_digest": "b2a3b3ac0a71fe057618ab3c0bb5b072f02ccffbde9645c8bfefc0f3c5915a8f"
    },
    {
      "kind": "adversarial",
      "command": "xcrun xctest -XCTest komadoRefsTests.ReaderViewModelLoadCancelTests,komadoRefsTests.ReaderViewModelThumbnailTests,komadoRefsTests.PageScrubberModelTests,komadoRefsTests.PageCachePrefetchTests /private/tmp/loom-accept-refs-dd/Build/Products/Debug/komadoRefs.app/Contents/PlugIns/komadoRefsTests.xctest",
      "artifact": "komadoRefsTests/Window/ReaderViewModelLoadCancelTests.swift",
      "result": "pass",
      "command_digest": "b2a3b3ac0a71fe057618ab3c0bb5b072f02ccffbde9645c8bfefc0f3c5915a8f",
      "evidence": "reviewer",
      "confirmation": {
        "reviewer": "/root/native_mapping_review",
        "reviewed_sha": "6ec08166e74e74b8c3026f8ba5136c189f4c86fd",
        "content_digest": "a19ee2ccd52dfe2395d9b279c4263f5a0bd95236",
        "quote": "􁁛 Test test_sequentialLoad_url_replacesState() passed after 0.001 seconds.\n􁁛 Suite ReaderViewModelLoadCancelTests passed after 0.024 seconds.",
        "source_to_test": {
          "suite": "ReaderViewModelLoadCancelTests",
          "test": "test_sequentialLoad_url_replacesState"
        }
      }
    }
  ],
  "verdicts": [
    {
      "reviewer": "/root/acceptance",
      "vendor": "codex",
      "model": "inherited-exact-model-unobservable",
      "lens": "code",
      "verdict": "PASS",
      "findings": [],
      "notes": [
        "Personally inspected fixture-only delta, native safe selected tests, source mapping and actual passing build/test logs. No full-app or Loom-change code review verdict implied."
      ]
    },
    {
      "reviewer": "/root/native_mapping_review",
      "vendor": "codex",
      "model": "inherited-exact-model-unobservable",
      "verdict": "PASS",
      "lens": "code",
      "dimension_scores": {
        "security": "PASS",
        "architecture": "PASS",
        "correctness": "PASS",
        "naming": "PASS",
        "tests": "PASS",
        "refactoring": "PASS",
        "cross-task-coherence": "PASS",
        "external-surface-grounding": "PASS",
        "principles-conformance": "N/A — No project PRINCIPLES.md found.",
        "architecture-conformance": "N/A — No ratified ARCHITECTURE.md found.",
        "deliberate-simplification": "PASS",
        "deletion-first": "PASS"
      },
      "findings": [],
      "notes": [
        "Reviewed installed engineering-quality baseline, tests, code-design and docs standards.",
        "Only the disposable selected-suite command changed. Committed original test source is unchanged; Xcode synchronized test membership and SwiftCompile output identify its original path in komadoRefsTests.",
        "Handed native output shows 23 Swift Testing tests in four suites passing. XCTest's separate zero-test report does not negate those executions. Source remained unchanged between build/run and the metadata-only target commit."
      ],
      "reviewed_sha": "941f08a93fd86b228d0bf5b6dfaa5864122992e3",
      "review_target_sha": "6ec08166e74e74b8c3026f8ba5136c189f4c86fd",
      "probe_confirmations": [
        {
          "artifact": "komadoRefsTests/Window/ReaderViewModelLoadCancelTests.swift",
          "reviewed_sha": "6ec08166e74e74b8c3026f8ba5136c189f4c86fd",
          "quote": "􁁛 Test test_sequentialLoad_url_replacesState() passed after 0.001 seconds.\n􁁛 Suite ReaderViewModelLoadCancelTests passed after 0.024 seconds.",
          "source_to_test": {
            "suite": "ReaderViewModelLoadCancelTests",
            "test": "test_sequentialLoad_url_replacesState"
          }
        }
      ]
    }
  ],
  "findings": [],
  "selection": null,
  "intent_confirmed_sha": null,
  "tested_commit": "6ec08166e74e74b8c3026f8ba5136c189f4c86fd",
  "reviewed_commit": "6ec08166e74e74b8c3026f8ba5136c189f4c86fd",
  "acceptance_status": []
}
]
```

### viewfinder: actual finalize command result, genuine input and emitted attestation

```json
[
{
  "fixture_head": "f781aa348acfd1429a4ae4d77947dddf7e7d7a40",
  "returncode": 0,
  "stdout": "wrote docs/loom/2026-12-01-native-reuse-acceptance/attestation.json for 1cd660edfce8846f23b0de9a8145b27b61764779\n",
  "stderr": "finalize-review: package-tests started\nfinalize-review: package-tests passed\nfinalize-review: adversarial started\nfinalize-review: adversarial passed\nSuggested next step: Commit the generated verification evidence, then follow the authorized PR-opening workflow.\n",
  "validation": []
},
{
  "verdicts": [
    {
      "reviewer": "/root/acceptance",
      "vendor": "codex",
      "model": "inherited-exact-model-unobservable",
      "lens": "code",
      "verdict": "PASS",
      "findings": [],
      "notes": [
        "Personally inspected fixture-only delta, native safe selected tests, source mapping and actual passing build/test logs. No full-app or Loom-change code review verdict implied."
      ]
    },
    {
      "reviewer": "/root/native_mapping_review",
      "vendor": "codex",
      "model": "inherited-exact-model-unobservable",
      "verdict": "PASS",
      "lens": "code",
      "dimension_scores": {
        "security": "PASS",
        "architecture": "PASS",
        "correctness": "PASS",
        "naming": "PASS",
        "tests": "PASS",
        "refactoring": "PASS",
        "cross-task-coherence": "PASS",
        "external-surface-grounding": "PASS",
        "principles-conformance": "PASS \u2014 Existing constitution inspected; temporary metadata and concern annotation introduce no product behavior or architectural change.",
        "architecture-conformance": "N/A \u2014 No applicable ratified ARCHITECTURE.md; the Audio subsystem document is explanatory and outside this delta.",
        "deliberate-simplification": "PASS",
        "deletion-first": "PASS"
      },
      "findings": [],
      "notes": [
        "Reviewed installed engineering-quality baseline, tests, code-design and docs standards.",
        "Delta contains only the disposable selected-suite command and a concern comment; existing XCTest assertions and production behavior remain unchanged.",
        "Current post-commit build log explicitly compiles the original DropFrameStatsTests.swift into komadoViewfinderTests; current native test output records 12 tests and zero failures."
      ],
      "reviewed_sha": "55e565a86c25d2ae2e307b36c63d686edbd2e4b7",
      "review_target_sha": "f781aa348acfd1429a4ae4d77947dddf7e7d7a40",
      "probe_confirmations": [
        {
          "artifact": "komadoViewfinderTests/Unit/Utilities/DropFrameStatsTests.swift",
          "reviewed_sha": "f781aa348acfd1429a4ae4d77947dddf7e7d7a40",
          "quote": "Test Case '-[komadoViewfinderTests.DropFrameStatsTests testZeroDropsNoEmit_FreshAccumulatorStaysSilent]' passed (0.000 seconds).",
          "source_to_test": {
            "suite": "DropFrameStatsTests",
            "test": "testZeroDropsNoEmit_FreshAccumulatorStaysSilent"
          }
        }
      ]
    }
  ],
  "findings": [],
  "adversarial": [
    {
      "command": "xcrun xctest -XCTest komadoViewfinderTests.DropFrameStatsTests /private/tmp/loom-accept-viewfinder-dd/Build/Products/Debug/komadoViewfinder.app/Contents/PlugIns/komadoViewfinderTests.xctest",
      "artifact": "komadoViewfinderTests/Unit/Utilities/DropFrameStatsTests.swift",
      "confirmation": {
        "reviewer": "/root/native_mapping_review",
        "reviewed_sha": "f781aa348acfd1429a4ae4d77947dddf7e7d7a40",
        "quote": "Test Case '-[komadoViewfinderTests.DropFrameStatsTests testZeroDropsNoEmit_FreshAccumulatorStaysSilent]' passed (0.000 seconds).",
        "source_to_test": {
          "suite": "DropFrameStatsTests",
          "test": "testZeroDropsNoEmit_FreshAccumulatorStaysSilent"
        }
      }
    }
  ]
},
{
  "schema": "loom-attestation/v2",
  "change_id": "2026-12-01-native-reuse-acceptance",
  "content_digest": "1cd660edfce8846f23b0de9a8145b27b61764779",
  "executions": [
    {
      "kind": "package-tests",
      "command": "xcrun xctest -XCTest komadoViewfinderTests.DropFrameStatsTests /private/tmp/loom-accept-viewfinder-dd/Build/Products/Debug/komadoViewfinder.app/Contents/PlugIns/komadoViewfinderTests.xctest",
      "artifact": "",
      "result": "pass",
      "command_digest": "e13aa18b151790f582739d30689407f0b272202f52f8571d3fd09476e7117fca"
    },
    {
      "kind": "adversarial",
      "command": "xcrun xctest -XCTest komadoViewfinderTests.DropFrameStatsTests /private/tmp/loom-accept-viewfinder-dd/Build/Products/Debug/komadoViewfinder.app/Contents/PlugIns/komadoViewfinderTests.xctest",
      "artifact": "komadoViewfinderTests/Unit/Utilities/DropFrameStatsTests.swift",
      "result": "pass",
      "command_digest": "e13aa18b151790f582739d30689407f0b272202f52f8571d3fd09476e7117fca",
      "evidence": "reviewer",
      "confirmation": {
        "reviewer": "/root/native_mapping_review",
        "reviewed_sha": "f781aa348acfd1429a4ae4d77947dddf7e7d7a40",
        "content_digest": "1cd660edfce8846f23b0de9a8145b27b61764779",
        "quote": "Test Case '-[komadoViewfinderTests.DropFrameStatsTests testZeroDropsNoEmit_FreshAccumulatorStaysSilent]' passed (0.000 seconds).",
        "source_to_test": {
          "suite": "DropFrameStatsTests",
          "test": "testZeroDropsNoEmit_FreshAccumulatorStaysSilent"
        }
      }
    }
  ],
  "verdicts": [
    {
      "reviewer": "/root/acceptance",
      "vendor": "codex",
      "model": "inherited-exact-model-unobservable",
      "lens": "code",
      "verdict": "PASS",
      "findings": [],
      "notes": [
        "Personally inspected fixture-only delta, native safe selected tests, source mapping and actual passing build/test logs. No full-app or Loom-change code review verdict implied."
      ]
    },
    {
      "reviewer": "/root/native_mapping_review",
      "vendor": "codex",
      "model": "inherited-exact-model-unobservable",
      "verdict": "PASS",
      "lens": "code",
      "dimension_scores": {
        "security": "PASS",
        "architecture": "PASS",
        "correctness": "PASS",
        "naming": "PASS",
        "tests": "PASS",
        "refactoring": "PASS",
        "cross-task-coherence": "PASS",
        "external-surface-grounding": "PASS",
        "principles-conformance": "PASS — Existing constitution inspected; temporary metadata and concern annotation introduce no product behavior or architectural change.",
        "architecture-conformance": "N/A — No applicable ratified ARCHITECTURE.md; the Audio subsystem document is explanatory and outside this delta.",
        "deliberate-simplification": "PASS",
        "deletion-first": "PASS"
      },
      "findings": [],
      "notes": [
        "Reviewed installed engineering-quality baseline, tests, code-design and docs standards.",
        "Delta contains only the disposable selected-suite command and a concern comment; existing XCTest assertions and production behavior remain unchanged.",
        "Current post-commit build log explicitly compiles the original DropFrameStatsTests.swift into komadoViewfinderTests; current native test output records 12 tests and zero failures."
      ],
      "reviewed_sha": "55e565a86c25d2ae2e307b36c63d686edbd2e4b7",
      "review_target_sha": "f781aa348acfd1429a4ae4d77947dddf7e7d7a40",
      "probe_confirmations": [
        {
          "artifact": "komadoViewfinderTests/Unit/Utilities/DropFrameStatsTests.swift",
          "reviewed_sha": "f781aa348acfd1429a4ae4d77947dddf7e7d7a40",
          "quote": "Test Case '-[komadoViewfinderTests.DropFrameStatsTests testZeroDropsNoEmit_FreshAccumulatorStaysSilent]' passed (0.000 seconds).",
          "source_to_test": {
            "suite": "DropFrameStatsTests",
            "test": "testZeroDropsNoEmit_FreshAccumulatorStaysSilent"
          }
        }
      ]
    }
  ],
  "findings": [],
  "selection": null,
  "intent_confirmed_sha": null,
  "tested_commit": "f781aa348acfd1429a4ae4d77947dddf7e7d7a40",
  "reviewed_commit": "f781aa348acfd1429a4ae4d77947dddf7e7d7a40",
  "acceptance_status": []
}
]
```


Tried on 2026-12-01 in a fresh clone at ef73d333ba6f65fe98a25ab797e141b2acb9d687, /private/tmp/loom-accept-swift. Source app originals were never accessed for writing. Fresh app clones: /private/tmp/loom-accept-refs (941f08a93fd86b228d0bf5b6dfaa5864122992e3) and /private/tmp/loom-accept-viewfinder (55e565a86c25d2ae2e307b36c63d686edbd2e4b7); both remained git-clean after the initial build/testing, before the temporary fixture configuration, concern comment and attestation steps described above.

## Setup and environment

Read root and loom-code README; dependency-isolated source checker loaded successfully using:
`UV_CACHE_DIR=/private/tmp/loom-swift-uv uv run --offline --no-project --with pytest==8.4.2 --with pyyaml==6.0.3 python loom-code/scripts/loom_checker.py --list-rules`.
Bare system python lacks PyYAML; isolated uv invocation resolved that expected setup prerequisite without global installation. Xcode 27.0 (27A266a); Apple Swift 6.4; arm64 macOS27.2 target. Initial sandboxed builds failed (Refs DNS/package fetch; Viewfinder compiler macro server malformed response); authorized escalated reruns of the same commands succeeded. No source fixes.

## 1. Unsupported Swift reuse with current reviewer confirmation

Focused source CLI/regression tests were actually executed, including test_reused_swift_requires_bound_suite_and_passing_test (both finalize-review and validate_attestation), not inferred from code. This regression uses simulated output and is not claimed as native execution. Native adopter finalization is recorded below separately.

## 2. Refuse invalid or unbound evidence

Executed focused confirmation/collection/ambiguity tests cover missing confirmations, zero/all-skipped/other-test evidence, stale revision, incorrect reviewer/quote/mapping, proven collection negatives and declaration ambiguity. Result: 109 passed across the six modules below; no test skipped.
Command:
`UV_CACHE_DIR=/private/tmp/loom-swift-uv uv run --offline --no-project --with pytest==8.4.2 --with pyyaml==6.0.3 python -m pytest -q loom-code/tests/test_probe_confirmation_finalize.py loom-code/tests/test_probe_language_suite_collection.py loom-code/tests/test_adversarial_probe_cap_coverage.py loom-code/tests/test_swift_same_line_ambiguity.py loom-code/tests/test_external_review_adversarial.py loom-code/tests/test_write_plan_station_text.py`
Captured /private/tmp/loom-accept-focused.log: `109 passed in 62.44s (0:01:02)`.

## 3. Native real-project execution in clean isolated copies

Safety: read both scripts/run-tests.sh, selected Refs source files and DropFrameStatsTests, and app entry/launch code. Only existing selected tests were run, no full app suite, no UI/device/clipboard tests; standalone xctest loads the bundle without launching app main. Selected Refs tests create temporary image/archive fixtures and clean them up. Viewfinder cases instantiate a pure accumulator with injected timestamps. Existing script's stale warning about Swift Testing filtering was experimentally checked, not assumed correct.

Build commands (both returned 0 and ** TEST BUILD SUCCEEDED **):
`xcodebuild build-for-testing -project komadoRefs.xcodeproj -scheme komadoRefs -destination platform=macOS -derivedDataPath /private/tmp/loom-accept-refs-dd CODE_SIGNING_ALLOWED=NO`
`xcodebuild build-for-testing -project komadoViewfinder.xcodeproj -scheme komadoViewfinder -destination platform=macOS -derivedDataPath /private/tmp/loom-accept-viewfinder-dd CODE_SIGNING_ALLOWED=NO`
Build logs: /private/tmp/loom-accept-refs-build.log and /private/tmp/loom-accept-viewfinder-build.log. DerivedData was initially absent and dedicated to this acceptance run. Native dependencies fetched during authorized build only.

As existing scripts do, copied each built app's Contents/MacOS/*.debug.dylib into its test bundle Contents/Frameworks; Refs also copied built Contents/Frameworks/ReaderKit.framework there. These are build artifacts, never source changes.

Actual commands:
`xcrun xctest -XCTest komadoRefsTests.ReaderViewModelLoadCancelTests,komadoRefsTests.ReaderViewModelThumbnailTests,komadoRefsTests.PageScrubberModelTests,komadoRefsTests.PageCachePrefetchTests /private/tmp/loom-accept-refs-dd/Build/Products/Debug/komadoRefs.app/Contents/PlugIns/komadoRefsTests.xctest`
`xcrun xctest -XCTest komadoViewfinderTests.DropFrameStatsTests /private/tmp/loom-accept-viewfinder-dd/Build/Products/Debug/komadoViewfinder.app/Contents/PlugIns/komadoViewfinderTests.xctest`

These use the projects' existing standalone local-runner mechanism, with explicit safe selections and isolated build paths. They do not execute the entire wrapper or Viewfinder's CI xcodebuild-test path. Refs returned 0: XCTest reported zero and Swift Testing then passed 23 tests in four suites. Viewfinder returned 0: 12 XCTest cases passed. Full captured test outputs follow.

The wrapper's separate warning gate was not run: native build logs contain AppIntents metadata-extraction warnings, so these successful build/test commands are not a claim that scripts/run-tests.sh itself passed. A native LLVM profile initially appeared as default.profraw in the Loom source cwd; this temporary generated file was inspected and removed. Subsequent fixture finalization uses dedicated LLVM_PROFILE_FILE paths under /private/tmp.

## 4. Swift recognition and existing safeguards

The executed test_adversarial_probe_cap_coverage.py cases exercise ordinary nonexecutable/shebangless committed Swift files and preserve unsupported non-Swift discovery behavior. Existing supported runner/confirmation refusal protections were executed in the same 109-test run. No package-wide rerun was performed by this acceptance tester.

## 5. Regression, release and retained evidence

Executed release synchronization tests in test_write_plan_station_text.py as part of 109 passing tests. `python3 scripts/sync_codex_manifests.py --all --check` returned 0 in the clean clone. Source README lists loom-code 3.97.0. Full suite is reserved for the automatic test suite run by finalize-review before acceptance, which blocks on failure; its command is `python3 scripts/run_package_tests.py --loom-family`. Closing independent code review and final full-suite attestation remain the calling station's work; earlier build logs are not represented as current acceptance execution.

No user-instructed skipped-by-instruction steps were present in confirmed intent or plan. No dismissed important/fatal finding was supplied.

## Native captured output: Refs

The clean-app runs below preceded disposable adopter fixture preparation. Later, the full clones received only temporary selected-scope Loom configuration, and Viewfinder one leading concern comment (then rebuilt and retested). Fixture details: Refs base 941f08a93fd86b228d0bf5b6dfaa5864122992e3, HEAD 6ec08166e74e74b8c3026f8ba5136c189f4c86fd; Viewfinder base 55e565a86c25d2ae2e307b36c63d686edbd2e4b7, HEAD f781aa348acfd1429a4ae4d77947dddf7e7d7a40. Existing tests stay in original source paths. Original prepared input clones remain untouched. Earlier copied-file minimal fixtures at /private/tmp/loom-native-adopters were exploratory setup only, were never finalized, and do not establish Acceptance 1 or 3. Only the full native-clone finalizations recorded above establish those results; reviewer identities are genuine.

```text
Test Suite 'Selected tests' started at 2026-12-01 10:09:05.029.
Test Suite 'komadoRefsTests.xctest' started at 2026-12-01 10:09:05.030.
Test Suite 'komadoRefsTests.xctest' passed at 2026-12-01 10:09:05.030.
	 Executed 0 tests, with 0 failures (0 unexpected) in 0.000 (0.000) seconds
Test Suite 'Selected tests' passed at 2026-12-01 10:09:05.030.
	 Executed 0 tests, with 0 failures (0 unexpected) in 0.000 (0.001) seconds
􀟈 Test run started.
􀄵 Testing Library Version: 2084
􀄵 Target Platform: arm64e-apple-macos14.0
􀟈 Suite PageCachePrefetchTests started.
􀟈 Test prefetch_aroundIndex5_warmsForwardNeighbors() started.
􁁛 Test prefetch_aroundIndex5_warmsForwardNeighbors() passed after 0.315 seconds.
􀟈 Test prefetch_atUpperBoundary_stopsCorrectly() started.
􁁛 Test prefetch_atUpperBoundary_stopsCorrectly() passed after 0.315 seconds.
􀟈 Test prefetch_noCapacityForNeighbor_doesNotFetch(byteBound:spreadMode:) started.
􀟈 Test case passing 2 arguments byteBound → false, spreadMode → false to prefetch_noCapacityForNeighbor_doesNotFetch(byteBound:spreadMode:) started.
􀟈 Test case passing 2 arguments byteBound → false, spreadMode → true to prefetch_noCapacityForNeighbor_doesNotFetch(byteBound:spreadMode:) started.
􀟈 Test case passing 2 arguments byteBound → true, spreadMode → false to prefetch_noCapacityForNeighbor_doesNotFetch(byteBound:spreadMode:) started.
􀟈 Test case passing 2 arguments byteBound → true, spreadMode → true to prefetch_noCapacityForNeighbor_doesNotFetch(byteBound:spreadMode:) started.
􁁛 Test prefetch_noCapacityForNeighbor_doesNotFetch(byteBound:spreadMode:) with 4 test cases passed after 1.216 seconds.
􀟈 Test prefetch_slowFetch_reducesDepth() started.
􁁛 Test prefetch_slowFetch_reducesDepth() passed after 2.075 seconds.
􀟈 Test prefetch_spreadMode_warmsSevenForward() started.
􁁛 Test prefetch_spreadMode_warmsSevenForward() passed after 0.624 seconds.
􁁛 Suite PageCachePrefetchTests passed after 4.548 seconds.
􀟈 Suite PageScrubberModelTests started.
􀟈 Test resetDiscardsOldDocumentThumbnails() started.
􁁛 Test resetDiscardsOldDocumentThumbnails() passed after 0.001 seconds.
􀟈 Test updateHoverRequestsWindowAndCaches() started.
􁁛 Test updateHoverRequestsWindowAndCaches() passed after 0.001 seconds.
􀟈 Test endHoverClearsCenterIndex() started.
􁁛 Test endHoverClearsCenterIndex() passed after 0.001 seconds.
􀟈 Test secondUpdateHoverCancelsPreviousTask() started.
􁁛 Test secondUpdateHoverCancelsPreviousTask() passed after 0.001 seconds.
􀟈 Test updateHoverWithZeroPageCountProducesEmptyWindow() started.
􁁛 Test updateHoverWithZeroPageCountProducesEmptyWindow() passed after 0.001 seconds.
􁁛 Suite PageScrubberModelTests passed after 0.001 seconds.
􀟈 Suite ReaderViewModelLoadCancelTests started.
􀟈 Test pendingThumbnailCannotReturnPreviousDocument() started.
􁁛 Test pendingThumbnailCannotReturnPreviousDocument() passed after 0.005 seconds.
􀟈 Test supersededPageCannotPublishOrClearLatestLoadingFlag(oldFails:) started.
􀟈 Test case passing 1 argument oldFails → false to supersededPageCannotPublishOrClearLatestLoadingFlag(oldFails:) started.
􀟈 Test case passing 1 argument oldFails → true to supersededPageCannotPublishOrClearLatestLoadingFlag(oldFails:) started.
􁁛 Test supersededPageCannotPublishOrClearLatestLoadingFlag(oldFails:) with 2 test cases passed after 0.002 seconds.
􀟈 Test supersededSecondaryCannotReplaceLatestSecondary(oldFails:) started.
􀟈 Test case passing 1 argument oldFails → false to supersededSecondaryCannotReplaceLatestSecondary(oldFails:) started.
􀟈 Test case passing 1 argument oldFails → true to supersededSecondaryCannotReplaceLatestSecondary(oldFails:) started.
􁁛 Test supersededSecondaryCannotReplaceLatestSecondary(oldFails:) with 2 test cases passed after 0.004 seconds.
􀟈 Test nextPageSupersedesPendingPageInSameDocument() started.
􁁛 Test nextPageSupersedesPendingPageInSameDocument() passed after 0.001 seconds.
􀟈 Test failedReplacementDiscardsOldDocument() started.
􁁛 Test failedReplacementDiscardsOldDocument() passed after 0.001 seconds.
􀟈 Test replacingLooseSequenceWithSharedFirstFileUsesNewSecondary() started.
􁁛 Test replacingLooseSequenceWithSharedFirstFileUsesNewSecondary() passed after 0.001 seconds.
􀟈 Test test_loadTask_seam_exists() started.
􁁛 Test test_loadTask_seam_exists() passed after 0.001 seconds.
􀟈 Test test_concurrentLoad_url_secondSupersedes() started.
􁁛 Test test_concurrentLoad_url_secondSupersedes() passed after 0.003 seconds.
􀟈 Test test_concurrentLoad_imageFiles_secondSupersedes() started.
􁁛 Test test_concurrentLoad_imageFiles_secondSupersedes() passed after 0.002 seconds.
􀟈 Test test_sequentialLoad_url_replacesState() started.
􁁛 Test test_sequentialLoad_url_replacesState() passed after 0.001 seconds.
􁁛 Suite ReaderViewModelLoadCancelTests passed after 0.024 seconds.
􀟈 Suite ReaderViewModelThumbnailTests started.
􀟈 Test replacingDocumentDiscardsCachedThumbnail() started.
􁁛 Test replacingDocumentDiscardsCachedThumbnail() passed after 0.001 seconds.
􀟈 Test fetchesDecodesAndCaches() started.
􁁛 Test fetchesDecodesAndCaches() passed after 0.001 seconds.
􀟈 Test noArchiveReturnsNil() started.
􁁛 Test noArchiveReturnsNil() passed after 0.001 seconds.
􁁛 Suite ReaderViewModelThumbnailTests passed after 0.002 seconds.
􁁛 Test run with 23 tests in 4 suites passed after 4.578 seconds.
```

## Native captured output: Viewfinder

```text
Test Suite 'Selected tests' started at 2026-12-01 10:09:08.112.
Test Suite 'komadoViewfinderTests.xctest' started at 2026-12-01 10:09:08.113.
Test Suite 'DropFrameStatsTests' started at 2026-12-01 10:09:08.113.
Test Case '-[komadoViewfinderTests.DropFrameStatsTests testBatchReachesInterval_EmitsSummaryWithCountsTotalSpan]' started.
Test Case '-[komadoViewfinderTests.DropFrameStatsTests testBatchReachesInterval_EmitsSummaryWithCountsTotalSpan]' passed (0.001 seconds).
Test Case '-[komadoViewfinderTests.DropFrameStatsTests testDistinctReasons_NotMerged]' started.
Test Case '-[komadoViewfinderTests.DropFrameStatsTests testDistinctReasons_NotMerged]' passed (0.000 seconds).
Test Case '-[komadoViewfinderTests.DropFrameStatsTests testIndefiniteLastTimestamp_StillEmitsSummaryWithZeroSpan]' started.
Test Case '-[komadoViewfinderTests.DropFrameStatsTests testIndefiniteLastTimestamp_StillEmitsSummaryWithZeroSpan]' passed (0.000 seconds).
Test Case '-[komadoViewfinderTests.DropFrameStatsTests testInjectedTimestamps_SpanIsDeterministic]' started.
Test Case '-[komadoViewfinderTests.DropFrameStatsTests testInjectedTimestamps_SpanIsDeterministic]' passed (0.000 seconds).
Test Case '-[komadoViewfinderTests.DropFrameStatsTests testMonotonicSpan_RendersPositiveSeconds]' started.
Test Case '-[komadoViewfinderTests.DropFrameStatsTests testMonotonicSpan_RendersPositiveSeconds]' passed (0.000 seconds).
Test Case '-[komadoViewfinderTests.DropFrameStatsTests testNonMonotonicSpan_RendersZeroSeconds]' started.
Test Case '-[komadoViewfinderTests.DropFrameStatsTests testNonMonotonicSpan_RendersZeroSeconds]' passed (0.000 seconds).
Test Case '-[komadoViewfinderTests.DropFrameStatsTests testOverflowSpan_RendersZeroWithoutTrap]' started.
Test Case '-[komadoViewfinderTests.DropFrameStatsTests testOverflowSpan_RendersZeroWithoutTrap]' passed (0.000 seconds).
Test Case '-[komadoViewfinderTests.DropFrameStatsTests testSingleDrop_SpanIsZero]' started.
Test Case '-[komadoViewfinderTests.DropFrameStatsTests testSingleDrop_SpanIsZero]' passed (0.000 seconds).
Test Case '-[komadoViewfinderTests.DropFrameStatsTests testThirtiethDrop_EmitsOncePerBatch]' started.
Test Case '-[komadoViewfinderTests.DropFrameStatsTests testThirtiethDrop_EmitsOncePerBatch]' passed (0.000 seconds).
Test Case '-[komadoViewfinderTests.DropFrameStatsTests testTwentyNinthDrop_IsSilent]' started.
Test Case '-[komadoViewfinderTests.DropFrameStatsTests testTwentyNinthDrop_IsSilent]' passed (0.000 seconds).
Test Case '-[komadoViewfinderTests.DropFrameStatsTests testUnknownReason_AppearsInBreakdown]' started.
Test Case '-[komadoViewfinderTests.DropFrameStatsTests testUnknownReason_AppearsInBreakdown]' passed (0.000 seconds).
Test Case '-[komadoViewfinderTests.DropFrameStatsTests testZeroDropsNoEmit_FreshAccumulatorStaysSilent]' started.
Test Case '-[komadoViewfinderTests.DropFrameStatsTests testZeroDropsNoEmit_FreshAccumulatorStaysSilent]' passed (0.000 seconds).
Test Suite 'DropFrameStatsTests' passed at 2026-12-01 10:09:08.116.
	 Executed 12 tests, with 0 failures (0 unexpected) in 0.003 (0.003) seconds
Test Suite 'komadoViewfinderTests.xctest' passed at 2026-12-01 10:09:08.116.
	 Executed 12 tests, with 0 failures (0 unexpected) in 0.003 (0.004) seconds
Test Suite 'Selected tests' passed at 2026-12-01 10:09:08.116.
	 Executed 12 tests, with 0 failures (0 unexpected) in 0.003 (0.005) seconds
```

