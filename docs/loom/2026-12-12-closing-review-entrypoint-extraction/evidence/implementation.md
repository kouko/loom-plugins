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

The inert source archive `verification-source.json` reverses only explicit relative-path rebasing and the
three new routing passages, then reconstructs the complete original entry
byte-for-byte. Every other original package file remains unchanged. This
inventory is derived from the pre-change original, not from candidate wording.
The check also recounts gate identities and resolves moved Markdown links and
the reviewer path. It is an evidence-only bounded checker, not a new runtime
loader or a test-suite full-prose pin.

Recompute it outside the change store, without installing a program there:

```sh
python3 - <<'PY'
import json
from pathlib import Path
archive = Path('docs/loom/2026-12-12-closing-review-entrypoint-extraction/evidence/verification-source.json')
Path('/private/tmp/recompute-closing-review-extraction.py').write_text(json.loads(archive.read_text())['recompute_source'])
PY
python3 /private/tmp/recompute-closing-review-extraction.py /private/tmp/loom-critique-extraction-20261212
```

The first complete suite's code group returned **1 failed, 3,093 passed in
143.08s**. Its existing `test_change_stores_hold_no_program_outside_their_probe_directory`
rejected the one-off runnable verifier at `evidence/verify-extraction.py`.
The defect class is a runnable evidence program outside `evidence/probes/`.
All cumulative changed paths and the current change's evidence were searched;
this was the only program outside an allowed probe location. The fix preserves
its original source and explicit-root recomputation variant as inert JSON,
executes only the reconstructed temporary program, and leaves the existing
guard and its allowlist unchanged. No product-behavior failure was observed
that would justify a new adversarial probe.

The second complete suite passed the code and design groups, then stopped at
the workflow independent-advisor README/consent module: **3 failed, 10 passed
in 0.04s**. A focused reproduction returned **3 failed, 10 passed in 0.03s**.
This exposed the same entrypoint-only locator class in cross-plugin consumers,
which the initial narrow locator search had missed. The changed runtime and
all four test roots were then searched; the source-reference pattern matched
16 modules, including help/path and README-only checks. Three test cases in
the independent-advisor module still read only the entry despite checking
obligations now in the directly routed external procedure. Its shared test-only
reader now follows that inline gate's link and fails closed on a missing route.
Every original assertion and affirmative/negated synthetic check is retained.
The full matching-module inventory, exact cases, commands and outcomes are
archived in `consumer-locator-repair.json`.

All **16 matching modules passed: 263 tests in 32.27s**. The unique inline
`review.external-dispatch` gate and its executable registry evaluation remain
unchanged. No additional runtime obligation change was needed. To honor the
repository's touched-plugin version rule, the workflow test-only consumer fix
also carries a patch release, **5.33.1**; runtime workflow guidance is unchanged.
The code/workflow release metadata checks returned **58 passed in 0.16s**.
The plan records the related cross-plugin test and release metadata explicitly.
These focused successes do not turn either failed complete suite into a pass;
a fresh complete suite remains required.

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
