# W4-01 native evidence Build

## Scope and design

Defect class: text/global-name identity excludes valid native Swift tests and
there is no shared native evidence path. Main searched the touched finalize,
attestation and reviewer consumers before dispatch. This task adds the shared
reader and both real callers; reviewer contract carriage belongs to W4-02.

Input adversarial item: `command: "native-xcresult"`, committed Swift `artifact`,
`native_result: {bundle, target, test_id}`, and `confirmation` containing the
existing reviewer/reviewed_sha/quote fields plus `native_run`:

```
{run_id, snapshot_digest, artifact, target, test_id, source_blob,
 build_sha, provenance, provenance_blob}
```

The command is an ingestion marker, never a test launcher. Both GUI and CLI
bundles use `xcrun xcresulttool get test-results summary|tests --schema-version
0.4.0 --path BUNDLE`. No app source changes or tests were launched. The bundle's
Info.plist `rootId.hash` is the native bundle identity called `run_id`; it is not
a newly invented run timestamp. SourceLocation is optional and unused.

The inline retained snapshot is `{schema: "xcresult-0.4.0", run_id, summary,
tests}`. SHA256 covers UTF-8 JSON with sorted keys, compact separators and no
NaN. The full pinned native outputs are retained to make the digest directly
reproducible by a reviewer; size grows with the entire suite, not just the
selected test. No bounded-size claim. Native target plus opaque nodeIdentifier
selects the case; display labels and global method-name uniqueness do not.
All matching repetitions and parameter children must pass. Failed runs,
unknown outcomes, incomplete timing/counts and missing selected tests close.

Reviewer trust boundary: reviewer identity must occur in this round's verdicts.
reviewed_sha and build_sha must have selected functional content; source_blob
must match the artifact at build_sha. The binding also names run_id, digest,
target and test_id. Provenance is a committed repo-relative evidence artifact,
with its blob pinned at the selected revision. The reviewer must inspect that
artifact for this specific build/run; a fresh HEAD assertion alone is
structurally insufficient. These checks detect mismatches, not dishonest
reviewers or forged logs. They do not cryptographically prove build provenance.
Later validation uses the retained snapshot and committed provenance, never
the lifetime of DerivedData. Legacy standalone text confirmation is unchanged.

## RED / GREEN

- RED: `python3 -m pytest -q loom-code/tests/test_xcresult_evidence.py`
  failed behaviorally because public finalize tried to execute the ingestion
  marker and returned ENOENT. No production native implementation existed.
- GREEN: new case exercises public finalize and later validate; rejection
  controls cover reviewer/run/build/provenance/target, absent Info.plist,
  malformed input, skipped/failed/unknown selected outcomes, zero/incomplete
  counts, unsupported retained schema and digest/source mismatch.
- Regression: `python3 -m pytest -q loom-code/tests/test_xcresult_evidence.py
  loom-code/tests/test_probe_confirmation_finalize.py
  loom-code/tests/test_probe_language_suite_collection.py
  loom-code/tests/test_swift_same_line_ambiguity.py` — final rerun 43 passed
  (30.29s), including the additional acquisition controls.
- `git diff --check` passed. Full package suite, adversary and closing review
  remain with the main agent; this record is not acceptance or attestation.

## Real read-only observation

The original GUI bundle retained in research/02 was read through the production
acquirer. Schema 0.4.0 succeeded, summary Passed, inline snapshot approximately
1,038,498 JSON bytes. Canonical digest:
`5991df897696aa01c2bceba3ea974f94b50f2a44e51ad1f6c0e113bcb3bd6bf9`.
This is ingestion evidence only: its unrelated working-copy build has no
reviewer provenance for this Loom revision. CLI initiation remains unverified;
fake xcresulttool integration tests verify shared ingestion without claiming a
real CLI test run. Neither existing attestation nor acceptance report was edited.

## Completed Build integration

Functional target: a4372448dc02c2b6de957c8ddf4235107be7e542. Base:
dee532d9faafae3701ceb155977d85255a059519. sync-trunk reported up to date,
with no commit added, both before and after the final correction.

The declared full command was executed with an isolated uv environment:
`uv run --isolated --with-requirements requirements-package-tests.lock python scripts/run_package_tests.py --loom-family -q`.
The first run exited 1: 3,049 tests in the code group passed, but the
change-store guard refused six exploratory source samples outside its probe
store. W5-03 preserves those samples byte-for-byte as documentary Markdown
snapshots; the guard itself was not changed.

The repeated complete command exited 0. Its 17 pytest group summaries add up
to **4,253 passed**; every shell inventory command also completed successfully.
Full local output: /private/tmp/loom-native-package-final.log. The prior failed
output remains /private/tmp/loom-native-package.log.

Separate committed adversarial executions after the successful suite:

- `python3 -m pytest loom-code/tests/test_xcresult_oversized_time.py -q`:
  exit 0, 1 passed in 0.16s.
- `python3 -m pytest loom-code/tests/test_swift_same_line_ambiguity.py -q`:
  exit 0, 2 passed in 1.29s.

The independent native adversary reported 13 attack points, one demonstrated
timestamp defect and one earned program, now graduated unchanged. Its
additional immutable-reference check observed post-fix rejection only;
the implementer's public-finalize REDs establish the earlier HEAD acceptance.
No important finding was dismissed. No acceptance or review result is implied
by these Build checks; fresh closing review follows.

## W4-02 contract carriage

