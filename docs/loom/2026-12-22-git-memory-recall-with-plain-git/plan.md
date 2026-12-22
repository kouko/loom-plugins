# git-memory recall with plain git — plan
intent: 2026-12-22-git-memory-recall-with-plain-git@847aa3c1
spec: docs/loom/2026-12-22-git-memory-recall-with-plain-git/spec.md@b2745e09
charter: 1.1

## Task DAG

### Wave 1 — replace recall, then remove what served it

**W1-01 Recall procedure uses plain git**  after: none  acceptance: 1, 2, 3
- Files: loom-workflow/skills/git-memory/protocols/recall.md, loom-workflow/skills/git-memory/standards/memory-conventions.md, loom-workflow/skills/git-memory/protocols/compose-commit.md, loom-workflow/skills/git-memory/SKILL.md, loom-workflow/skills/git-memory/test-prompts.json, loom-workflow/tests/scripts/test_git_memory_compaction.py
- Test: A1 positive: documented-topic-search-finds-heading-decision; negative: unrelated-topic-not-listed. A2 positive: trailer-and-path-found; boundary: superseded-shown-newest-first. A3 positive: empty-search-says-not-found; negative: no-decision-claim-absent.
- Risk: REQ-1, REQ-2, REQ-3. `test_git_memory_compaction.py` pins removed flags; replace them with the new command tokens. Real-history searches run in acceptance testing.

**W1-02 Script keeps only its verify modes**  after: W1-01  acceptance: 4, 5, 6
- Files: loom-workflow/skills/git-memory/scripts/memory-grep.sh, loom-workflow/tests/git-memory/, loom-workflow/tests/test-memory-grep-*.sh, loom-workflow/tests/memory-grep-fixture.sh, loom-workflow/tests/memory-grep-golden/, .github/workflows/loom-workflow-ci.yml, loom-workflow/docs/git-memory-supersedes-and-pull.md
- Test: A4 positive: three-verify-suites-pass-unchanged; negative: removed-flag-exits-one. A5 positive: privacy-scan-suite-unchanged; negative: privacy-finding-still-blocks. A6 positive: half-the-script-lines-gone; boundary: no-added-file.
- Risk: REQ-4, REQ-5, REQ-6. Deletes recall-only tests by design; narrows coverage to verify. First add stderr assertions (`No memory trailer found`, `Unresolvable ref`) to the verify suite.

### Wave 2 — release

**W2-01 Release loom-workflow 5.39.0**  after: W1-02  acceptance: 6
- Files: loom-workflow/.claude-plugin/plugin.json, loom-workflow/CHANGELOG.md, loom-workflow/README.md, loom-workflow/README.ja.md, loom-workflow/README.zh-TW.md, README.md, loom-workflow/tests/scripts/test_release_metadata.py, derived manifests
- Test: A6 positive: release-metadata-synchronized; negative: stale-version-rejected.
- Risk: Minor bump because station guidance changes; derived manifests come from `scripts/sync_codex_manifests.py --all`. CHANGELOG names the removed flags.

## Simplicity check
- Delete `loom-workflow/docs/git-memory-supersedes-and-pull.md` instead of rewriting it — taken
- Keep the recall procedure only in `recall.md`; drop the conventions' "Pull retrieval" copy and trim SKILL.md routing — taken
- Pin documented command tokens instead of building a fixture repository; acceptance runs the real topics — taken

## Questions asked
① — what — 這是你要的嗎？

## Risks
1. A plain message search also lists commits that only mention the topic; the agent reads subjects first and opens the relevant ones.
2. Anyone calling the removed recall flags directly gets an unknown-argument error; disclosed to and accepted by the user at ①.
3. Close-out: the user answered 「對，檢查沒問題就合併」 at ①, a request to carry this change through its merge.
