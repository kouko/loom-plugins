# Keep pending Goal confirmation outside failure recovery
intent: 2026-12-07-goal-create-pending-recovery@8c32582a
charter: 1.1

## Current State Evidence
- Forward: `loom-workflow/skills/goal-create/SKILL.md`, Claude Code activation submits proposals or reports pending content confirmation.
- Reverse: `loom-workflow/skills/goal-create/README.md`, Claude activation summary repeats the broad non-success fallback wording.
- Error: `loom-workflow/skills/goal-create/SKILL.md`, lines 93–104 distinguish pending but leave non-success recovery unqualified.
- Data: `loom-workflow/skills/goal-create/references/goal-shape.md`, the complete condition differs from the bounded native proposal.
- Boundary: `loom-workflow/tests/goal-create/test_skill_md.py`, activation checks currently assert registered gate presence, not pending/failure classification.

## Task DAG
### Wave 1 — Clarify and deliver the existing boundary

**W1-01 Restrict Claude fallback to absent tools or terminal failure** after: none acceptance: 1, 2, 3, 4
- Files: loom-workflow/skills/goal-create/SKILL.md, loom-workflow/skills/goal-create/README*.md, loom-workflow/tests/goal-create/test_skill_md.py, docs/loom/2026-12-07-goal-create-pending-recovery/evidence/
- Test: A1 positive: pending-native-path; negative: pending-manual-fallback. A2 positive: complete-failure-fallback; boundary: faithful-overflow. A3 positive: confirmed-success; negative: codex-recovery-mix. A4 positive: isolated-host-fixtures; negative: real-goal-side-effects.
- Risk: agent-decided — defect class: pending included in broad non-success recovery; search all goal-create runtime/guides and touched tests. Preserve every existing case. Add at most one affirmative contract guard with real RED/GREEN and landed mutants; no parser or activation mechanism.

**W1-02 Synchronize the loom-workflow patch release** after: W1-01 acceptance: 4
- Files: loom-workflow/.claude-plugin/plugin.json, loom-workflow/.codex-plugin/plugin.json, loom-workflow/plugin.json, loom-workflow/package.json, loom-workflow/CHANGELOG.md, loom-workflow/README*.md, README.md, loom-workflow/tests/scripts/test_release_metadata.py
- Test: A4 positive: synchronized-release; negative: stale-version.
- Risk: agent-decided — use next available patch for a non-station wording fix, currently 5.32.1. Edit Claude SSOT, regenerate exports, add dated CHANGELOG entry, update displayed versions and existing pin. Complete before review attestation; preserve other plugin metadata.

### Wave 2 — Retain review corrections on current trunk

**W2-01 Align explanatory text with corrected evidence** after: W1-02 acceptance: 4
- Files: loom-workflow/tests/goal-create/test_skill_md.py, docs/loom/2026-12-07-goal-create-pending-recovery/evidence/acceptance-test-evidence.md
- Test: Run the existing goal-create contract and release metadata tests. Verify executable test AST is unchanged by the docstring edits, pending fixture references agree, and the invalid overflow attempt remains present with an adjacent withdrawn label and unchanged partly verdict.
- Risk: agent-decided — stale explanatory text: whole-file search covered all 26 touched files. Instances: two test docstrings, the withdrawn overflow claim and kickoff proposal identifier. Preserve assertions, execution, history and partly status.

**W2-02 Resolve current trunk release conflicts** after: W2-01 acceptance: 4
- Files: README.md, loom-workflow/.claude-plugin/plugin.json, loom-workflow/.codex-plugin/plugin.json, loom-workflow/plugin.json, loom-workflow/package.json, loom-workflow/CHANGELOG.md, loom-workflow/README*.md, loom-workflow/tests/scripts/test_release_metadata.py
- Test: Run existing release metadata tests against synchronized 5.33.1 artifacts; preserve all incoming trunk changes and verify no unresolved merge markers remain.
- Risk: agent-decided — release metadata drift: sync-trunk reports ten conflicts against origin/main eefaaa76d0dab49062be022394e16db4ddab8368 (workflow 5.33.0). Preserve trunk content; regenerate 5.33.1 from the Claude SSOT. No runtime change.

## Simplicity check
- none found

## Questions asked
① — consequence — 確認依此範圍修復嗎？

## Risks
1. user-decided — 「好」 and 「ok 修正看看吧」 confirm the restated bounded repair and automatic non-forced Ready PR after passing checks; merge remains separate. No outside-vendor execution, actual Goal operation or installed-cache update is authorized.
2. agent-decided — no new state or API field. Classify mock outcomes from explicit host observations; published proposal output has condition/askUser fields, not an invented success flag. Preserve pending, direct success, terminal failure, absence and faithful-overflow paths.
3. agent-decided — isolate this branch from the held write-spec experiment. No extraction, benchmark retuning, reviewer-policy change or domain-specific answer injection. Earlier research remains at commit 38b91645a on the original branch; this fix uses current source and public pinned SDK facts.
4. agent-decided — existing 21 goal-create tests cover structural/lint contracts. A new guard detects the distinct missing pending exclusion; affirmative and negated examples protect its polarity. Independent adversary/acceptance probes judge actual next actions under simulated host results, not identical prose.
5. agent-decided — package-tests uses the committed full Loom-family runner at Build end and finalize-review. No steps skipped. No ARCHITECTURE.md exists; internal skill guidance has no uncovered product surface, so no new spec or product confirmation is required.
6. user-decided — the user explicitly requested dogfood during implementation. Add fresh description-only routing, raw-skill cold reading and isolated execution with two blind artifact audits; use simulated host results only. Retain failures and mark approximate triggering and unverified backend/native telemetry.
7. user-decided — `go` on 2026-12-08 approves correcting test explanations and acceptance evidence, then updating this PR. Codex confirmation and the failure boundary remain unchanged. No merge or further outside execution; prior Claude review remains separately attributed.
