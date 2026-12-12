# Conditional procedure extraction

## Preserved obligations and source

The fixed original is commit `5b2fdcb7ab1238f20872e5a97f00e10c01fafbfb`.
`baseline.json` stores every original closing-review package file before edits.
The complete original external-dispatch gate body moves to
`references/external-dispatch.md`; all original external obligations, including
consent disclosure, latest-choice refresh, host approval, result validation,
fresh authorization for retry and receipt binding, are preserved there.
The unique gate marker remains in the entry around the mandatory conditional
read and the authority boundary. The unchanged selection and incumbent-review
paragraphs remain inline. The native declaration/provenance/negative-result
paragraph moves to `references/native-confirmations.md`; its route is placed
before reviewer input assembly and repeated at finalization.

`verify-extraction.py` reverses only explicit relative-path rebasing and the
three new routing passages, then reconstructs the complete original entry
byte-for-byte. Every other original package file remains unchanged. This
inventory is derived from the pre-change original, not from candidate wording.
The check also recounts gate identities and resolves moved Markdown links and
the reviewer path. It is an evidence-only bounded checker, not a new runtime
loader or a test-suite full-prose pin.

## Measurements

Whitespace words over all UTF-8 files in the closing-review skill:

- Entry: 4,970 original, 4,058 candidate, 912 fewer (18.35%).
- Package: 11,188 original, 11,313 candidate, 125 more.
- The increase is routing and retained inline boundaries. Relocation earns no
  package saving, token, latency, cost or total runtime-context claim.
- Actual fixture read populations are recorded separately by the decision-slice
  harness; those are full requested target-file unions, not the entire model
  context. No behavioral outcome is inferred from these static measurements.

## Existing coverage and observed checks

The existing external-retry coverage locates the same complete obligation in
the resource directly named by the inline gate. Its three substantive assertions
remain unchanged, as do the bounded-episode checks in the same test. No test
case was deleted. This is a locator adaptation, not a new capability registry.

The first actual focused run after the move returned **1 failed, 25 passed**:
`test_outside_retry_requires_new_authorization_in_both_owner_clauses` could no
longer locate the relocated complete external procedure in the entry. After
the locator adaptation, recovery, dispatch-profile, contract-manifest and
folder-flatness tests returned **53 passed in 3.14s**. Adding the existing
write-plan release-pin module returned **96 passed in 3.18s**. The command was:

```sh
UV_CACHE_DIR=/private/tmp/loom-closing-review-uv uv run --offline --isolated \
  --with-requirements requirements-package-tests.lock python -m pytest -q \
  loom-code/tests/test_write_plan_station_text.py \
  loom-code/tests/test_closing_review_recovery_rules.py \
  loom-code/tests/test_dispatch_profile_contract.py \
  loom-code/tests/test_contract_manifest.py tests/test_skill_folder_flatness.py
```

Earlier startup attempts failed before test execution: default uv cache write
permission, isolated-cache sandbox DNS, then host Python missing pytest.
The locked dependencies were installed into the task-only uv cache with host
approval; the focused command above then worked offline. These startup failures
are not counted as product REDs. Two patch preparation attempts failed before
mutation (truncated JSON output, then out-of-order patch hunks). A fixture setup
command was blocked before execution for a recursive-delete operation; the
successful setup constructs independent copies without deleting directories.
These failed attempts remain disclosed rather than being reported as tests.

## Delivery limits at implementation handoff

The six original/candidate fixtures are isolated, explicitly limited review
preparation decisions. They do not dispatch outside vendors, run Xcode, merge,
or prove full integration. Fresh actors and independent acceptance assessment
are owned by the coordinator. The complete package suite, adversarial pass,
formal closing review, attestation and PR are pending at this handoff; the
focused results and exact reconstruction do not substitute for them.
