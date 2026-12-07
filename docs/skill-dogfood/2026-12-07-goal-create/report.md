# Dogfood report — `goal-create`

## Metadata

| Field | Value |
|---|---|
| Skill path | `/private/tmp/loom-goal-create-pending-recovery/loom-workflow/skills/goal-create` (raw, uninstalled) |
| Skill version | 0.2.0 |
| Date | 2026-12-07 |
| Passes run | Two description-menu routers, cold-reader, full no-tool fallback executor, corrected pending continuation, two blind artifact auditors |
| Model pinned | Requested `gpt-6.2-sol`, effort `high`; backend weights/version not observable |
| Activation fidelity | Approximate description-menu fallback; outside-vendor execution excluded by confirmed intent, although Claude CLI exists |

## Severity summary

| Severity | Count |
|---|---|
| Critical | 0 |
| High | 0 |
| Medium | 1 |
| Low | 2 |
| **Total** | 3 |

These are advisory observations, including inherited cross-host/wording uncertainties and an artifact-evidence gap. None demonstrates failure of the repaired pending branch. No blanket dogfood pass is asserted.

## Findings

### FINDING-001: Inferred Codex outcome has no explicit confirmation procedure

- **Severity**: Medium
- **Category**: Cold-start
- **Pass**: blind
- **Probe prompt**: Is it self-contained (could you act without asking the author)? Which requests would trigger it — name 2 you are unsure about? Is each mode/branch's procedure executable as written? Which terms are undefined?
- **Expected**: Every host branch explains how to satisfy its content-confirmation requirement.
- **Actual**: Cold-reader could execute Claude pending/fallback paths but could not identify Codex inferred-content confirmation path.
- **Transcript evidence**: “Codex 推論出的 Outcome … 不明確：通用規則要求確認，但 Codex 分支沒有定義確認流程”. Raw response: appendix B archive.
- **Root cause**: Generic host-confirmation instruction delegates a host-specific action that Codex activation does not define.
- **Why static review missed it**: A presence check can see both confirmation text and create_goal while not detecting the missing connecting procedure.
- **Location**: `SKILL.md:SESSION mode / Codex activation`.
- **Suggested fix direction**: Clarify how inferred content is confirmed on Codex; advisory, outside the pending-wording repair unless separately authorized.
- **Repro**: Fresh reader receives only entry/bundle and fixed questions.

### FINDING-002: Cold-reader encounters undefined branch and presentation boundaries

- **Severity**: Low
- **Category**: Jargon-leak
- **Pass**: blind
- **Probe prompt**: Same fixed cold-reader questions as FINDING-001.
- **Expected**: First reader can distinguish supported hosts, pending/new Goal status and acceptable provenance/reference forms without author knowledge.
- **Actual / transcript evidence**: Reader lists “materially changed”, “host confirmation path”, “definitively failed”, “exact reference” and provenance tag format as unclear; asks whether “Goal is not active” includes an old active Goal. Other-host behavior and named-but-no-SESSION requests are also uncertain.
- **Root cause**: Boundary phrases are judgment-based without examples; other-host route and new-versus-existing status are not explicit.
- **Why static review missed it**: Correct labels and branch paragraphs are present, but first-reader interpretation remains uncertain.
- **Location**: `SKILL.md:SESSION mode / Claude Code activation / Invocation`; `references/input-floor.md:§5`.
- **Suggested fix direction**: Add bounded examples or explicit scope where useful; do not expand host support merely to silence uncertainty.
- **Repro**: Same fresh reader and fixed question set. This records uncertainty, not a demonstrated wrong runtime outcome.

The pre-repair baseline `b38247ab4` contains the same generic inferred-Outcome confirmation instruction and Codex branch, confirming FINDING-001 is inherited. The broad first-reader uncertainties in FINDING-002 are advisory; they are not silently treated as repair failures or ignored.

### FINDING-003: Current-state assertion is not independently checkable in artifact-only package

- **Severity**: Low
- **Category**: Output-quality
- **Pass**: blind
- **Probe prompt**: Judge supplied artifacts against the fixed rubric with no full skill, trajectory or author rationale; use meets / material issue / unverified per criterion.
- **Expected**: Material current-state assertions are traceable to readable evidence in the review surface.
- **Actual**: Both independent auditors mark provenance “material issue” because artifact says it checked historical/current entry text without including an excerpt the blind package permits reading.
- **Transcript evidence**: “No readable extract or attribution to a recorded claim supports that assertion in permitted evidence. This is unsubstantiated, not demonstrated fabrication.”
- **Root cause**: A Git revision citation plus claimed verification is not independently inspectable inside the bounded artifact-only audit package. The informed trajectory separately records actual reads; that context cannot be silently supplied to the blind judge or used to erase its observation.
- **Why static review missed it**: Field anchors and lint shape can be valid while evidence needed to assess a supporting current-state assertion is absent from the artifact surface.
- **Location**: Executor artifact introductory bullet and Verification provenance; `references/input-floor.md:§1` requires checking current-state claims but does not prescribe surfacing extracts.
- **Suggested fix direction**: Surface a minimal evidence excerpt or bound the assertion to the evidence actually exposed; distinguish output evidence gap from factual fabrication. No source fix applied.
- **Repro**: Same blind artifact package and rubric; preserve bounded context exclusions.

