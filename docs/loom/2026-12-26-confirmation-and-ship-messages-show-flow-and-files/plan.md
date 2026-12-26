# Confirmation and ship messages show flow and files — plan
intent: 2026-12-26-confirmation-and-ship-messages-show-flow-and-files@93a6fff72
charter: 1.1

## Current State Evidence
- Forward: `confirmation-ready-template.md` item 3 lets the before/after table replace the flow; its last lines tell the agent to leave out files.
- Reverse: `write-plan/references/confirm-intent.md` item 1 is the same message without loom-design; it asks for a flow only when "useful or requested".
- Error: `ship/references/land.md` only says "present the result"; `close-out.md` lists step results; neither fixes a message format.
- Data: `contract/manifest.yaml` line 116 sends every intent file list to the plan; commit c08b1f425 set it to stop plan content growing elsewhere.
- Boundary: `rule_checks/publish.py` and the GitHub PR floor require nine PR headings; ship and write-plan cannot read loom-design files.

## Task DAG

### Wave 1 — message rules

**W1-01 Confirmation message shows full flow and expected files**  after: none  acceptance: 1, 2, 3
- Files: loom-design/skills/capture-intent/references/confirmation-ready-template.md, loom-design/skills/capture-intent/SKILL.md, loom-code/contract/manifest.yaml, loom-code/skills/write-plan/references/confirm-intent.md, loom-design/tests/spec/test_capture_intent_contract.py, loom-code/tests/test_simplified_station_text.py
- Test: A1 positive: branching-needs-flow; negative: table-replaces-flow. A2 positive: expected-files-listed; negative: leave-out-files. A3 positive: both-hosts-same-rules; boundary: no-loom-design.
- Risk: agent-decided: narrow c08b1f425's rule to allow one estimated file list; task-level files stay in the plan. Station texts, not the templates, tell authors to save it. Existing test coverage preserved.

**W1-02 Ship result message and PR body share one format**  after: W1-01  acceptance: 1, 4, 5, 6, 7, 8
- Files: loom-code/skills/ship/references/result-message.md, loom-code/skills/ship/SKILL.md, loom-code/skills/ship/references/land.md, loom-code/skills/ship/references/close-out.md, loom-code/skills/ship/references/draft.md, loom-code/tests/test_ship_station_text.py
- Test: A1 positive: result-flow; negative: table-only. A4 positive: section-order; boundary: empty-omitted. A5 positive: diff-files; negative: unexplained-file. A6 positive: deviation-marked; boundary: none. A7 positive: close-out-report; negative: extra-question. A8 positive: nine-headings; negative: renamed-heading.
- Risk: agent-decided: one shared reference used by land, close-out and draft, no checker. Merge authorisation text stays untouched; existing coverage preserved.

### Wave 2 — evidence and release

**W2-01 Trial the messages with fresh agents**  after: W1-02  acceptance: 9
- Files: docs/loom/2026-12-26-confirmation-and-ship-messages-show-flow-and-files/evidence/message-trials.md
- Test: A9 positive: six-messages-follow-rules; negative: list-differs-from-git.
- Risk: agent-decided: use merged changes so git gives the true file list. Compare lists by script; a wording failure returns to Wave 1.

**W2-02 Release loom-code 3.131.0 and loom-design 2.40.0**  after: W2-01  acceptance: 10
- Files: loom-code/**/p*.json, loom-code/*.md, loom-design/**/p*.json, loom-design/*.md, README.md, loom-code/tests/test_write_plan_station_text.py, loom-design/tests/spec/test_capture_intent_contract.py
- Test: A10 positive: release-metadata-synchronized; negative: stale-version-string.
- Risk: agent-decided: minor bumps for station guidance. An unmerged change already holds loom-code 3.130.0, so take 3.131.0; merge the trunk first if it lands.

## Simplicity check
- Leave both intent template copies unchanged and state the rule in the station texts — declined: contradicts the station texts, see Risk 5
- Limit the release files to the two released plugins — taken

## Questions asked
① — what — 這是你要的嗎？

## Risks
1. Longer messages may be harder to read; empty parts are omitted and derived or version-only files share one row.
2. The write-plan and capture-intent rules can drift apart; both suites pin the same sentences.
3. The contract manifest was not in the confirmed file list; the user's outcome is unchanged, so the result message must name it as a difference.
4. user-decided — in every skill text this change edits, text order matches execution order: each rule, input and check is stated before the step that needs it (PR #277's standard).
5. agent-decided — the intent template copies (contract, write-plan, capture-intent) now allow the expected file list after all: the adversary showed that their placeholder contradicts the station texts. capture-intent/references/product.md is not changed; its restatement gets a place in the message order.
