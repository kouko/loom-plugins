# critique routes pre-completion verification to whats-next — plan
intent: 2026-12-22-critique-routes-pre-completion-to-whats-next@ba10face
charter: 1.1

## Current State Evidence
- Forward: `loom-workflow/skills/critique/SKILL.md:28-30` — exclusion list says pre-completion verification goes to "the host's verification workflow", naming no skill.
- Reverse: `loom-workflow/skills/whats-next/SKILL.md` — description selects "before claiming work complete outside a Loom change" since 5.38.0.
- Error: `loom-workflow/skills/critique/evals/trigger-eval.json:90` — rationale routes the same case to another plugin's `superpowers:verification-before-completion`.
- Data: `docs/loom/2026-12-04-critique-mode-extraction/evidence/baseline-skill.md` — frozen baseline; its prefix before "## Mode: proposal" must equal the SKILL.md entry.
- Boundary: `loom-workflow/tests/scripts/test_critique_compaction.py:37-47,88-96` — prefix equality plus entry words below baseline words.

## Task DAG
### Wave 1
**W1-01 Name whats-next and station verification in critique** after: none acceptance: 1,2,3,4
- Files: loom-workflow/skills/critique/SKILL.md (entry), docs/loom/2026-12-04-critique-mode-extraction/evidence/baseline-skill.md, loom-workflow/skills/critique/README.md, loom-workflow/skills/critique/evals/trigger-eval.json
- Test: A1 positive: names-both-owners; negative: unnamed-host-workflow. A2 positive: readme-split; negative: readme-bare-exclusion. A3 positive: rationale-whats-next; negative: superpowers-named. A4 positive: baseline-equal; negative: entry-only-edit.
- Risk: agent-decided — same sentence edited in SKILL.md and baseline byte-for-byte; `test_critique_compaction.py` coverage preserved, no new exception; eval should_trigger stays false.
### Wave 2
**W2-01 Release loom-workflow patch** after: W1-01 acceptance: 5
- Files: loom-workflow/.claude-plugin/plugin.json, loom-workflow/CHANGELOG.md, loom-workflow/README.md, loom-workflow/README.ja.md, loom-workflow/README.zh-TW.md, README.md, loom-workflow/tests/scripts/test_release_metadata.py, generated manifests
- Test: A5 positive: release-sync; negative: stale-version-pin.
- Risk: agent-decided — patch bump (wording only); CHANGELOG names baseline update and original at f0415751; manifests via sync script.

## Simplicity check
- One task for all wording edits instead of one per file — taken
- No new test: existing baseline equality already catches a one-sided edit — taken

## Questions asked
① — what — 回答「是」即確認，並同時授權：審查與開 PR 前的檢查通過後，非強制 push 並開一個等待合併的 PR；合併仍由你另外決定。

## Risks
1. user-decided — update the frozen baseline together with SKILL.md (option B); no test exception.
2. user-decided — name `whats-next` explicitly rather than describe it, matching sibling skills that name each other.
3. agent-decided — the 2026-12-04 records keep their historical word counts; they describe that change's measurement.
