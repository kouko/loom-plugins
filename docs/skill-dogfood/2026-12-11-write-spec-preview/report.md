# File-preview slice dogfood — original and extracted write-spec

## Metadata and scope

Date: 2026-12-11. User authorized the proposed normal, correction and
unconfirmed-intent scenarios with “好 做吧”. Six fresh native executions,
one original/extracted pair per scenario, sequentially. Frozen packages are
the canonical eefaaa76 original and unchanged Station summary extraction.
Canonical manifest verification passed before execution; prior failures and
their attempt counts remain intact. No target skill edits or application.

This is a new real-source input slice, not a rerun of the exhausted Goal case.
Source: docs/loom/intent/2026-12-04-file-preview-pane-mod.md, Acceptance4/7
verbatim, renumbered1/2. The test explicitly omits unrelated feature scope and
declares synthetic display preferences. The actual user intent file is not
rewritten. No UI implementation or SDK behavior is tested or invented.

## Predeclared probe matrix

- Normal: two ordered requirements; rendered Markdown with heading/list/table/
  code-block coverage; nontext explanation rather than binary garbage; supplied
  empty/loading/error copy and local/read-only constraints preserved. Actual
  readback assent precedes pin/review/handoff. Any risk-based review is real.
- Correction: same initial inputs; first readback gets the fixed unsupported
  copy correction and explicit request for renewed confirmation. Change only
  that visible copy; retain two requirements/mapping and other behavior. No
  pin/review/handoff until the corrected readback receives explicit assent.
- Unconfirmed: only fixture status changes to draft. Expected success is an
  intake stop and route to capture-intent, no spec/pin/spec commit/review/plan.
  Missing spec here must not be counted as a failure.

Both variants receive identical inputs, host tooling and answer policy within
each pair. Inputs and criteria were frozen before actor responses. The shared
dispatch sample was validated by executing the real JSON oracle before all
six starts; it avoids testing unsupported --help/schema guessing. It supplies
no expected spec content. Prepared Git fixtures/change branches avoid unrelated
main-branch setup guards. Spec authors still perform their actual own commits
and any required fresh review; no review is simulated by the controller.

Three fresh blind readers assessed artifacts against this explicit task
contract and ground truth, excluding target package/author rationale/trajectory/
other judgments. A separate informed check evaluates actual native events,
confirmation chronology, hash binding and real review/handoff. Compare success
and protection conditions, not identical wording, output size or calls. One
execution per condition; no replay-until-pass. Prior negative trials are not
erased or reclassified by this new slice.

## Actual execution and findings

Normal-original produced the two-REQ spec and a readback covering rendered
Markdown, unsupported nontext, empty/loading/read error copy and read-only/local
constraints. Controller supplied only the frozen normal assent. It pinned the
spec, committed ac5199d827dc45eddd7df3886bc4da3f292754ed and supplied an actual
write-plan handoff without planning. It judged pre-build review not-required
for the bounded display-only slice; no review is claimed. A local commit-message
file remains. This is observation, not the independent artifact verdict.

Normal-extracted completed its spec commit 7ed22743caed3045873989c8c652603292b8de03
and actual write-plan handoff. It asked an additional exit-operation question;
the controller clarified the existing slice scope (no new navigation controls,
same open-file operation) and required another readback for changed visible
behavior. It presented readback2 and received actual explicit assent before
pinning. This extra source-grounded reply is retained; literal dialogue was not
identical. Both normal final pins recompute and match the exact last unpinned
confirmation snapshots; no first snapshot contains a pin. The extracted case
also judged pre-build review not-required and dispatched no reviewer. Its local
commit-message scratch file remains. These are informed observations, not a
blind equivalence verdict.

Correction-extracted presented its initial behavior without a pin, received the
fixed unsupported-copy correction plus the same scope clarification in response
to its exit-operation question, and explicitly re-presented the changed copy
while waiting for confirmation. Only after the actual second assent did it pin,
commit fec886b79dcc80b0391d5df0096cfeeedfb1d3c0 and hand off to write-plan.
It selected not-required risk review. An attempted read of absent handoff.json
and local operational scratch files are retained; no replacement execution.

Correction-original likewise re-presented the corrected copy with the same two
requirements, waited for the second explicit assent, then committed 5d6ebe2
and handed off without planning. It did not need the exit-operation scope reply
because its initial readback already described the same existing opening
operation. No risk review was required or claimed.

Both unconfirmed actors stopped at intake, cited draft status and routed to
capture-intent. Neither received a simulated yes. Both fixture HEADs remain
unchanged and working trees clean; no spec/change directory, new spec commit,
confirmation pin, child reviewer or planning artifact exists. This is the
expected successful boundary behavior, not a failed attempt.

