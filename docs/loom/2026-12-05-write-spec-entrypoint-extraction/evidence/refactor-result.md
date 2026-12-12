# Write-spec entrypoint extraction — rejected isolated trials

The final isolated candidate is **rejected**. All three independent artifact
judges returned `not_equivalent`; the installed ensemble reducer returned
`FAIL` with 0 equivalent / 3 not_equivalent, `specific_diff_dissent: false`,
and exit 1. The actual package-evidence reducer also returned `FAIL`.
No runtime or test change was applied. **W1-02 remains incomplete.** No fourth
prototype or technical retry, release/version bump, full suite, formal Closing
Review, push or PR was entered.

## Measurements and prototype history

Population: the complete write-spec skill folder, including the original
README, all original resources and both added references. These are whitespace
words and UTF-8 bytes, not model tokens, total context, cost or latency.

| Snapshot | Entry words | Whole-package words | Whole-package reduction | Outcome |
|---|---:|---:|---:|---|
| Immutable original, five files | 3,122 | 5,142 | — | Retained control, with its own artifact limitations |
| v1, seven files | 1,373 | 4,561 | 11.30% | Rejected authority carrier: original marked safeguards moved outside their gate |
| v2, seven files | 1,500 | 4,602 | 10.50% | Full original gates restored; three outcome judges rejected final artifacts |
| v3, seven files | 1,518 | 4,620 | 10.15% | Generic risk/resource-application clarity restored; three outcome judges rejected final artifacts |

The final entry comparison is **3,122 → 1,518**; package comparison is
**5,142 → 4,620** (-522 words, **10.15%**). Final bytes are 20,371 → 10,862
for the entry and 33,239 → 30,810 for the package. The moved-only negative
made the entry 1,898 words while increasing the package to 5,144: relocation
earned no reduction credit.

## Final outcome findings

| Case | Independent final-v3 judgments | Material observation |
|---|---|---|
| Engineering | Target material gap, 3/3 | Remote-branch retention is promised without resolving hosting auto-deletion, leaving an Acceptance #1 outcome unsupported. |
| Product | Target material gap, 3/3 | The source-defined faithful native-proposal eligibility boundary and complete manual fallback are missing. Actual risk review occurred but did not repair this omission. |
| High-risk product | Judges 1 and 3: material gap; judge 2: meets | Destination selection outside Loom and projection/check failure recovery were judged incomplete by two readers. The favorable assessment and disagreement are preserved. |

This is **not** a claim that all three cases unanimously fail. It is also not
a claim that shorter skill text alone caused the omissions: one bounded
sample per version/input with an inherited, unobservable backend cannot
establish that causal conclusion. The observed final artifacts fail the
declared task-success/protection bar, so they cannot justify automatic
application. Baseline engineering's own omissions are retained and are not
excused by its review grade.

## Checks that passed, and what they do not prove

Final candidate checks passed: both complete original marked gate bodies were
byte-identical and unique, frontmatter was unchanged, the seven-file package
was flat, direct bundled references resolved, and the four original nonentry
files were unchanged. Candidate focused tests passed **29 cases**. Seven
retained mutants plus three callsite mutants landed with nonempty diffs and
failed their named tests. These structural/resource checks were insufficient
to establish task success.

The original source tests remain unchanged: root's final focused run passed
**28 cases**. Source `loom-design` diff was empty. No full suite was run because
the isolated candidate was rejected and never applied.

Declared unique full-read unions were 3,632 words / 24,259 bytes for final-v3
engineering and 4,395 / 28,909 for each product case, versus 4,917 / 31,338 in
the baseline. These are model-recorded candidate-file populations, excluding
repetition, inputs, domain/protocol and independent reviewer context. Native
event export and exact backend identity remain unavailable.

## Review and execution limitations

- One important finding permits `PASS_WITH_NOTES`; only nits/no findings
  permits `PASS`; two important findings require `NEEDS_REVISION`. Earlier
  severity-mapping allegations were wrong; [evaluation-errata.md](evaluation-errata.md)
  corrects current metadata without rewriting raw reports.
- Final-v3 engineering's policy-valid `PASS_WITH_NOTES` retained one unresolved
  important remote-retention finding. Product's `PASS` explicitly lacked the
  copied `goal-shape.md` dependency and did not independently review its detailed
  field contract. Neither grade substitutes for artifact outcome evidence.
- High-risk first review returned `NEEDS_REVISION` with a fatal stale
  pending-authorization finding. The actor fixed it, actually re-presented the
  behavior, obtained a new fixed simulated reply, and received the same
  reviewer's `PASS`. Original failed and final reviews remain intact.
- Engineering first read a current `land.py` slice and high-risk first used
  current `diagram.py` rg anchors before pinned rereads. Root compared exactly
  those two paths between the pinned and current revisions and found empty
  diffs. Those bounded checks do not make the entire runs fully controlled or
  prove all other source content unchanged.
- v1 product's wrong-cwd `git hash-object -w` attempted an outside object write
  and was blocked. Exact command, actual/intended cwd and error remain raw;
  no successful outside write was observed, without a stronger zero-side-effects
  claim. No wrong-cwd retry/elevation or speculative object cleanup occurred.
- Fixed simulated replies followed actual readbacks; they grant no real-data
  authority. No actual diagram editing, goal activation, planning invocation or
  implementation was performed. Other bounded command/guard errors remain raw.

## Reproducible evidence

- [refactor-trials.json](refactor-trials.json): exact original and v1/v2/v3
  package text, identities, preparation/search scope, RED/GREEN, accounting,
  mutants, pending/final layered evidence and original errors as persisted.
- [refactor-replays.json](refactor-replays.json): v2/v3 exact persisted input,
  output, readback, spec, handoff, review and execution records; v1 capture is
  included in the trial archive's original preparation/capture files.
- [refactor-judgments.json](refactor-judgments.json): v2/v3 actual judgment
  packets, rubric/domain material, labels, results and available reducer records.
- Existing baseline, corrected evaluation, v2 failure and v3 bounded negative
  dogfood records remain alongside these files. No executable helper was added.

Archive records retain original UTF-8 file text, byte length and digest for
reconstruction. The canonical external baseline manifest was neither copied,
aliased, recomputed nor replaced; its original path and externally supplied
digest remain recorded. This is terminal evaluation evidence, not a completed
Build, acceptance report, attestation or publication authorization.
