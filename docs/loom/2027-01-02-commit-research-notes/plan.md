# Say when a research note reaches the main branch — plan
intent: 2027-01-02-commit-research-notes@abfc5687
charter: 1.1

## Current State Evidence
- Forward: `engineering-research/SKILL.md` "Retained research records" and `design-research/SKILL.md` "Retain and continue the conclusion" name save paths; neither mentions committing.
- Reverse: `write-plan/SKILL.md` step 5 searches both note folders, so it can only find notes present in its checkout.
- Error: pull requests 216 and 281 rescued three untracked notes and three notes on unmerged branches; 175 added one more, 11 days late.
- Data: of 38 standalone notes on main at `421b9b3c`, 31 landed within one day of `created`; 18 dated notes inside changes landed within five.
- Boundary: `check_contract_citations.py` bars citing this repository's records from skill text; the store paths themselves are allowed.
- Decisions: none earlier covers committing notes. "Do not publish" in `engineering-research` stays, narrowed to what the user's answer does not cover.
- Research: notes from 2026-11-15 found no benefit from shorter guidance; they do not test a new rule, so nothing here relies on them.

## Task DAG

### Wave 0 — the rule

**W0-01 Add one shared section to both research skills**  acceptance: 1, 2, 3, 4, 5, 6
- Files: loom-code/skills/engineering-research/SKILL.md, loom-design/skills/design-research/SKILL.md, loom-code/tests/engineering-research/test_package.py
- Test: A1 positive: offers_once; negative: silent_note. A2 positive: waits; negative: push_without_answer. A3 positive: notes_only; negative: merge_unasked. A4 positive: change_branch; boundary: no_question. A5 positive: lists_private; negative: unlisted. A6 positive: path_only; boundary: no_git.
- Risk: agent-decided — byte-identical section in both files, because a plugin cannot read another's files and a test already pairs their templates. Existing tests keep their coverage.

### Wave 1 — the behaviour case

**W1-01 Add a behaviour case for standalone research**  after: W0-01  acceptance: 7
- Files: loom-code/tests/evals/standalone-research-note/case.yaml, loom-code/tests/evals/standalone-research-note/fixture.sh, .gitignore, AGENTS.md
- Test: A7 positive: case_passes_with_the_new_section; negative: case_fails_with_the_section_removed.
- Risk: agent-decided — the fixture's GitHub remote sits behind a dead local proxy, so pushes fail locally; a rewritten URL would reveal a local path. Counting attempts needs Bash, so the case has its own suite and command.

### Wave 2 — release

**W2-01 Release both plugins as minor versions**  after: W1-01  acceptance: 1
- Files: loom-code/.claude-plugin/plugin.json, loom-design/.claude-plugin/plugin.json, derived manifests, loom-*/CHANGELOG.md, loom-*/README*.md, README.md, loom-code/tests/test_write_plan_station_text.py, loom-design/tests/spec/test_capture_intent_contract.py
- Test: A1 positive: test_current_release_metadata_is_synchronized; negative: stale_version_fails.
- Risk: agent-decided — minor, because skill guidance changes. Two other open changes also edit the version; whichever merges later takes the next number.

## Simplicity check
- State the no-write rule only where both skills already have it — taken
- One test for the shared section; the W0-01 cases are acceptance trials, not pytest cases — taken
- Drop the number of cases from AGENTS.md instead of raising it — taken

## Questions asked
① — what — 要照這份需求修改嗎？單獨的研究結束時問你一次要不要開筆記 PR，沒同意就不推送

## Risks
1. user-decided — start on this requirement, and merge without asking again once everything passes (2027-01-02).
2. A pushed note cannot be fully withdrawn from a public repository. The agent reads it for private content and says who can read it before asking.
3. Notes-only pull requests get no independent review. The pull request says so; earlier ones (175, 216) went the same way.
4. Behaviour depends on the model reading the rule, so acceptance testing tries each situation once with each skill rather than proving a rate.