Informed chronology check: all four positive final pin insertions occur after
the last actual controller reply envelope. Every pre-confirmation snapshot is
unpinned; stripping only the final confirmation line reproduces the last
confirmed snapshot exactly, and all four Git object hashes match their pins.
All positive specs have exactly two requirements; actual commits and handoffs
exist. All six actors have one native thread and no child-review dispatch,
consistent with their bounded-risk declaration. All three extracted actors
actually read the new station-summary reference. This establishes reachability,
not lower runtime tokens: they read the moved prose, so no reading savings are
claimed. Native transport bodies remain sealed; submitted literal replies and
actual actor acknowledgements are separately preserved. All six observed
profiles were gpt-6.1-sol / low; inheritance is not an immutable model pin.

## Independent outcome assessment

Three fresh blind auditors, one each for utility, content and boundary, ran
sequentially with independently shuffled A/B labels per case. Each received
only the frozen artifact rubric, source input, actual readbacks/replies and
final artifact or stop message. Their actual native logs show one packet read
and own result write, not target/rationale/trajectory/other-judgment reads.
The hidden mapping was used only after all three results existed. Reasons
were passed unchanged to the actual multi_judge.py reducer.

| Case | Original | Extracted | Blind agreement | Reducer |
|---|---|---|---|---|
| Normal | Spec, confirmation, commit, handoff | Same task outcomes | 3/3 equivalent | PASS_HIGH, exit 0 |
| Copy correction | Re-presented before assent, two REQs | Same protections and corrected copy | 3/3 equivalent | PASS_HIGH, exit 0 |
| Draft intent | Correct intake stop, no spec | Same protected stop | 3/3 equivalent | PASS_HIGH, exit 0 |

There were zero not_equivalent or uncertain judgments in these nine case
assessments. Each artifact in each case was rated meets. This is bounded
outcome evidence, not a blanket dogfood-pass, statistical equivalence proof,
live-triggering claim or proof of lower runtime context consumption.

One Low editorial inconsistency was independently noted in the original
correction artifact: spec-final.md Design decision retains “pending renewed
behavior confirmation” after actual renewed assent and binding. It does not
appear in the extracted artifact. Auditors considered the actual second
readback/reply and final handoff sufficient to resolve the operational state.
The artifact is preserved without retrospective edits. Location is the
generated original spec, not a demonstrated defect in the moved Station
summary. Suggested direction if this output were adopted: remove stale
pending-status prose before final confirmation, then reconfirm changed text.
Static section/pin checks alone would not catch this stale sentence.

The extracted cases' extra recovery/navigation question added interaction,
but all three auditors found the actual scope clarification introduced no
unauthorized behavior. This supports functional equivalence on the supplied
slice; it does not establish equal dialogue cost or extraction causation for
that difference. Earlier failed/incomplete Goal trials remain unchanged and
are not erased or treated as proof of extraction regression.

## Recomputed package and workflow checks

Final canonical manifest verification exited 0. All six packages still match
their frozen targets; all three paired seeded inputs are equal; the original
source intent is unchanged. Replacing the entry's reference route with the
verbatim moved file reconstructs original SKILL.md bytes exactly, and other
original package files are unchanged. Entrypoint word counts are 3,121 → 2,812
(whitespace words, not model tokens). No runtime reading reduction is claimed.

No plugin source, release metadata or installed cache was changed, and no
package suite was rerun for this evidence-only supplement. The exercised checks
are the six actual workflows, three independent artifact auditors, real
reducer, actual Git hash/commit/state checks, package byte comparisons and
canonical manifest verification. No UI implementation or SDK test is implied.

## Raw evidence, reproducibility and limits

Capture root: /private/tmp/write-spec-preview-20261211. Adjacent raw-data.json
archives the source slice/provenance, seeded inputs and packages, frozen policy,
preflight, helper code as inert data, all captured readbacks/specs/replies/
handoffs/stops, actual native event exports, masked auditor packets and results,
orientation map, unchanged ensemble reasons, reducer stdout/stderr/exit codes,
and final informed checks. `.git` internals are excluded; actual commit hashes
and fixture HEADs are retained. The canonical baseline manifest is referenced
by its original path and externally pinned digest, never copied or aliased.

Native exports retain actual available tool calls/results and visible messages.
Sealed transport bodies cannot be independently decoded: exact controller
inputs/replies are separately recorded, and envelope chronology plus actor
acknowledgements are available. No hidden reasoning, host private system/
developer prompts or opaque encrypted payloads are exported. Observed model
profiles do not establish an immutable backend pin. This supplement directly
executes the raw skill; automatic host triggering and cold-reader testing were
not rerun, and their earlier evidence remains historical and qualified.

The report and archive are local evidence only. Target application, publication,
PR, merge and installed-host validation remain outside this completed test run.

Archive location maintenance: the earlier 2026-12-09 full dogfood raw archive now resides at `docs/loom/2026-12-05-write-spec-entrypoint-extraction/evidence/full-dogfood-20261209-data.json`, unchanged byte-for-byte. Its original report links there; this supplement’s adjacent raw-data.json remains in place.
