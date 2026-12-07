# Herdr tab session guidance — plan
intent: 2026-12-07-herdr-tab-session-guidance@c4f91c18
charter: 1.1

## Current State Evidence
- Forward: `loom-workflow/skills/loom-herdr/SKILL.md` :: Load the official instructions delegates terminal command syntax to installed Herdr.
- Reverse: `loom-workflow/skills/loom-herdr/SKILL.md` :: Conversation search offers keyword snippets, not reading a selected conversation.
- Error: `loom-workflow/skills/loom-herdr/scripts/herdr_search.py` :: Search.live reports unresolved stores rather than treating terminal output as complete.
- Data: `loom-workflow/skills/loom-herdr/scripts/herdr_search.py` :: Search.live maps pane agent_session identifiers to Claude/Codex JSONL and OpenCode SQLite.
- Boundary: `loom-workflow/skills/loom-herdr/SKILL.md` :: Known pitfalls documents incomplete screen reads and file hand-off fallback.

## Task DAG
### Wave 1
**W1-01 Add bounded session-reading guidance and release it** after: none acceptance: 1, 2, 3
- Files: loom-workflow/skills/loom-herdr/SKILL.md, loom-workflow/.claude-plugin/plugin.json, loom-workflow/CHANGELOG.md, loom-workflow/README*.md, README.md, loom-workflow/tests/scripts/test_release_metadata.py, derived manifests
- Test: A1 positive: offscreen-session; boundary: multi-pane. A2 positive: missing-session; negative: mismatched-session. A3 positive: guidance-only-diff; negative: reader-code-change. Reuse loom-workflow/tests/loom-herdr and release metadata checks; behavioral acceptance uses isolated fixtures.
- Risk: agent-decided — keep terminal/session sources distinct, resolve exact identities and report unavailable formats; reuse existing reader as location reference only. No new executable reader or permanent prose-pin tests. Minor bump includes changelog and release-pin rewrite.

### Wave 2 — accepted review clarifications
**W2-01 Integrate current trunk without losing release metadata** after: W1-01 acceptance: 3
- Files: README.md, trunk merge content
- Test: A3 positive: synchronized-release-metadata; negative: unresolved-conflict-markers. Reuse release metadata checks and manifest synchronization.
- Risk: agent-decided — resolve the observed README version conflict by retaining current trunk code/design versions and this branch's unreleased workflow version; preserve unrelated trunk content.

**W2-02 Clarify saved-record interpretation without adding a reader** after: W2-01 acceptance: 1, 2, 3
- Files: loom-workflow/skills/loom-herdr/SKILL.md, loom-workflow/CHANGELOG.md
- Test: A1 positive: human-quoted-instructions; boundary: injected-user-context. A2 positive: unknown-record-fields; negative: guessed-attribution. A3 positive: guidance-only-diff; negative: reader-code-change. Reuse focused tests; independent behavioral acceptance exercises the clarified instructions.
- Risk: agent-decided — classify injected context separately, retain needed tool evidence with its source, and treat the search script as locations only. Missing identity/role/order information is disclosed, not guessed; no schema table or executable reader.

## Simplicity check
- none found

## Questions asked
① — what — 以上是否就是你要的？

## Risks
1. agent-decided — no spec: no new interface or agreed detailed interaction flow; user selected guidance-only implementation. Session records can lag or omit context; do not promise a complete internal model context.
2. agent-decided — read only the selected tab/panes, never widen to unrelated history. Remote or inaccessible stores must be reported, without authentication or installation changes.
3. agent-decided — PROCEED-WITH-CAVEAT: approximately 20–35 added guidance lines, zero reader functions/files; no safe deletion of existing search or file hand-off behavior.
4. user-decided — adopt the two evaluated suggestions on 2026-12-07. These clarify existing Acceptance 1–3; no requirements change, confirmation reset, or new review episode. The next functional digest is Round 2.
5. agent-decided — acceptance testing also corrects the external review's important coverage omission: name the single Codex JSONL test and authorized host permission, and state Claude/OpenCode remain untested. Preserve earlier evidence as historical.
6. agent-decided — defects searched across all 18 branch-changed files: transcript interpretation ambiguity occurs in the skill; coverage omission occurs in the current acceptance report. Historical evidence and verdicts remain attributed, not rewritten.
