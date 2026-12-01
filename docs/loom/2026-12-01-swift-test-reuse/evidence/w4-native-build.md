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
