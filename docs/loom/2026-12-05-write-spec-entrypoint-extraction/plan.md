# Conditional write-spec instructions — plan
intent: 2026-12-05-write-spec-entrypoint-extraction@f84e6a749bb3f0f86b04d589cf47487a2b1ff55f
charter: 1.1

## Current State Evidence
- Forward: `loom-design/skills/write-spec/SKILL.md`, intake leads to spec authoring, product confirmation and conditional review.
- Reverse: `loom-design/skills/capture-intent/SKILL.md`, needs-design selects write-spec; `loom-code/skills/write-plan/SKILL.md` consumes the resulting spec.
- Error: `loom-design/tests/spec/test_write_spec_contract.py`, existing pins protect confirmation, acceptance mapping, consent, branch safety and handoff.
- Data: `loom-design/skills/write-spec/`, five tracked files contain 5,142 whitespace words; entry contains 3,122.
- Boundary: `loom-design/skills/write-spec/references/ui-flows.md`, four variants and confirmation policy must remain available without another plugin's internal files.

## Task DAG
### Wave 1 — Establish and preserve behavior

**W1-01 Freeze package and execute representative baseline** after: none acceptance: 1, 2, 3, 4
- Files: docs/loom/2026-12-05-write-spec-entrypoint-extraction/evidence/
- Test: A1 positive: frozen-account; negative: relocation-credit. A2 positive: engineering-product-spec; boundary: carried-details. A3 positive: confirmation-correction; negative: premature-handoff. A4 positive: isolated-bundle; boundary: evidence-limits.
- Risk: agent-decided — freeze Git-pinned originals and three representative tasks before any candidate edit; retain real-input provenance and raw results. User confirmed task-success criteria, not exact output/tool identity. No installed cache or real project writes.

**W1-02 Consolidate isolated candidate and verify protections** after: W1-01 acceptance: 1, 2, 3, 4
- Files: loom-design/skills/write-spec/, loom-design/tests/spec/test_write_spec_contract.py, loom-design/tests/spec/test_adversarial_write_spec_no_reask_unpinned_sentences.py, docs/loom/2026-12-05-write-spec-entrypoint-extraction/evidence/
- Test: A1 positive: package-account; negative: moved-only. A2 positive: selected-route; boundary: cross-route. A3 positive: confirmation-gates; negative: missing-consent. A4 positive: task-success-dogfood; boundary: standalone-links.
- Risk: agent-decided — terminal rejected rewrite, not resumed. Initial execution plus two completed redispatches exhausted; authority/outcome failures remain in evidence/refactor-result.md. Nothing was applied. The new extraction has a different transformation oracle; prior failure count remains.

**W1-04 Extract only the unchanged station overview in isolation** after: W1-01 acceptance: 1, 2, 3, 4
- Files: loom-design/skills/write-spec/SKILL.md, loom-design/skills/write-spec/references/station-summary.md, loom-design/tests/spec/test_write_spec_contract.py, docs/loom/2026-12-05-write-spec-entrypoint-extraction/evidence/
- Test: A1 positive: entry-shorter; negative: relocation-saving-claim. A2 positive: unchanged-rule-reconstruction; boundary: direct-route. A3 positive: original-gate-bodies; negative: missing-authority. A4 positive: standalone-reference; boundary: unchanged-global-guards.
- Risk: user-decided — allow package growth. Move one unchanged overview section, add only its route; preserve remaining runtime bytes, both test modules' distinct cases and global guard coverage. Entry remains SKILL.md. Keep candidate isolated until outcome gates pass.

**W1-05 Repeat the real product case against both fixed packages** after: W1-04 acceptance: 1, 2, 3, 4
- Files: docs/loom/2026-12-05-write-spec-entrypoint-extraction/evidence/
- Test: A1 positive: declared-read-populations; negative: package-saving-credit. A2 positive: native-and-manual-branches; boundary: faithful-fit. A3 positive: correction-before-pin; negative: premature-review. A4 positive: paired-task-success; boundary: execution-variance.
- Risk: agent-decided — interleave two fresh executions per package, identical input/replies, preserving all outputs. Independent assessment judges task success, not wording/review grades. Separate shared defects, candidate gaps and variation; this bounded sample cannot establish causality. No application here.

**W1-07 Retain the requested current-source verbatim diagnostic** after: W1-05 acceptance: 1, 2, 3, 4
- Files: docs/loom/2026-12-05-write-spec-entrypoint-extraction/evidence/
- Test: A1 positive: current-frozen-account; negative: relocation-saving-credit. A2 positive: paired-artifact-assessment; boundary: unresolved-reply. A3 positive: preserved-authority; negative: reopened-choice. A4 positive: retained-negative-captures; boundary: incomplete-telemetry.
- Risk: user-decided — 2026-12-08 retry keeps original wording and prior bounds. One further product execution per condition, on main eefaaa76; preserve source-domain inputs, incomplete captures and all judgments. No application or publication from this pair.

