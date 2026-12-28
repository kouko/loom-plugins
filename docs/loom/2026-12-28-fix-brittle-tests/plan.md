# Fix brittle tests — plan
intent: 2026-12-28-fix-brittle-tests@7ad45f7f2
charter: 1.1

## Current State Evidence
- Forward: each `conftest.py` only edits the import path, so every pytest session keeps the caller's whole environment.
- Reverse: about 70 test files create git repositories through their own helpers; none isolates git settings, so isolation belongs in `conftest.py`.
- Error: `publish.py::PUBLISH_REDIRECT_ENV` refuses `GIT_CONFIG_GLOBAL` and `GIT_CONFIG_NOSYSTEM`, so isolation must use an empty `HOME`, never those variables.
- Data: the whole suite passed with an empty `HOME` holding only `init.defaultBranch=main` (exit 0, 91 seconds, 2026-12-28).
- Boundary: folders with their own `pytest.ini` (`loom-design/tests`, `git-memory`, `skill-retro`) never load a parent `conftest.py`.
- Decisions: no recorded decision covers test environment isolation; `skill-retro/conftest.py` and `loom-design/tests/pytest.ini` explain their setup, which stays.

## Task DAG

### Wave 1

**W1-01 Isolate pytest sessions through one shared module**  acceptance: 1, 2, 3
- Files: loom-code/tests/isolated_environment.py (entry: isolate), loom-code/tests/conftest.py, tests/conftest.py, loom-design/tests/conftest.py, loom-workflow/tests/conftest.py, loom-workflow/tests/git-memory/conftest.py, loom-workflow/tests/skill-retro/conftest.py, loom-code/tests/test_adversary_routing.py
- Test: A1 positive: other-repo-untouched-under-git-dir; negative: unisolated-run-writes-there. A2 positive: failing-signer-and-hook-ignored; boundary: own-ini-folders-isolated. A3 positive: mode-off-and-config-global-ignored; negative: test-set-mode-still-applies.
- Risk: agent-decided: conftest import sets an empty temporary HOME and removes GIT_*, LOOM_CODE_MODE, XDG_CONFIG_HOME, ZDOTDIR. The plugin copy in `test_adversary_routing.py` becomes its own repository. Ceiling: `/etc/gitconfig` stays readable.

**W1-02 Isolate directly run shell and node tests**  acceptance: 1, 2
- Files: loom-workflow/tests/test-memory-grep-verify.sh, loom-workflow/tests/test-memory-grep-verify-merged.sh, loom-workflow/tests/test-memory-grep-verify-strict.sh, claude-only/file-preview/tests/diff.unit.ts
- Test: A1 positive: shell-fixture-ignores-git-dir; negative: decoy-repo-has-no-new-commit. A2 positive: rejecting-global-hook-ignored; boundary: failing-signer-ignored.
- Risk: agent-decided: these run without pytest, so each clears the variables itself. Preserves every existing case.

**W1-03 Remove deadlines that measure machine speed**  acceptance: 6
- Files: loom-workflow/tests/loom-interactive-diagram/test_wait_nonfinite_arguments.py, loom-workflow/tests/loom-interactive-diagram/test_wait_for_save.py, loom-code/tests/test_external_review.py, loom-code/tests/test_external_review_adversarial.py
- Test: A6 positive: slow-start-still-passes; negative: hung-program-still-fails.
- Risk: agent-decided: hang guards rise to 45 s, below the fakes' 60 s sleep; some product limits are shorter and start once the fake is ready. Five tests lose an input-delivery check that others keep.

**W1-04 Loosen content-bound tests in loom-code**  after: W1-01  acceptance: 4, 5, 7
- Files: loom-code/tests/test_adversary_routing.py, loom-code/tests/test_reviewer_mechanical_evidence.py, loom-code/tests/test_probes_language_policy.py, loom-code/tests/test_probes_charter_charter.py, loom-code/tests/test_write_plan_station_text.py
- Test: A4 positive: changelog-mention-passes; negative: real-dangling-recipe-still-fails. A5 positive: extra-citation-and-template-pass; negative: missing-citation-or-template-fails. A7 positive: every-edit-has-a-row; negative: no-unexplained-change.
- Risk: agent-decided: narrows coverage only for the listed false alarms, preserving other cases. The implementer returns one row per edit for W2-01.

