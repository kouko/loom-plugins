# Keep the review result after a main update — plan
intent: 2026-12-30-keep-review-after-main-sync@8cfc435feec5c2bc9856e6aeafd78e101825e9fe
charter: 1.1

## Current State Evidence
- Forward: `loom_checker/command_handlers/finalize.py` writes the record; `attestation.py::validate_attestation` refuses it when `digest.py::functional_content_digest` differs, so any trunk file invalidates it.
- Reverse: `verification.py::verification_status` is the one reader publish, land, push and CI use; `probe_attribution.py` and `intent_state.py` read records on the trunk.
- Error: a stale record sends Ship back to the whole closing review, and `convergence.md` counts the synced digest as one of three rounds.
- Data: `attestation_shape_matches` accepts exact key sets; `reviewed_commit` names the reviewed tree; `reviewers.py::committed_branch_delta` measures from HEAD's trunk base even for an older commit.
- Boundary: `sync.py::_may_rebase` rebases a branch that was never pushed, which drops the reviewed commit from its history.
- Prior decision kept: the record binds the content that will merge (`sync-trunk` changelog entry). No recorded reason was found for dropping the 0.25.0 patch-identity reuse.

## Task DAG
Wave 0 is the comparison, usable alone. Wave 1 records and validates a reuse and keeps the reviewed commit reachable. Wave 2 is guidance and its trials. Wave 3 is the release.

**W0-01 Compare the reviewed, trunk and synced trees**  after: none  acceptance: 2, 4, 5
- Files: `loom-code/scripts/loom_checker/trunk_sync.py`, `loom-code/tests/test_trunk_sync.py`, `docs/loom/2026-12-30-keep-review-after-main-sync/evidence/`
- Test: A2 positive: `renumbered-release-kept`; negative: `smuggled-merge-edit`. A4 positive: `replay-51-syncs`; negative: `sixteen-overlaps-refused`. A5 positive: `disjoint-sync-kept`; negative: `pr-220-refused`.
- Risk: agent-decided: compare whole trees path by path, not patch identity, so merge edits show; renumbering comes only from the change's inserted changelog headings; anything undecidable refuses. Entry: one function returning refusal reasons.

**W1-01 Record and validate a reuse after a sync**  after: W0-01  acceptance: 1, 2, 3
- Files: `loom-code/scripts/loom_checker/attestation.py`, `loom-code/scripts/loom_checker/command_handlers/finalize.py`, `loom-code/scripts/loom_checker/reviewers.py`, `loom-code/scripts/loom_checker.py`, `loom-code/contract/manifest.yaml`, `loom-code/contract/templates/attestation.json`, `loom-code/tests/test_trunk_sync_record.py`
- Test: A1 positive: `synced-record-valid`; boundary: `second-trunk-update`. A2 positive: `suite-pass-recorded`; negative: `suite-failure-no-record`. A3 positive: `original-record-intact`; negative: `forged-reuse-claims`.
- Risk: agent-decided: one optional `trunk_sync` key beside the untouched original evidence, checked inside `push.attestation`, so no rule or gate is added; `test_loom_attestation.py` and `test_verification_status.py` keep every case.

**W1-02 Merge the trunk into a branch that carries a record**  after: none  acceptance: 1
- Files: `loom-code/scripts/loom_checker/command_handlers/sync.py`, `loom-code/tests/test_sync_trunk.py`
- Test: A1 positive: `attested-unpushed-merges`; boundary: `unattested-unpushed-still-rebases`.
- Risk: agent-decided: a rebase would drop the reviewed commit. Existing sync tests are preserved; only branches whose own commits carry an attestation change path.

**W2-01 Route a trunk update after review to the reuse procedure**  after: W1-01, W1-02  acceptance: 6, 7
- Files: `loom-code/skills/closing-review/SKILL.md`, `loom-code/skills/closing-review/references/trunk-sync.md`, `loom-code/skills/closing-review/references/convergence.md`, `loom-code/skills/ship/references/close-out.md`, `loom-code/tests/test_review_convergence_contract.py`, `docs/loom/2026-12-30-keep-review-after-main-sync/evidence/`
- Test: A6 positive: `contradictions-found-8-of-9`; negative: `clean-pair-passes`. A7 positive: `reuse-is-no-round`; negative: `failed-reuse-returns-to-build`.
- Risk: agent-decided: one fresh `loom-code:acceptance-tester` does the combined check, because the reviewer may not run the change; nine trial runs are stored as evidence since the package suite cannot run agents.

**W3-01 Bump loom-code to 3.147.0**  after: W2-01  acceptance: 7
- Files: `loom-code/.claude-plugin/plugin.json`, `loom-code/CHANGELOG.md`, `loom-code/README.md`, `loom-code/README.ja.md`, `loom-code/README.zh-TW.md`, `README.md`, `loom-code/tests/test_write_plan_station_text.py`
- Test: A7 positive: `release-metadata-synced`; negative: `stale-version-rejected`.
- Risk: agent-decided minor bump because a contract field is added; 3.146.0 belongs to a change that merges first. Derived manifests come from `scripts/sync_codex_manifests.py --all`.

## Simplicity check
- put the round-counting cases in `test_review_convergence_contract.py` instead of a new test module — taken
- drop the `reviewers.py` edit and validate with two different subject commits inside `validate_attestation` — declined: one fork-point line lets the whole existing validation run unchanged at the reviewed commit, while mixed subjects touch every check

## Questions asked
① — what — 選擇：審查通過後 main 又更新，而 PR 自己的內容沒變時，要重做多少驗證？
① — what — 確認這份需求並開始修改 loom 嗎？驗收含 51 次舊案例全數檢查，和 9 次獨立檢查測試（至少找出 8 次）。

## Risks
1. user-decided — check only the combined effect after a trunk update, because the change's own content was already reviewed; the chance to catch an older defect on a second full review is given up.
2. agent-decided — after a sync, adversarial programs outside the package suite are re-run by the independent agent, not by the checker; the confirmed checks name the complete suite and that agent.
3. agent-decided — a version-only overlap without an inserted changelog section refuses, so projects without a changelog fall back to the full review when both sides bump.