**W1-06 Validate other routes and decide source application** after: W1-05 acceptance: 1, 2, 3, 4
- Files: loom-design/skills/write-spec/, loom-design/tests/spec/test_write_spec_contract.py, docs/loom/2026-12-05-write-spec-entrypoint-extraction/evidence/
- Test: A1 positive: whole-package-account; negative: unsupported-efficiency. A2 positive: engineering-and-product-spec; boundary: consent-route. A3 positive: correction-and-consent; negative: missing-authority. A4 positive: independent-task-judgments; boundary: standalone-dogfood.
- Risk: agent-decided — require satisfactory product evidence before continuing. Run engineering/high-risk cases, exploratory dogfood and three independent outcome judgments; shared baseline defects excuse no target gaps. Apply exact frozen package only after resource/invariant/outcome checks. No rewriting or domain hints.

**W1-03 Synchronize loom-design release packet** after: W1-06 acceptance: 4
- Files: loom-design/.claude-plugin/plugin.json, loom-design/.codex-plugin/plugin.json, loom-design/plugin.json, loom-design/package.json, loom-design/CHANGELOG.md, loom-design/README*.md, README.md, loom-design/tests/spec/test_capture_intent_contract.py
- Test: A4 positive: synchronized-release; negative: stale-version.
- Risk: agent-decided — use next available minor release for station guidance; edit Claude SSOT, regenerate exports and update CHANGELOG, all displayed versions and existing version pin. Preserve other plugins and historical entries.