**W1-06 Remove tests that protect nothing in loom-code**  acceptance: 4, 5, 7
- Files: loom-code/tests/test_adversarial_version_metadata_sync.py, loom-code/tests/test_test_budget_text.py, loom-code/tests/test_loom_checker_intent.py, loom-code/tests/test_simplified_station_text.py, loom-code/tests/test_preparation_json.py, loom-code/tests/local/test-code-team-coexistence.sh
- Test: A4 positive: contract-manifest-bump-passes; negative: stale-readme-version-still-fails. A5 positive: extra-gate-marker-passes; negative: invalid-intent-still-refused. A7 positive: every-removal-has-a-row; negative: no-unexplained-removal.
- Risk: agent-decided: before deleting the repository-intent test, confirm fixture tests cover its rules; otherwise use a fixed fixture. `test_preparation_json.py` reads the expected version from the manifest. Return one row per edit.

**W1-05 Loosen content-bound tests outside loom-code**  acceptance: 4, 5, 7
- Files: tests/test_loom_skill_description_catalog.py, tests/test_agy_install_docs.py, loom-design/tests/interface/test_knowledge_triage.py, loom-workflow/tests/test-loom-memory-charter-pins.sh, loom-workflow/tests/test-git-memory-privacy-gate-ref.sh, loom-workflow/tests/test-git-memory-raw-footer-mandate.sh
- Test: A4 positive: reworded-description-and-added-line-pass; negative: over-budget-or-removed-sentence-fails. A5 positive: new-ratification-date-passes; negative: missing-platform-name-fails. A7 positive: every-edit-has-a-row; negative: no-unexplained-removal.
- Risk: agent-decided: drop per-skill lengths and the live skill-list comparison; keep the total budget and the routing phrases some descriptions must contain. Read sections to their next heading.

### Wave 2

**W2-01 Record what each changed test protected**  after: W1-01, W1-02, W1-03, W1-04, W1-05, W1-06  acceptance: 7
- Files: docs/loom/2026-12-28-fix-brittle-tests/evidence/changed-tests.md
- Test: A7 positive: each-removed-or-loosened-test-listed; negative: diff-has-no-unlisted-removal.
- Risk: agent-decided: one table row per test, compared against the branch diff, naming the surviving check or why none is needed.

**W2-02 Release metadata**  after: W1-01, W1-02, W1-03, W1-04, W1-05, W1-06  acceptance: 4
- Files: plugin.json and CHANGELOG.md of all four plugins, README version strings, README.md, version pin tests, derived manifests from `scripts/sync_codex_manifests.py --all`
- Test: A4 positive: release-metadata-is-synchronized; negative: stale-derived-manifest-is-refused.
- Risk: agent-decided: patch bumps, tests only: loom-code 3.134.3, loom-design 2.42.1, loom-workflow 5.48.1, file-preview 0.2.6.

## Simplicity check
- Isolate in `conftest.py` only and leave `scripts/run_package_tests.py` unchanged — taken
- No `conftest.py` for file-preview, which has no pytest files — taken
- Name three loom-workflow `conftest.py` files instead of one per folder — taken

## Questions asked
① — what — "這是你要的嗎？" — answer: "對"
① — what — "這三種要怎麼處理？" (deliberate checks that Acceptance 4 did not exempt) — answer: "三種都保留（建議）"

## Risks
1. user-decided — yes covers push, PR and merge without another question; stop when an Acceptance line fails or a user decision appears.
2. Running pytest from inside a loom-workflow test subfolder skips the parent `conftest.py`; run it from the repository root.
3. Loosening a test can drop protection; each negative case must be shown failing on a deliberate break before the task is done.
4. user-decided — Acceptance 4 exempts trigger words, the loom-memory Record digest and document word limits. Evidence for the other lines still applies; line 4 is tested again. Same task and review episode.
5. agent-decided — acceptance fixes widened W1-02, W1-04, W1-05 and W1-06 beyond their Files lines; `evidence/changed-tests.md` holds the full list.
