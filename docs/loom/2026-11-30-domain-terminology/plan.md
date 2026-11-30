# Domain terminology clarification — plan
intent: 2026-11-30-domain-terminology@7d108c97
charter: 1.1

## Current State Evidence
- Forward: `loom-design/skills/capture-intent/references/interview.md` asks gap-driven user outcome questions; no explicit domain terminology check.
- Reverse: `loom-design/skills/write-spec/SKILL.md` Step 1 reads standing documents and confirmed intent, Step 2 maps requirements to Acceptance.
- Error: earlier matched synthetic speaker-domain pilot found both variants correct but candidate explicitly surfaced glossary/code context; not discovery superiority.
- Data: `loom-design/skills/write-spec/references/spec-forms.md` owns requirement forms; `docs/loom/research/2026-11-29-plan-review-boundary.md` documents semantic ambiguity in actual prior work.
- Boundary: `loom-design/tests/spec/test_capture_intent_contract.py` and `test_write_spec_contract.py` protect station/decision and release contracts; target intellij-dbtree pinned committed source only.

## Task DAG

**W1-01 Apply previously evaluated terminology guidance** after: none acceptance: 1,2,3
- Files: `loom-design/skills/capture-intent/references/interview.md`, `loom-design/skills/write-spec/SKILL.md`, `docs/loom/2026-11-30-domain-terminology/evidence/prior-pilot.md`
- Test: A1 positive: consequential-term-source-grounding; negative: clear-term-no-extra-question. A2 positive: confirmed-definition-to-spec; negative: conflicting-definition-no-silent-rewrite. A3 positive: retained-original-comparison; negative: unsupported-superiority.
- Risk: agent-decided — exact previous two short candidate additions, retain original reports and limitations, no new skill/reference/gate or station changes beyond guidance.

**W2-01 Dogfood from another real project** after: W1-01 acceptance: 4
- Files: `docs/loom/2026-11-30-domain-terminology/evidence/dbtree-dogfood.md`
- Test: A4 positive: pinned-real-project-ambiguous-term-and-confirmed-spec; negative: clear-case-no-extra-terminology-work.
- Risk: agent-decided — matched independent baseline/candidate read-only controlled behavior on intellij-dbtree committed source; preserve actual outputs, distinguish synthetic user requests from real project evidence and native invocation.

**W3-01 Synchronize release metadata** after: W2-01 acceptance: 5
- Files: `loom-design/.claude-plugin/plugin.json`, `loom-design/.codex-plugin/plugin.json`, `loom-design/plugin.json`, `loom-design/package.json`, `loom-design/CHANGELOG.md`, `loom-design/tests/spec/test_capture_intent_contract.py`
- Test: A5 positive: manifest-sync-and-version-pin; boundary: no-new-mechanism.
- Risk: agent-decided — minor bump for station guidance, changelog entry, update existing release pin and sync derived manifests.

**W3-02 Update existing guides** after: W3-01 acceptance: 5
- Files: `loom-design/skills/capture-intent/README.md`, `loom-design/skills/write-spec/README.md`, `loom-design/README.md`, `loom-design/README.ja.md`, `loom-design/README.zh-TW.md`, `README.md`
- Test: A5 positive: existing-guide-and-release-consistency; boundary: no-extra-doc-type.
- Risk: agent-decided — concise guide updates and version strings only, no new README or mandatory glossary.

## Simplicity check
- none found

## Questions asked
① — what — 確認上述範圍嗎？

## Risks
1. user-decided — add clear terminology behavior, run another project Dogfood after implementation, no target project edits or extra gate.
2. agent-decided — use already-reviewed candidate wording; no claim of general improvement from one paired assessment.
3. agent-decided — source-grounded synthetic scenario and controlled model-context testing are not native station execution, cross-host trigger, or actual user-domain decisions.
