# Put write-spec in execution order and load product confirmation on demand — plan
intent: 2026-12-23-restructure-write-spec@76408d65b
charter: 1.1

## Current State Evidence
- Forward: `loom-design/skills/write-spec/SKILL.md` "Step 2 — Write the spec" says to apply semantic-boundary rules that sit in "Step 3 — Decision point ②", inside its second gate.
- Reverse: tests under `loom-design/tests/spec/`, `loom-code/tests/` and `tests/test_loom_plugin_install_layout.py` read the entry; other stations invoke the skill by name only.
- Error: `loom-design/skills/write-spec/SKILL.md` "Step 3" tells engineering changes to skip the step, yet names limits inside it that still bind them.
- Data: words at 4e607e4e8: entry 2944, of which "Step 3" 1292; forms 833, flows 696, summary 318, template 230; five runtime files total 5021.
- Boundary: `docs/loom/evidence/mechanisms.yaml` registers both gate ids; `loom-code/scripts/check_mechanisms.py` reads ids as a set, so one id may mark text in two files.

## Task DAG

### Wave 1 — guide

**W1-01 Reorder the entry and split product confirmation**  after: none  acceptance: 1, 2, 3, 4, 5, 6
- Files: loom-design/skills/write-spec/SKILL.md, loom-design/skills/write-spec/references/product-confirmation.md, loom-design/tests/spec/, loom-code/tests/, tests/test_loom_plugin_install_layout.py
- Test: A1 positive: drafting-gate-in-step2; negative: drafting-rule-in-confirmation. A2 positive: engineering-entry-only; boundary: entry-1913. A3 positive: product-route; boundary: route-below-2944. A4 positive: question-rules-kept; negative: condition-widened. A5 positive: words-fewer; negative: rule-lost. A6 positive: confirmation-routed; negative: route-missing.
- Risk: agent-decided: surviving rules keep their wording; only duplicates go; the question record stays in the entry. Repoint `test_write_spec_contract.py`, `test_one_way_door_copies.py`; coverage preserved, including gate membership.

### Wave 2 — release

**W2-01 Release loom-design 2.35.0 and loom-code 3.116.1**  after: W1-01  acceptance: 5
- Files: loom-design/.claude-plugin/plugin.json and loom-code/.claude-plugin/plugin.json, loom-design/CHANGELOG.md and loom-code/CHANGELOG.md, loom-design/README*.md, loom-code/README*.md, README.md, loom-design/tests/spec/test_capture_intent_contract.py, loom-code/tests/test_write_plan_station_text.py, derived manifests
- Test: A5 positive: release-metadata-synchronized; negative: stale-version-rejected.
- Risk: agent-decided: loom-design minor because station guidance changes, loom-code patch because only its test changes; a repository release rule, not proof of Acceptance 5; derived manifests come from `scripts/sync_codex_manifests.py --all`.

## Simplicity check
- Leave ui-flows.md and spec-forms.md unedited; change only the entry, the new file and tests — taken
- Run the old-versus-new trials once, in acceptance testing, instead of also inside W1-01 — taken

## Questions asked
① — what — 這是你要的嗎？

## Risks
1. A moved rule can be lost. Every removed sentence must map to a surviving sentence; reviewers and acceptance testing check this against 4e607e4e8.
2. The 2026-12-05 compressed rewrites were rejected for text leaving its gate and for incomplete trial specs. Text stays inside its original gate id, and wording is kept rather than compressed.
3. Trials vary between runs. Acceptance testing runs one engineering and one product case on old and new text; an omission only the new text shows is a failure.
4. Engineering changes still need three things from outside the confirmation step: the carried question record, the shared drafting limits, and the statement that work splitting and verification are never put to the user.
5. An omission caused by the change that cannot be fixed stops the change before merge, as told to the user at ①.
6. user-decided — total words must fall, so moving text alone is insufficient.
7. Close-out: when confirming at ①, the user wrote 「是 沒問題就直接合併吧」, a request to carry this change through its merge.
8. `loom-design/tests/spec/test_adversarial_write_spec_no_reask_unpinned_sentences.py` reads moved sentences from the entry and fails after W1-01. Only the adversary may update it, at the end of Build.