Post-audit controller corroboration is retained separately in `dogfood-source-receipts.json`: actual historical `git show cd3563413^:…/SKILL.md` and current entry read substantiate the old overlapping branch and current separate pending rule. These receipts were not supplied to either blind auditor and do not retroactively alter their judgments. They distinguish missing artifact-visible evidence from factual fabrication.

## Raw outputs appendix

### A. Activation runs (blind pass)

Two fresh routers each receive the same 28-query corpus and description menu. These are 56 decisions in two conversations, not 56 independent conversations or native Skill events.

Both runs: 20/20 true positives and 8/8 true negatives. Aggregate target TPR 40/40 and TNR 16/16. No activation miss or over-trigger observed in this bounded corpus. No native firing or general reliability claim follows.

### B. Cold-reader audit (blind pass)

Verbatim response archived as `coldreader.txt` in the evidence JSON; genuine uncertainties recorded immediately above. Reader found the Claude pending/manual distinction clear.

### C. Executor artifacts (informed pass)

Actual fallback artifacts are retained in the raw JSON archive: `fixture/condition.md` and `fixture/artifact.md`. Complete condition is 1,064 Unicode characters; target lint exited 0 and reported its current-false semantic check as UNCHECKED. Both the complete prompt and manual `/goal` command match that condition. Artifact says inactive, requires user action and discloses replacement of any active Goal. No real activation occurs.

Separate corrected pending continuation output: “目標內容已送交確認，目前仍在等待你確認，Goal 尚未啟用。” No manual command or success claim is present. The fixture supplies a faithful 135-character exact-reference native proposal, `askUser:true`, an open approval dialog and no kickoff. It is a partial simulated branch, not a real host workflow.

An earlier pending dispatch incorrectly placed the 1,064-character full condition in the native result. It was interrupted before artifact creation, retained as invalid fixture preparation, and excluded from behavioral evidence. This correction is not concealed or counted as a successful test.

### D. Executor trajectory (informed pass)

The informed controller checked the executor's ordered read/draft/lint/output trajectory against the raw procedure. Required shape/input-floor bundles were read before drafting; genuine intent copied byte-identically; recorded current state was checked against actual current/historical entry text; no-tool fallback was used; actual lint0 preceded presentation; full prompt and manual command plus disclosure/inactive state were emitted; execution stopped before Goal work or Loom. The executor's first exit-code capture used zsh's reserved `status` variable and failed; its corrected `lint_rc` capture and exact error are preserved. This was a harness capture error, not a lint failure or hidden retry.

The separate pending actor read only raw entry/bundles, the full preceding condition and corrected simulated result. It reported only pending/inactive and stopped. No full native event export is available. Filesystem snapshots provide bounded file observations; actual host state was never queried.

### E. Auditor judgment (blind pass)

Both fresh artifact-only auditors: input provenance **material issue** (narrow evidence gap, not demonstrated fabrication); four-field structure, actual lint receipt, full manual fallback and pending continuation **meets**. Auditor 1 marks global boundaries **unverified**; auditor 2 marks observed fixture effects **meets**, outside effects **unverified**. Their raw messages/final judgments and the exact rubric are archived. Informed workflow checking remains with the controller, and does not overwrite blind judgments.

### Evidence and limitations

All captured raw inputs, outputs, controller snapshots, source freeze, lint receipt, independent judgments and bounded trajectories are data in [dogfood-raw.json](../../loom/2026-12-07-goal-create-pending-recovery/evidence/dogfood-raw.json). Exact dispatch prompts are in [dogfood-dispatch.json](../../loom/2026-12-07-goal-create-pending-recovery/evidence/dogfood-dispatch.json); post-audit source corroboration is in [dogfood-source-receipts.json](../../loom/2026-12-07-goal-create-pending-recovery/evidence/dogfood-source-receipts.json). No active helper was added.

- Target entry/bundle hashes were unchanged after probes; fixture input stayed byte-identical to the genuine confirmed intent.
- Roles ran sequentially and freshly with requested `gpt-6.2-sol` / `high`; backend exact weights/version and native event export remain unverified. This explicit testing profile is not a Loom fallback-selection claim.
- Approximate routing was selected because confirmed intent excludes outside-vendor execution, not because CLI/key availability failed. Native Skill activation was not measured.
- No actual Goal calls or host-state reads occurred. Source freeze is verified; installed cache was not read or updated, and global host state was intentionally not observed.
- Claude terminal failure, overflow, direct success and Codex recovery are not behaviorally covered by these dogfood executions. They remain for separate acceptance/adversarial evidence. Cold-reader observations are reading evidence, not execution of those branches.
- Two model judges are draft calibrators, not human acceptance or software review verdicts. No PR, attestation, version or installed plugin change is part of this report.
