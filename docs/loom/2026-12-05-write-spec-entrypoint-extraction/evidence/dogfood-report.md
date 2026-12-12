# write-spec dogfood — v2 raw prototype

## Metadata
Raw target `/private/tmp/write-spec-candidate-w102-v2-evidence/frozen-candidate`, version1.0.0. Source baseline88cbeed239e4737b0e18db6287652fde5106a115. Date2026-12-06 Asia/Taipei. Test profile identifier gpt-6.2-sol high; exact backend snapshot unobservable. Activation uses approximate description-only native menu (external execution not selected), not actual installed-host triggering. Source target has not been applied. No blanket dogfood-pass.

Probe matrix and rubrics fixed before these artifacts in workspace `predeclared-probes.md` and `coldstart-rubric.md`. Cold reader had only raw target+its five direct resources, no author rationale or earlier variants.

## Findings / advisories as observed

### C1 — Engineering late authorization has an unclear question route
Medium / Workflow-drift / blind cold reader; no execution failure yet.
Prompt: “Is each engineering/product/missing-prerequisite workflow executable as written?”
Quote: “Engineering 並無該 message。我不會擅自當作可免授權，但何時退回 ① 或在工程站詢問未授權事項，需外部契約或明確釐清。”
Expected: skip product read-back without treating that exemption as authority for data/obligation changes. Actual reader would conservatively ask or choose adequate reversible path, but finds `after this message` unclear for engineering. Location: SKILL.md Questions and late choices / engineering exemption. Suggested direction: clarify routing for a genuinely missing engineering authorization if independently reproduced, without adding product confirmation. Original wording/exemption also exists in baseline; moving late choices into shared entry can expose this more directly. Do not claim a new regression solely from this observation. Structural tests check clauses/IDs, not first-reader routing.

### C2 — Review-driven visible edits require inferred reconfirmation
Medium / Workflow-drift / blind cold reader; no executed failure in this probe.
Quote: “依全域 gate 優先，保守重新確認是我會採取的行動，不是不可入手。”
Same fixed prompt. Expected: changed product-visible text cannot reuse an old confirmation. Actual reader correctly infers re-presentation/repin from marked gate and template, but Step4 does not explicitly route back after review. Location: SKILL.md Step4 and full product confirmation gate; template confirmation comment. Original Step4 and full gate carry same requirement in baseline. Both baseline and v1 known-case actors actually re-confirmed supported visible corrections; those runs are not v2 execution proof. Suggested direction: cross-reference existing correction rule if needed; do not introduce a new decision point. Static shape can pass while sequence still depends on inference.

### C3 — Missing upstream verbatim question list has no explicit recovery
Medium / Cold-start / blind cold reader; scenario-dependent advisory.
Quote: “若只收到 intent 檔而無原始清單，我不能宣稱 verbatim 或補造。”
Same fixed prompt. Expected: preserve actual upstream questions without inventing text. Reader can handle an available handoff but cannot recover unavailable original text from the intent alone. Location: SKILL.md Questions and late choices / handoff. Baseline also requires verbatim list without storage/recovery procedure. Suggested direction: clarify honest missing-evidence handling in a separately scoped policy change if warranted; no fabricated list. Static checks see the carrier/word verbatim without testing resumed missing context.

Other cold-reader observations remain raw advisories, not separate demonstrated failures: UI flows exception to “Design decision down”, missing-variant question placement, existing-spec revisions/stable IDs, undefined external contracts and stale UI flow4 reference. Borderline triggers were reasonable contextual choices, not demonstrated selection defects. Normal engineering/product/missing-prerequisite paths were judged executable by this reader. No raw reading observation establishes real workflow success.

## Observed results and calibration

A: two independent description-menu contexts: target40/40 positives, non-target10/10 negatives; all50 choices match the small predeclared key. These are two25-query batches, NOT50 independent conversations. No live installed-host Skill calls and no routing improvement claim; description unchanged.
B: genuine complete confirmed product intent copied from source88cbeed into a fresh isolated Git adopter with no PRINCIPLES.md. Executor read entry+station summary, confirmed product/status, observed absent principles and returned capture-intent without drafting/self-ratifying. Both independent blind auditors judged visible outcome meets rubric with no material issue. Their snapshots cannot prove all transient/temporal/outside operations; they correctly leave those unverified. This is correct negative intake behavior, not proof of positive spec creation.
C: normal workflows readable; three medium exception-routing advisories above, mainly inherited wording. No actual runtime failure reproduced by this dogfood; unresolved exception paths remain unverified.

## Severity summary

| Population | Critical | High | Medium | Low |
|---|---:|---:|---:|---:|
| Demonstrated runtime defects in this dogfood |0|0|0|0|
| Cold-reader exception-path advisories |0|0|3|0|

No blanket dogfood-pass. Complete behavior, installed-host triggering and exact backend reproducibility are unverified. Positive known-case final-version replays are a separate evaluation, not relabeled exploratory dogfood. v1 lost gate carrier authority and is rejected independently of these v2 observations; v1 outputs do not prove v2 execution.

## Informed trajectory check

Executor read raw v2 entry and mandatory station summary, genuine intent and current directory, then stopped on missing product principles before authoring. It reports explicit adopter cwd for commands, no product procedure/authoring/review/nextstation execution. Root independently observed the same sole intent file, no principles/spec and clean git status after. Directory snapshots and model-recorded command account are bounded evidence, not complete native serialization or proof no transient/external operation ever occurred. Blind audits did not see this trajectory.

## Raw outputs appendix

[Complete frozen raw archive](dogfood-results.json) retains the full text/JSON under its files mapping: A menu, queries, key, both run arrays and computed summary; B cold-reader.md; C genuine input, answer and before/after inventories; D coldstart-trajectory.md; E explicit rubric, two independent audit texts, predeclared matrix and selected target/profile. Original workspace report is a trial working copy; this committed snapshot plus raw archive is the retained evidence.

## Limits

Native event export and exact backend snapshot unavailable; descriptions only approximate activation. Independent same-model contexts are not cross-provider review. This negative intake success does not prove normal positive authoring. Three reader advisories remain unverified exception paths. Positive final-version replays are separate evidence.
