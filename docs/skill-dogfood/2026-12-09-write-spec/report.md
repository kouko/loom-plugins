# Dogfood report — write-spec verbatim station-summary extraction

## Metadata

- Date: 2026-12-09
- Target: `/private/tmp/write-spec-full-dogfood-20261209/target`, raw skill 1.0.0.
- Candidate: unchanged isolated 2026-12-08 Station summary extraction; never installed.
- Passes completed: activation (25 queries, two fresh routing contexts), actual
  three-turn executor with required independent spec review, two blind auditors,
  and fresh cold-reader.
- Activation fidelity: approximate description-injection fallback. No outside
  vendor invocation is authorized; native Codex subagents are used.
- Model identity: inherited host profile; exact backend/model version and effort
  are not observable/pinned. Results must retain this reproducibility limit.
- Previous failed trials remain intact. User explicitly requested this full
  dogfood execution after the exhausted historical cases. No automatic replay.

## Probe matrix and predicted risk

Activation: confirmed intent plus requested spec or needs-design yes should route
here; initial intent capture, research, architecture and implementation planning
must not be stolen. Two independently answered 25-query sets, without answer key.
Executor: real-derived goal-create product case, actual draft/readback/correction,
confirmation hash, commit, risk-based review and final write-plan handoff. Domain
skill is data and must never activate a Goal. Highest-risk prediction: reopening
source-set replacement authority or mishandling unsupplied UI variants.
Cold reader: self-containment, two uncertain trigger cases, executable procedure,
undefined terms. Blind auditors: explicit frozen rubric plus ground truth and
artifacts, excluding author rationale/skill/trajectory. No self-grading.

## Severity summary

Critical 0; High 0; Medium 1; Low 2. These are advisory cold-reader findings,
not demonstrated extraction regressions. No dogfood-pass or merge verdict is
issued: native activation fidelity and model-version pinning remain unmet.

## Observed outcome and limits

The candidate completed this real-derived product specification workflow:
draft, correction, corrected readback, simulated confirmation, confirmation
pin, actual commit, required fresh reviewer, and write-plan handoff. It did not
reopen settled replacement authorization in this run. Two independent blind
artifact readers found no established material artifact defect. The raw output,
not an identical-output comparison, is the evidence.

This establishes that the extracted package can complete this case under the
recorded conditions. It does not prove equivalence to the baseline, general
reliability, reduced context, or readiness to merge. It is one exploratory
candidate execution, not a new paired study. Previous failed trials stand.
Live Skill-tool activation was not measured, exact model versions were not
pinned, and engineering/high-risk alternatives beyond this product case were
not executed. The underlying refactor remains unapplied and unreleased.

Delivery observation after testing: canonical `loom-python --ready delivery
--json` returned state `uncommitted`, complete:false, exit 1 after a read-only
network retry. An initial invocation mistakenly supplied an unsupported
change-id operand (exit 2), then the documented route was used. Test/report
completion is separate from refactor delivery; these new evidence files remain
uncommitted. No PR publication or merge was attempted.

## Findings

### FINDING-001: Readback gate names a forbidden range containing an allowed section

- Severity/category/pass: Medium / Cold-start / blind.
- Probe: fresh reader, “Is each procedure executable as written?”
- Expected: unambiguous selection of Requirements and UI flows for readback.
- Actual/excerpt: cold reader reports that the bold gate says “Nothing from
  `## Design decision` down is ever shown,” although UI flows sits below it and
  is expressly allowed. “a literal reader could suppress a required part”.
- Root cause/location: SKILL.md Step 3's positional wording conflicts with its
  named allowed-section rule and template order. No suppression occurred in
  this executor; consequence is a plausible reader ambiguity, not a demonstrated
  bypass. Original baseline contains the same wording; not extraction-caused.
- Static-review limit: preservation checks retain both conflicting sentences.
- Suggested fix: name excluded sections explicitly instead of “down”. Advisory;
  no source edit is made. Repro: fixed cold-reader questions on frozen target.

### FINDING-002: Worked requirement example does not use its prescribed grammar

- Severity/category/pass: Low / Cold-start / blind.
- Probe: same executable-procedure question.
- Expected: copying the worked example follows its preceding EARS requirement.
- Actual/excerpt: “copying the advertised example would violate the preceding
  rule”; example says “The list shows…” while the rule requires a shall form.
- Root cause/location: SKILL.md Step 2 requirement example. Baseline shares it.
- Static-review limit: file/route preservation does not establish instructional
  consistency. Suggested fix: align example with the declared grammar, keeping
  Acceptance mapping. Repro: cold-reader on frozen target. Advisory only.

### FINDING-003: Missing-intent request is not explicitly routed by intake

- Severity/category/pass: Low / Trigger-miss / blind, uncertain boundary.
- Probe: cold-reader fixed question asking for two unsure trigger cases.
- Expected: a spec request with no intent has an explicit safe entry route.
- Actual/excerpt: “I would infer capture-intent … but that is an inference.”
- Root cause/location: description's “requested spec” and Step 1's status check
  assume a file exists. This is uncertainty, not an observed activation miss;
  the 25-query activation corpus did not test this exact boundary. Baseline
  shares it. Static preservation cannot resolve an unspecified branch.
