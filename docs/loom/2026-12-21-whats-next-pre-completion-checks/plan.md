# whats-next pre-completion checks — plan
intent: 2026-12-21-whats-next-pre-completion-checks@577443d6
charter: 1.1

## Current State Evidence
- Forward: `loom-workflow/skills/whats-next/SKILL.md` — description selects for advice, changed direction and an advice-only ending; step 3 says claim only evidence-supported states.
- Reverse: `loom-workflow/skills/using-loom-workflow/SKILL.md` — router row sends next-action and pre-stop requests to whats-next.
- Error: `loom-workflow/skills/critique/SKILL.md` — hands pre-completion verification to an unnamed host workflow; no loom-workflow skill owns it.
- Data: `loom-workflow/tests/whats-next/trigger_queries.json` — 12 positive and 12 negative description-only selection queries; N4–N6 keep approved-plan continuation unselected.
- Boundary: `tests/test_loom_skill_description_catalog.py` — pins the whats-next description at 369 characters inside the frozen catalog budget.

## Task DAG
### Wave 1
**W1-01 Add pre-completion checks to whats-next** after: none acceptance: 1,2,3,4,5,6
- Files: loom-workflow/skills/whats-next/SKILL.md (entry), loom-workflow/skills/whats-next/README.md and its ja/zh-TW siblings, loom-workflow/skills/using-loom-workflow/SKILL.md, loom-workflow/tests/whats-next, tests/test_loom_skill_description_catalog.py, docs/loom/2026-12-21-whats-next-pre-completion-checks/evidence
- Test: A1 positive: pre-claim; negative: mid-task. A2 positive: five-types; boundary: unlisted-type. A3 positive: disclosed; negative: unbacked. A4 positive: station-owned; boundary: no-change. A5 positive: frozen-negatives; negative: fact-only. A6 positive: paired; boundary: ungradable.
- Risk: agent-decided — check table lives inline in SKILL.md; widens trigger coverage, so freeze the existing 24 queries before editing; A3 needs behavior-case output samples, not a text pin; preserve `test_contract.py` checks.
### Wave 2
**W2-01 Synchronize release documentation and metadata** after: W1-01 acceptance: 1
- Files: loom-workflow/.claude-plugin/plugin.json, loom-workflow/CHANGELOG.md, loom-workflow/README.md, loom-workflow/README.ja.md, loom-workflow/README.zh-TW.md, README.md, loom-workflow/tests/scripts/test_release_metadata.py, generated manifests
- Test: A1 positive: release-sync; negative: stale-version-pin.
- Risk: agent-decided — minor release because skill guidance and its selection moment change; derive manifests with the existing sync script, never by hand; update README rows that describe when whats-next is used.
### Wave 3
**W3-01 Graduate the negation-token probe test** after: W2-01 acceptance: 3
- Files: docs/loom/2026-12-21-whats-next-pre-completion-checks/evidence/probes/test_affirms_negation_tokens.py, loom-workflow/tests/whats-next/test_affirms_negation_tokens.py
- Test: A3 positive: affirmative-pin; negative: negated-token.
- Risk: agent-decided — the probe went red on this change, so it moves into `loom-workflow/tests/whats-next/test_affirms_negation_tokens.py` unchanged in what it asserts; only its import path may change.

## Simplicity check
- Inline the five-type check table in SKILL.md instead of a new reference file — taken
- Cut W2-01 to Acceptance 1 with one release pair instead of six padded pairs — taken

## Questions asked
① — what — 請看重述（目前的問題、會改變什麼、六條驗收條件、範圍、量測的限制、複雜度檢查結果、回答「是」即授權之後非強制 push 並開等待合併的 PR），回答「是」或告訴我要改哪裡。

## Risks
1. user-decided — extend the existing whats-next skill; no new skill, hook, per-turn reminder or subagent dispatch in this version.
2. agent-decided — the checks are guidance without a gate marker; inside an active Loom change the station's own verification owns completion.
3. agent-decided — selection evidence is description-only, one fresh generation per arm; it does not establish installed-host triggering, and failures or ungradable results are preserved.
4. agent-decided — check wording is rewritten for any repository; it cites no development record and no personal rule file.
