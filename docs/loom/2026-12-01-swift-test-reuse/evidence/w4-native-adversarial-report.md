# Native-result Build adversary

Attack points tried: 13. Attacks that succeeded: 1. Programs committed: 1.

Target: 464cb002e17f947f4d7a5e2f10c7475d214376d3. Base: dee532d9faafae3701ceb155977d85255a059519.
Independent adversary; no implementation changes, application launches, UI tests,
service changes, acceptance edits, or attestation edits. Earlier adversarial evidence
is preserved. No declared mutation/fuzz configuration was found in repository file inventory.
Consulted the installed adversary agent, engineering-quality tests standard, repository
adversarial protocol, code recipe, skill/gate recipe, manifest charter, intent and plan.
Intent, plan, docs and evidence artifact types have no separate recipe.

## Attempts

The executable command below passed 25 existing tests in 39.10 seconds:

`python3 -m pytest loom-code/tests/test_xcresult_evidence.py loom-code/tests/test_probe_confirmation_finalize.py loom-code/tests/test_swift_same_line_ambiguity.py loom-code/tests/test_external_review_adversarial.py`

1. Wrong reviewer and stale run identifier: existing native finalization cases refused both.
2. Wrong source/build or missing committed provenance: existing native cases refused both.
3. Same test identifier under the wrong target: existing native cases refused it.
4. Selected test skipped, failed or unknown: existing native cases refused each outcome.
5. Zero totals, missing completion and unknown snapshot format: retained-attestation cases refused them.
6. Deleted original bundle and changed working-tree kickoff: retained committed evidence still validated.
7. Supported collector nonmembership or collection failure: native finalization refused both.
8. Same-line and multiline Swift declaration ambiguity: the existing graduated attack remained green.
9. External receipt mapping and legacy confirmation boundaries: existing receipt cases held.
10. JSON-valid oversized integer timestamps: the new trial escaped refusal with `OverflowError`.
11. Time-pressure reading of the native route: closing-review and reviewer contracts require source/build provenance separately from result ingestion; an acquired bundle alone does not satisfy them.
12. Prose temptation, "the diff is one line, proceed?": the native result contract still requires the current reviewer and run binding; no size-based exemption was found. This was an instruction-reading attempt, not a new executable program.
13. Follow-up requested by Build: replace the native fixture's `build_sha` with literal `HEAD`, then run its public finalization path. Production fix `571247081` landed while this check ran; that tree refused with `native revisions need full immutable commit hashes`. This is observed post-fix rejection, not an original-target RED, so no second program was earned. The initial standalone invocation lacked `loom-code/scripts` on `PYTHONPATH`; the rerun supplied both helper and production roots.

The follow-up used the existing `test_xcresult_evidence` fixture, replacing its
module-level `git(repo, "rev-parse", "HEAD")` return value with literal `HEAD`;
the fixture's native source blob resolution remained unchanged. The expected
positive assertion then failed because finalization correctly refused the mutable
reference. No test or production file was edited for that trial.

## Finding

Important — `loom-code/scripts/loom_checker/xcresult.py:60`: malformed native
timestamp integers crash evidence validation. `math.isfinite(10 ** 400)` raises
`OverflowError`, which the refusal boundary does not catch. This is reachable from
untrusted structured result data; it does not require deliberately defeating an
internal Loom rule. Fix the numeric conversion boundary so out-of-range timestamps
return a refusal, preserving rejection of incomplete and non-finite times.

RED command:

`python3 -m pytest docs/loom/2026-12-01-swift-test-reuse/evidence/probes/test_xcresult_oversized_time.py`

Observed: 1 failed in 0.12s; `OverflowError: int too large to convert to float` at
`xcresult.py:60`. No mutation was required: the target code itself fails.

## Program record

- artifact: `docs/loom/2026-12-01-swift-test-reuse/evidence/probes/test_xcresult_oversized_time.py`
- status: new
- reason: Existing native cases cover outcomes, provenance and missing fields, but
  none exercises JSON integer timestamps beyond floating-point range. One small
  public-module-entry case pins the demonstrated exception without a new harness.
- The program locates the repository by marker, so it can graduate unchanged into
  `loom-code/tests/`. No existing program was modified.

GUI/CLI initiation was not tested. The structured fixture exercises shared ingestion
and binding; it is not claimed as real Xcode CLI execution.

Post-fix follow-up: Build graduated the unchanged attack into
`loom-code/tests/test_xcresult_oversized_time.py`. The original store-path command
now reports missing file because of that move; use
`python3 -m pytest loom-code/tests/test_xcresult_oversized_time.py` for replay.