Whole-class scan: reviewer.md, closing-review/SKILL.md, adversarial.md,
reviewers.py, attestation.py and manifest execution grammar were read/searched
for source_to_test, probe_confirmations and native execution assumptions.
Legacy-only universal wording in the reviewer, station and adversarial
reference was narrowed to text routes; the manifest now describes native
ingestion. Main approved and updated W4-02's plan Files for both extra consumers.

RED: the existing public outside-receipt test was extended with a complete
native_run; attach_outside_receipt rejected it as malformed. A second RED
showed substitution of the attributed native run_id was accepted despite
unchanged raw YAML. The fix validates all native binding fields and compares
native confirmation lists with raw YAML. This comparison is native-only;
historical text/raw-attribution shapes retain their prior behavior.

GREEN: `python3 -m pytest -q loom-code/tests/test_external_review_adversarial.py
loom-code/tests/test_probe_confirmation_finalize.py
loom-code/tests/test_xcresult_evidence.py` — 23 passed (37.77s).

Guidance now identifies the acquisition entry and canonical digest algorithm,
committed provenance path/blob, independent content inspection, source/build
assurance and the distinction between ingestion and test initiation. It does
not claim hashes establish provenance or require sourceLocation. Native known
negatives never route to the standalone text fallback.

Prose self-review checked dropped sentences, changed numbers/names, obligation
polarity and relative links in all changed reviewer/station/reference/manifest
paragraphs. Legacy source_to_test and text whole-line obligations remain in
their original route. No attestation or acceptance report was edited.

## W4-01 admission correction

Main identified a supported-collector bypass. Whole-content scan of finalize.py
and attestation.py found the new native enqueue/continue ran before the shared
membership check; legacy admission already rejected proven nonmembership and
collection errors. Attestation validation intentionally stays committed-only,
with no package recollection.

RED: extending the native public-finalize case with a real pytest package
collector that only collected another file returned success for the native
Swift artifact, instead of the expected membership refusal. The fix moves native
enqueue after the existing shared admission. The same case also verifies that
a supported collector's import error is refused as collection unavailable.
Unknown Swift collectors still admit reviewer-bound native evidence. No
collector was added to attestation validation and no native outcome overrides
proven nonmembership.

GREEN: native, confirmation-finalize, language-suite collection and same-line
ambiguity focused files: 43 passed (31.68s). The subsequent native-only rerun
passed (7.96s), including a dirty-checkout package-command control showing
later native validation uses committed content without recollecting tests.

## W4-03 release coherence

Verified local origin/main's loom-code manifest is 3.96.0; retain the existing
unmerged minor 3.97.0. Updated that changelog section, the three plugin README
translations and root overview with shared GUI/CLI result ingestion, reviewer
provenance, standalone fallback and the observed CLI-initiation limitation.
Reviewer guidance recommends the existing publication-only evidence store for
post-run provenance so recording evidence does not change build content.
Refreshed plan intent reference to canonical confirmation 930f32fa and retained
the supported-collector correction under W4-01.

`python3 scripts/sync_codex_manifests.py --all` completed without generated
changes. Existing focused release metadata/README pin tests: 5 passed (0.11s).
The plan checker and `git diff --check` passed. No redundant release tests were
added because the version remains unchanged. Re-read all added README,
changelog, reviewer and plan prose for dropped obligations, version numbers,
names and relative links; original text-route safeguards remain intact.
No full suite, adversary, acceptance, attestation generation or publication was
performed by this task.

## W5 bounded boundary corrections

Numeric conversion class: independent committed program e5711f44 reproduced
OverflowError at `math.isfinite(summary[key])` for JSON-valid `10 ** 400`
timestamps. Full-content search of changed native evidence and legacy evidence
modules found this single unsafe conversion. The native refusal boundary now
catches OverflowError. The exact adversary program was git-moved unchanged to
`loom-code/tests/test_xcresult_oversized_time.py` (100% rename).

Persistent reference class: native reviewed_sha and build_sha reached git/digest
without the fixed-hash syntax check present in legacy finalize confirmation.
The bounded scan covered both native consumers and the legacy finalize and
attestation surfaces. Extending the existing public finalize case reproduced
success for reviewed_sha=HEAD; a separate unmodified-production run reproduced
success for build_sha=HEAD. Native references now require full lowercase
40/64-character commit hashes before git/digest use. Reviewer guidance names
that native requirement; legacy abbreviated-hash behavior is unchanged.

The initial independent follow-up attempt failed before producing a result;
its later check observed only post-fix rejection, not pre-fix RED. These fixes
do not claim an extra independent review or acceptance run. No acceptance
report or attestation was edited.

GREEN: `python3 -m pytest -q loom-code/tests/test_xcresult_evidence.py
loom-code/tests/test_xcresult_oversized_time.py
loom-code/tests/test_probe_confirmation_finalize.py` — 14 passed (30.66s).
Plan checker and `git diff --check` passed. Full package/adversarial execution
remains assigned to the main agent.

## W5-03 archive-only correction

The real full package run stopped at the existing committed-change-store guard:
six exploratory research source files were mistaken for runnable programs
outside evidence/probes; 3049 other tests in that group passed. The failure is
retained at `/private/tmp/loom-native-package.log`. These samples document
past disposable experiments, not reusable packages or adversarial programs.

Consolidated all six original sources into one Markdown document with separate
named fenced blocks and removed standalone copies. No guard, executable cap or
production code changed. A read-only check compared each block's bytes with
its original committed blob: 6/6 exact matches. All six updated relative
file/heading links resolved. Read-back confirmed positive/negative Swift
controls, native standalone commands, selected Xcode configuration changes and
timeouts remained verbatim. `git diff --check` passed. The store guard reads
HEAD, so its focused rerun follows this archive commit, before task delivery.
