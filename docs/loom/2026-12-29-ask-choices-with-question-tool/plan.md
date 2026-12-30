# Ask choosable questions through the question tool — plan
intent: 2026-12-29-ask-choices-with-question-tool@2d8680882
charter: 1.1

## Current State Evidence
- Forward: `loom-workflow/hooks/visualization-card` injects `trigger-card.md` or `trigger-card-coexist.md` on every user prompt; neither says how to ask.
- Reverse: `scripts/sync_codex_manifests.py` generates `loom-workflow/rules/AGENTS.md` from the full card; `tests/test_adversarial_agy_rule_sync.py` checks it.
- Error: real-plugin trials with only the card rule kept the intent confirmation in text 6/6; a station sentence used the dialog 6/6.
- Data: cards hold 149 and 167 words against the 181 cap in `loom-workflow/tests/scripts/test_visualization_card_hook.py`.
- Boundary: only the asking sentences at confirmations change; hooks, checker rules, Codex settings and dotfiles stay untouched.

## Task DAG
Wave 1 edits the card and the confirmations; Wave 2 publishes their versions.

**W1-01 Card rule for choosable questions**  after: none  acceptance: 1, 2, 3, 4, 5
- Files: loom-workflow/skills/loom-visualization/assets/trigger-card.md, loom-workflow/skills/loom-visualization/assets/trigger-card-coexist.md, loom-workflow/rules/AGENTS.md, loom-workflow/tests/scripts/test_visualization_card_hook.py
- Test: A1 positive: cards-carry-ask-rule; negative: removed-rule-fails. A2 positive: states-stakes; negative: stakes-dropped-fails. A3 positive: open-prose; negative: prose-dropped-fails. A4 positive: existing within-cap; boundary: existing over-cap-fails. A5 positive: existing hook-prints-card; boundary: unreadable-card-exits-zero.
- Risk: agent-decided: at most 14 words, placed before "Explain real choices completely". Existing card tests are preserved and widened. Live trials prove behaviour; text tests only pin the rule.

**W1-02 Loom confirmations use the tool**  after: none  acceptance: 1, 2, 4, 6
- Files: loom-design/skills/capture-intent/SKILL.md, loom-design/skills/capture-intent/references/confirmation-ready-template.md, loom-design/skills/write-spec/references/product-confirmation.md, loom-code/skills/write-plan/references/confirm-intent.md, loom-code/skills/write-plan/references/self-written-spec.md, loom-code/skills/ship/references/result-message.md, loom-code/skills/ship/references/land.md, loom-code/skills/ship/references/close-out.md, loom-code/tests/test_confirmation_question_tool.py, loom-code/tests/test_ship_close_out.py
- Test: A1 positive: confirmations-name-tool; negative: old-ending-fails. A2 positive: question-names-decision; negative: bare-yes-fails. A4 positive: fallback-ends-message; negative: fallback-missing-fails. A6 positive: rest-of-station-tests-pass; boundary: loom-workflow-not-named.
- Risk: agent-decided: say "the host's question tool", never one vendor's name, so hosts without it use text. Existing station tests are preserved. When acceptance is asked stays unchanged; close-out rules change only so that the user's own dialog answer counts and an unanswered dialog does not.

**W2-01 Release three plugins**  after: W1-01, W1-02  acceptance: 6
- Files: loom-workflow release files, loom-design release files, loom-code release files, README.md, loom-workflow/tests/scripts/test_release_metadata.py, loom-design/tests/spec/test_capture_intent_contract.py, loom-code/tests/test_write_plan_station_text.py
- Test: A6 positive: release-metadata-synchronized; negative: stale-version-fails.
- Risk: agent-decided: minor bumps because station guidance changes: loom-workflow 5.50.0, loom-design 2.44.0, loom-code 3.143.0 (renumbered after the trunk sync), each with CHANGELOG, three READMEs and synced manifests.

## Simplicity check
- merge the loom-design and loom-code confirmation tasks and share one parametrized test — taken
- add one entry to the existing card rule table and reuse cap and hook tests — taken

## Questions asked
① — what — loom 提問方式的需求，這是你要的嗎？只在 loom-workflow 每次訊息附上的提示加一條規則：能用選的問題用選項介面問，需要你描述的仍用文字。
① — what — loom 提問方式的範圍要改成哪一種？多測後發現，只加提示時，loom 的需求確認 6 次都仍用文字；在確認步驟也加一句後，6 次都用選項。
① — what — 「選方案」目前約一半會用選項介面，沒達到原本要求的「多數」。要接受這個程度，讓這次改動繼續審查並開 PR 嗎？（合併仍會另外問你）

## Risks
1. user-decided — card plus confirmation steps, because trials showed the card alone leaves loom confirmations in text.
2. A dialog may hide earlier text, so each question states the decision and its effect.
3. Live trials cover Claude Code only; other hosts keep the text fallback and are not exercised live.
4. user-decided — choosing alone may stay near half in the dialog; the wider wording reached 10/12 but turned symptom descriptions into invented options 3/3.
5. Only Acceptance 1 narrowed and the implementation did not change, so evidence for lines 2-6 still applies; same task and review episode.
6. agent-decided — the spec confirmation may open the dialog without its message (2 of 2 neutral re-tests on 2026-12-30). Shipped as is and disclosed; the user listed a clearer, more visual explanation before a decision as a later improvement.
