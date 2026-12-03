# Common conversation guidance — plan
intent: 2026-12-03-conversation-guidance@c430bb75
spec: docs/loom/2026-12-03-conversation-guidance/spec.md@c9cc0042
charter: 1.1

## Task DAG

### Wave 1 — Common guidance and discovery

**W1-01 Common prose and conditional visuals** after: none acceptance: 1,2,3,4,5
- Files: entry loom-workflow/skills/loom-visualization/SKILL.md, loom-workflow/skills/loom-visualization/references/plain-language.md, loom-workflow/skills/loom-visualization/assets/*.md, loom-workflow/tests/scripts/test_visualization_card_hook.py, loom-workflow/tests/loom-visualization/test_references.py
- Test: A1 positive: prose-entry; boundary: trivial-prose. A2 positive: protected-context; boundary: uncertainty. A3 positive: concise-reply; boundary: requested-recap. A4 positive: real-decision; boundary: routine-status. A5 positive: visual-request; boundary: prose-only.
- Risk: agent-decided — REQ-1/5 retain public identity and visual paths. Existing callback/reference tests preserve host/coexistence coverage; narrow forced-menu applicability deliberately. Reuse tests; behavioral prose is verified by independent reading, not new sentence pins.

**W1-02 Discovery documentation and minor release** after: W1-01 acceptance: 1,5
- Files: entry loom-workflow/.claude-plugin/plugin.json, .claude-plugin/marketplace.json, loom-workflow/CHANGELOG.md, loom-workflow/README*.md, README.md, loom-workflow/tests/scripts/test_release_metadata.py, loom-workflow/skills/using-loom-workflow/SKILL.md, loom-workflow/skills/loom-visualization/README.md
- Test: A1 positive: catalog-prose-entry; boundary: stable-skill-id. A5 positive: visual-docs-preserved; boundary: no-new-mode. Existing release metadata and manifest synchronization tests.
- Risk: agent-decided — REQ-1/5 retain identity, update discovery and human guide. Release 5.27.0 includes dated CHANGELOG, pin rewrite and derived manifests/README versions before finalization. Existing generator correctly copies shared fields; preserve its code.

### Wave 2 — Bounded behavior evidence

**W2-01 Registered-entry and paired-response evidence** after: W1-02 acceptance: 1,2,3,4,5
- Files: entry docs/loom/2026-12-03-conversation-guidance/evidence/evaluate_conversation.py, docs/loom/2026-12-03-conversation-guidance/evidence/validation.md
- Test: A1 positive: prose-entry; boundary: trivial-prose. A2 positive: protected-context; boundary: uncertainty. A3 positive: concise-reply; boundary: requested-recap. A4 positive: real-decision; boundary: routine-status. A5 positive: visual-request; boundary: prose-only.
- Risk: agent-decided — REQ-1/5 require actual isolated Codex plugin registration/loading, not pasted-guide proof. REQ-2/4 private historical packets remain local. Public evidence contains protocol and aggregate/category results only; preserve host denials and incomplete evidence.

## Simplicity check
- none found

## Questions asked
1 — consequence — 是否確認這個實作範圍，並同意上述測試與 PR 授權？

## Risks
1. Shared text affects multiple callers; retain identifiers, source-level callback coverage and visual procedures. Specs are engineering-only, so product confirmation is not repeated.
2. Private evaluation is capped at 40 response generations and two masked readers, using approved sanitized material and OpenAI only; no private packets, provenance or raw verdict quotes enter commits.
3. Host hook trust cannot be bypassed. Actual entry evidence remains incomplete if normal trust approval is unavailable; a forced replay cannot substitute for it.
4. The selective wording is untested. Independent quality checks prioritize necessary context and clarity, not aggregate length; original and new failures remain visible.
5. Implementers handle coherent tasks sequentially. Build ends with trunk sync, independent adversarial evidence and complete package suite; closing review repeats required final checks before automatic Ready PR. Merge is not authorized.
