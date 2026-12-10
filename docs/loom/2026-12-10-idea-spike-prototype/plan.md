# Offer a quick throwaway concept prototype before building a new idea — plan
intent: 2026-12-10-idea-spike-prototype@a7871e099
spec: docs/loom/2026-12-10-idea-spike-prototype/spec.md@613fe6e69
charter: 1.1

## Task DAG

Wave 1 — the two skill surfaces (independent files, no shared symbols).

**W1-01 Concept prototype mode in prototype**  after: none  acceptance: 1, 2, 3, 5, 6
- Files: loom-design/skills/prototype/SKILL.md, loom-design/skills/prototype/references/concept.md, loom-design/skills/prototype/README.md, loom-design/tests/test_prototype_package.py, tests/test_loom_skill_description_catalog.py
- Test: A1 positive: idea-reference-routed; negative: idea-reference-missing-fails. A2 positive: verdict-brief-pinned; negative: no-verdict-fails. A3 positive: fifteen-minute-aim-pinned; boundary: thirty-minute-stop-pinned. A5 positive: normal-path-after-concept-prototype; negative: no-authority-claims. A6 positive: logic-ui-routes-kept; negative: ui-route-removed-fails.
- Risk: agent-decided third reference per Module Criteria add; description pin updated; README lists exploration paths; per spec Design decision.

**W1-02 Capture-intent offers the concept prototype**  after: none  acceptance: 4, 6
- Files: loom-design/skills/capture-intent/references/interview.md, loom-design/tests/spec/test_capture_intent_contract.py
- Test: A4 positive: offer-states-purpose-and-source-discarded; negative: offer-outside-interview-fails. A6 positive: existing-interview-text-kept; boundary: non-new-idea-no-offer-and-single-stop-kept.
- Risk: agent-decided: offer lives in interview.md because SKILL.md body sits at its 3500-word test cap; per spec Design decision.

Wave 2 — release.

**W2-01 Release loom-design 2.30.0**  after: W1-01, W1-02  acceptance: 6
- Files: loom-design/.claude-plugin/plugin.json, derived manifests via scripts/sync_codex_manifests.py, loom-design/CHANGELOG.md, loom-design/README.md, loom-design/README.ja.md, loom-design/README.zh-TW.md, README.md, loom-design/tests/spec/test_capture_intent_contract.py
- Test: A6 positive: synchronized-release; negative: mismatch-pin. Existing release pin in test_capture_intent_contract.py rewritten to 2.30.0; full package inventory.
- Risk: minor bump since station guidance changes; must land before finalize-review.

Wave 3 — probe graduation.

**W3-01 Graduate the returning-brief probe test**  after: W2-01  acceptance: 4
- Files: docs/loom/2026-12-10-idea-spike-prototype/evidence/probes/test_idea_offer_returning_brief.py, `loom-design/tests/spec/test_adversarial_idea_offer_returning_brief.py`
- Test: A4 positive: returning-brief-goes-to-drafting; negative: negated-brief-sentence-rejected. Moved probe runs in the package suite.
- Risk: agent-decided: probe caught the re-entry loop, so it graduates before finalize-review.

Wave 4 — reconfirmed requirements.

**W4-01 Self-timed stop and bounded brief re-entry**  after: W3-01  acceptance: 3, 5
- Files: loom-design/skills/prototype/references/concept.md, loom-design/skills/capture-intent/references/interview.md, loom-design/tests/test_prototype_package.py, loom-design/tests/spec/test_capture_intent_contract.py, docs/loom/2026-12-10-idea-spike-prototype/acceptance-test-report.md
- Test: A3 positive: start-time-recorded-and-checked; boundary: stop-without-being-told. A5 positive: brief-skips-offer-only; negative: brief-skips-required-question-rejected.
- Risk: agent-decided: new obligations per reconfirmed intent; capture-intent SKILL.md word cap untouched; report question on old naming removed.

## Simplicity check
- Drop inverted negative tests for A1 and A6 — declined: intake.test-case-pair requires a negative or boundary case per Acceptance; case-ids map to assertions in existing tests, not new functions
- Drop prototype/README.md from W1-01 — declined: README says "Two exploration paths" and would become wrong

## Questions asked
① — what — 可以先給我看 B 方案裡 會有哪幾種模式嗎
① — what — 先只做點子試做 (user's answer to "要把輕量 loom 也加進來，還是這次先只做點子試做？")
① — consequence — 是 (confirming option B over the smaller alternative, and automatic PR publication)

## Risks
0. Reconfirmed 2026-12-10 after a non-convergent episode; W4-01 is a concrete changed obligation (Acceptance 3 and 5), so a new review episode starts.
1. user-decided — option B: capture-intent offers the concept prototype itself, because routing on the user's own words could misread requests.
2. Behavioural triggering is prose; text pins cannot prove a model offers the concept prototype, so acceptance testing must exercise it.