**W1-08 Repair integration readers and archive placement** after: W1-03 acceptance: 2, 4
- Files: loom-code/tests/test_simplified_station_text.py, loom-code/tests/test_write_plan_station_text.py, loom-code/ (release manifests only), loom-code/package.json, loom-code/CHANGELOG.md, loom-code/README*.md and README.md, docs/skill-dogfood/*/report.md, docs/loom/2026-12-05-write-spec-entrypoint-extraction/evidence/full-dogfood-20261209-data.json
- Test: A2 positive: routed-summary-rows; negative: missing-mechanical-checks. A4 positive: unchanged-archive-bytes; boundary: recipe-removal-inventory.
- Risk: agent-decided — preserve every assertion and archived byte; move only the conflicting historical archive into the established change-record store. No runtime or checker edits. Patch-release loom-code because its tests change.

## Simplicity check
- none found

## Questions asked
① — consequence — 以上範圍可以嗎？同意後會完成實作、測試與審查，通過後推送並建立待合併 PR；合併另等你確認。

## Risks
1. user-decided — go confirms the restated scope and automatic non-forced publication; merge remains separate. No external-vendor review, real specification writes or installed cache updates are authorized.
2. user-decided — evaluate task success and protection boundaries, not identical wording, output length or tool calls; retain negative results and disclose every carried-over or unverified claim.
3. user-decided — 「繼續下一輪」 on 2026-12-06 accepts preserved wording, possible package growth and repeated product comparison. Override this task's whole-package reduction threshold only; account for every file, give relocation no savings credit, and claim no token/cost/latency improvement.
4. agent-decided — new references must be directly routed, flat and portable. Preserve both registered gate identities and their executable coverage; no cross-plugin internal or development-record runtime citations.
5. agent-decided — baseline and candidate use three tasks: engineering exemption; product read-back with carried details and correction; high-risk product confirmation/consent before review. Add exploratory real-input dogfood beyond these known cases.
6. agent-decided — this is internal guidance, needs-design no, with no carried product behavior details or new irreversible user-data operation. Retain the existing confirmed intent; no additional spec is needed.
7. agent-decided — changed obligation: original-text extraction/source reconstruction replaces compressed rewriting/package reduction. W1-02 retains exhausted retries; W1-04 owns the new transformation oracle. No formal Closing Review began. Prior failures remain diagnostic history, never passing evidence for the new package.
8. agent-decided — W1-05 completed four captures, with mixed/shared outcome deficiencies and reader disagreement (evidence/verbatim-result.md). Historical hold before W1-06: task success remains insufficiently demonstrated; declared reading grew nine words. No extraction-caused regression, source application or package-level passing verdict is claimed.
9. user-decided — 「可以重新試試看原本搬移嗎」 requests the bounded current-source pair, recorded in evidence/verbatim-retry-20261208.md. Each condition retains its third execution; old rewrite failures remain exhausted. Outcome FAIL/UNGRADABLE; no application, further actor retry or added scope.
10. agent-decided — Retain the dated execution and authorization history below; earlier failures remain failures. Current permission covers only the frozen extraction and release, with independent checks still required.

## Execution history and current authorization
10. user-decided — 「做 完整 dogfood」 authorized the 2026-12-09 full candidate trial retained in docs/skill-dogfood/2026-12-09-write-spec/report.md. It reached product confirmation, required review and handoff; two blind artifact audits found no established material defect. Approximate activation, unpinned models, exploratory answer adaptation and previous failures remain explicit. It is not matched equivalence evidence or permission to apply the source.
11. agent-decided — whats-next continued W1-06's engineering axis with the exact original engineering fixture. evidence/engineering-route-20261209.md retains the completed workflow and three-reader PASS_HIGH for that pair, plus an outside-adopter temporary-message deviation. Product paired evidence and existing-data consent remained missing; no release or Closing Review followed.
12. user-decided — 「補吧」 on 2026-12-10 authorizes one matched product pair and one matched existing-data-consent pair, with the same domain/input and frozen answer policy within each pair. Historical attempts and failures are retained, not reset; there is no automatic replay of completed actors. At most five product readbacks and two required spec-review fixes per condition. No real diagram/Goal operations, installed-cache updates or other vendors.
13. agent-decided — the old temporary extraction directory retains files but lost its .git file; preserve it unchanged and continue from ddccc146 in test/2026-12-10-write-spec-validation at /private/tmp/loom-write-spec-validation-20261210. Missing uncommitted prior evidence was copied into this surviving worktree. The canonical baseline manifest/digest remain unchanged and verify successfully against its still-available source repository. Raw source application remains gated by all applicable outcomes; no cold-reader wording repair is included.
14. agent-decided — evidence/matched-product-consent-20261210.md retains four actual native conditions after one pre-execution CLI capacity rejection: consent pair PASS_HIGH (three equivalent), product pair FAIL (three not_equivalent), package reducer UNGRADABLE. Original product stopped before required review after malformed dispatch inputs; extracted product reached handoff but one reader flags concrete missing recovery coverage. Other readers and all raw disagreements remain; no causal extraction regression is claimed. No failed actor is replayed. At that checkpoint W1-06 source application and dependent release were blocked by the nonpassing result; this supplement remains diagnostic evidence only.

15. user-decided — “好 做吧” authorized the separate real-source file-preview slice retained in docs/skill-dogfood/2026-12-11-write-spec-preview/report.md: normal, corrected-copy and draft-intent pairs each received three equivalent judgments and PASS_HIGH (nine assessments total). All three extracted actors read the moved reference. Extra clarification, unpinned model inheritance, sealed transport bodies and single execution per condition remain limitations; no runtime reading savings or blanket equivalence is claimed. Prior Goal failures and counts are unchanged.
16. user-decided — “合併吧” on 2026-12-12 authorizes application, release and eventual merge of the exact frozen Station summary extraction, not redesign or further actor retries. W1-04/W1-06 may now apply /private/tmp/write-spec-full-dogfood-20261209/target only after verifying current source against the canonical original; W1-03 releases the next minor version. Independent Build/Closing Review checks remain distinct from this evidence supplement. No installed-cache updates, real user-data writes or other vendors.

17. agent-decided — Applied the frozen package after source/baseline equality; reconstruction reproduces original entry bytes and every other original package file is unchanged. Existing contract checks now follow the direct reference. Initial focused RED: 3 failed/53 passed; first post-extraction run: 1 failed/58 passed (rule-name reader still assumed inline summary); final three-module focused run: 59 passed. Release packet is 2.31.0. These are implementer checks, not independent acceptance or Closing Review.
18. agent-decided — Parent's first complete package suite failed: 5 failed/3,089 passed in 141 seconds. One cross-station reader still assumed inline summary rows; four recipe-removal checks found historical recipe names in the December 9 raw archive outside the established change-record store. W1-08 addresses both integration classes without altering frozen runtime, historical trial results or retry counts. The adversary's committed program and concern remain unchanged.

19. agent-decided — W1-08 focused observation: the two originally failing modules returned 4 failed/71 passed/1 warning in 107.18 seconds. Edits began while their nested copies were still executing, so this is not an immutable pristine-tree replay and does not replace the parent’s five-failure full-suite record. After the fix those same two modules returned 75 passed in 107.46 seconds; station and release-pin modules separately returned 78 passed. Archive bytes match the original Git blob exactly; frozen runtime, manifest synchronization and plan checks pass. No complete-suite rerun or independent verdict is claimed here.

20. agent-decided — Finalization after Round 1’s two PASS reviews exposed canonical confirmation bookkeeping: intake.intent-version selects the exact subject “docs(loom): intent <change-id> confirmed”, so the later differently titled confirmation was ignored in favor of an older content identity. The user’s existing 2026-12-12 “合併吧” authorization supports the unchanged approved intent; canonical commit f84e6a749bb3f0f86b04d589cf47487a2b1ff55f changes only its status date. Content identity and intent_confirmed_sha remain ff53a112f87bb7284839edf47b4355d089098b99. This header now pins that canonical commit. No new user answer, requirement, Acceptance, Constraint or runtime change is introduced; the review episode and all earlier failure/retry records continue unchanged. Parent owns renewed Build/acceptance checks and same-reviewer Round 2.
