# Put capture-intent's recording and pre-message checks where they run — plan
intent: 2026-12-24-reorder-capture-intent-confirmation@2a9757c61
charter: 1.1

## Current State Evidence
- Forward: `loom-design/skills/capture-intent/SKILL.md` "Step 4" lists the complexity check as message item 5, and puts the altitude pass and the two lists after the message contents.
- Reverse: `loom-design/skills/capture-intent/references/interview.md` opening paragraph sends the agent forward to "the two lists Step 4 describes".
- Error: `loom-design/tests/spec/test_capture_intent_complexity_check.py` and `loom-design/tests/spec/test_capture_intent_contract.py` pin whole complexity-check sentences inside Step 4.
- Data: at 872fd5c98 the entry has 2328 words and `references/interview.md` has 472.
- Boundary: `docs/loom/evidence/mechanisms.yaml` registers gate `capture-intent.no-confirmed-without-restatement`, which now holds the altitude pass, the confirmation rule and the save steps.

## Task DAG

### Wave 1 — guide

**W1-01 Move the three rules to where they run**  after: none  acceptance: 1, 2, 3, 4, 5, 6
- Files: loom-design/skills/capture-intent/SKILL.md, loom-design/skills/capture-intent/references/interview.md, loom-design/tests/spec/test_capture_intent_order.py
- Test: A1 positive: lists-in-step1; negative: lists-absent-step4. A2 positive: checks-before-message; negative: check-after-message. A3 positive: one-stop; negative: unanswered-open. A4 positive: verdict-in-message; negative: bugfix-exempt. A5 positive: handoff-unchanged; boundary: empty-list. A6 positive: rules-kept; boundary: words-2800.
- Risk: agent-decided: moved sentences keep their wording; the complexity check stays inside Step 4, so `test_capture_intent_complexity_check.py` stays unedited; coverage preserved. Moved gate text gets a second block with the same id.

### Wave 2 — release

**W2-01 Release loom-design 2.37.0**  after: W1-01  acceptance: 6
- Files: loom-design/.claude-plugin/plugin.json, loom-design/CHANGELOG.md, loom-design/README*.md, README.md, loom-design/tests/spec/test_capture_intent_contract.py, derived manifests
- Test: A6 positive: test_loom_design_version_2_17_0_consistent; negative: same case fails on a stale pin.
- Risk: agent-decided: minor because station guidance changes; a repository release rule, not proof of Acceptance 6; derived manifests come from `scripts/sync_codex_manifests.py --all`.

## Simplicity check
- One permanent ordering test; A3 and A4 use existing pins, and A5, A6 and unanswered-open are review and acceptance evidence — taken
- Move the two-list block unchanged into the entry's Step 1; interview.md only loses its forward reference — taken
- Reuse the existing version test for both release cases, adding no function — taken

## Questions asked
① — what — 這是你要的嗎？

## Risks
1. A moved rule can lose a condition. Every sentence at 872fd5c98 must map to a surviving sentence; reviewers and acceptance testing check this.
2. Agents may stop recording or skip the checks after the move. Acceptance testing runs old and new text on the same requests; an omission only the new text shows is a failure.
3. The complexity verdict must still reach the one message, so the message contents keep a short pointer to it.
4. user-decided — existing adversarial tests stay unedited. In `test_capture_intent_contract.py` only the version pins change, which the release rule requires; the ordering test is a new file.
5. The baseline total is exactly 2800 words, so the pointer in Risk 3 must be paid for by removed cross-references.