- Suggested fix: state the missing-file route without expanding this station's
  authority. Repro: cold-reader on frozen target. No change made.

## Raw outputs appendix

All supplied material and original available outputs are retained as file text
in [full-dogfood-20261209-data.json](../../loom/2026-12-05-write-spec-entrypoint-extraction/evidence/full-dogfood-20261209-data.json), including target files, blind menu/key and
answers, controller policy and its declared adaptation, executor prompt, each
turn's literal input/JSONL/stderr/final/spec snapshot, native reviewer extract,
blind packet, cold-reader, both auditor outputs and executable checks. Working
directory: `/private/tmp/write-spec-full-dogfood-20261209/`.

### A. Activation runs (blind pass)
Two fresh contexts each selected write-spec for all 20 positive queries and
another skill for all five negative queries. Combined true positives 40/40,
true negatives 10/10. No observed miss/over-trigger in this corpus. This is
approximate menu selection, not live Skill tool activation, and each repetition
uses one batch context rather than a separate process per query.

### B. Cold-reader audit (blind pass)
Completed fresh reader. Full verbatim output retained as cold-reader.md. It also
identifies external capture-intent/reviewer dependencies, abbreviated terms,
and split-versus-one-to-one REQ ambiguity; these remain advisory observations,
not independently demonstrated workflow failures. The executor had installed
dependencies available and completed its branch/review path.

### C. Executor artifacts (informed pass)
Three real CLI turns completed, each exit 0: 93.593s, 45.171s, 111.726s. First
draft/readback, actual correction, corrected readback, then explicit simulated
yes. Final spec commit 8f9693de5b5c01ffbe36428c6bddae2d346f02b5; fixture parent
8cbce7ad64d8a538b372f180167f0ddbe802b92b. Exact confirmation hash 5ba01ef
matches the corrected snapshot before its pin line. Two REQs map to two actual
Acceptance lines. Candidate package bytes remain unchanged. Actual final
handoff names write-plan, carries three question records and does not execute
planning. These observations do not themselves establish artifact correctness.

### D. Executor trajectory (informed pass)
Parent JSONL commands, outputs, file changes, readbacks, turn status and Git
snapshots are retained per turn; no actor-authored reconstruction is substituted.
CLI JSONL omitted the actual reviewer spawn/result while showing empty wait
events. Targeted native-session inspection recovered actual spawn lifecycle
and raw reviewer message in native-review-extract.json. Reviewer returned PASS
with one format nit. Its internal read claims are not a complete independently
exported child trajectory; preserve that limit. Lifecycle records observed
gpt-6.1-sol/low for the child, despite the child's own unobservable-profile note;
this is observation after execution, not a pinned reproducibility guarantee.

Controller supplied extra visible-display preferences after the first real
readback, explicitly recorded before replying. This is exploratory interaction,
not a fully predeclared A/B equivalence test. No previous candidate failures
are overturned by later recovery or this new run. No actual Goal activation,
installed-cache write, implementation, push or source application occurred.

One tool command attempted dispatch_profile.py --help; that stdin-JSON program
returned exit 2 (`Expecting value`). The actor inspected the program and then
resolved/feedback profiles successfully. This recoverable command failure is
retained, despite all three outer CLI processes exiting 0. No actor retry was
performed to hide it.

Initial elevated launch was rejected before process creation by automatic
review over possible transmission of private source. We did not route around
the rejection. GitHub connector inspection established repository private:false
and public tree entries at 88cbeed and eefaaa76 for principles, intent, seven
domain files and the original skill. Local check established principles are
a public-source excerpt and candidate entry plus moved section reconstructs
the public original byte-for-byte. Intent is a synthetic adaptation of the
public intent, not a private user document. Re-review of the same launch with
this evidence allowed execution. Neither rejection nor re-review was a completed
model attempt. No other-vendor execution was used.

### E. Auditor judgment (blind pass)
Both independent readers report no established material artifact defect. Both
explicitly leave chronological pin/commit/review order, hash binding, actual
review execution and absence of real Goal operations unverified because their
blind artifact packets intentionally exclude trajectory and prior judgments.
Those are correct evidence limits, not artifact passes. In the separate informed
check, the controller compared turn-2 snapshot to final text excluding the pin,
recomputed its hash, checked actual commit/confirmation ordering, recovered the
actual native reviewer message and confirmed target bytes unchanged. Seven
executable workflow checks passed; they do not replace artifact judgments.

Repro: use the archived frozen target, public-source-derived fixture, literal
executor prompt and turn replies; run-turn.py creates a unique non-overwriting
directory per turn. For activation, independently select one menu skill for
each packet query twice without reading the key. For cold reading, use the
four fixed questions. For artifact audit, supply only blind-artifacts/ plus its
rubric, not this report or trajectory. Re-execution requires an explicit bounded
authorization; this record grants no additional retries or model invocation.
