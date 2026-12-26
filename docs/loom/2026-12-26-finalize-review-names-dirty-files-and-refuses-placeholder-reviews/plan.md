# finalize-review names dirty files and refuses incomplete reviews — plan
intent: 2026-12-26-finalize-review-names-dirty-files-and-refuses-placeholder-reviews@87891eb7d
charter: 1.1

## Current State Evidence
- Forward: `loom-code/scripts/loom_checker/command_handlers/finalize.py` `_input_problems` refuses a dirty tree without folder or files; `package_tests.py` and `reviewer_count.py` do the same.
- Reverse: `finalize.py` `_verdict_problems` accepts any object with a reviewer name and a passing verdict; two made-up reviewers returned no problem.
- Error: `reviewers.py` `_review_yaml_failure` already checks lens, scores, findings and consistency, but only for a selected outside reviewer.
- Data: 106 of 260 committed attestations with verdicts carry scores on every verdict; `attestation.py` re-reads them and stays unchanged.
- Boundary: closing-review reruns finalization after a report-only commit; exact-HEAD targets would refuse it. `_valid_finding_anchor` refuses `x.py:318-319`.
- Decisions: #242 (early `--check`) and #270 (outside cancellation) are kept; no earlier decision exempts host-native verdicts from the reviewer format.

## Task DAG

### Wave 0

**W0-01 Name the folder and files in dirty-tree refusals**  after: none  acceptance: 1
- Files: loom-code/scripts/loom_checker/helpers.py, loom-code/scripts/loom_checker/command_handlers/finalize.py (entry: finalize-review), loom-code/scripts/loom_checker/command_handlers/package_tests.py, loom-code/scripts/loom_checker/command_handlers/reviewer_count.py, loom-code/scripts/loom_checker/command_handlers/sync.py, loom-code/tests/test_dirty_tree_message.py, loom-code/tests/test_loom_checker_cli.py
- Test: A1 positive: three-commands-name-folder-nested-and-chinese-files; boundary: rename-control-characters-and-over-limit-total.
- Risk: agent-decided: move sync-trunk's quoting and status parsing into helpers.py; all four commands share it. Read status unstripped; skip a rename's second path. `test_loom_checker_cli.py` and sync-trunk tests preserved.

### Wave 1

**W1-01 Require the reviewer format from every verdict**  after: W0-01  acceptance: 2, 3, 4, 5, 6
- Files: loom-code/scripts/loom_checker/reviewers.py, loom-code/scripts/loom_checker/command_handlers/finalize.py (entry: finalize-review), loom-code/tests/test_verdict_content.py, loom-code/tests/test_selection_finalize.py, loom-code/tests/test_loom_attestation.py, loom-code/tests/test_suite_run_reuse.py, loom-code/tests/test_probe_ignored_uv_lock.py, loom-code/tests/test_finalize_check_mode.py
- Test: A2 positive: complete; negative: bare. A3 positive: consistent; negative: contradictory. A4 positive: mixed-lens-range; boundary: resolved-round. A5 positive: report-only-native-and-outside; negative: code-changed-native-and-outside. A6 positive: old-attestation; negative: old-input.
- Risk: agent-decided: extract `_review_yaml_failure`'s content half; compute digest first, reuse `outside_verdict_failure`'s digest branch; refuse `plan` lens; stricter verdicts pass. `test_loom_attestation.py` coverage preserved; no new check in `outside_verdict_failure`.

### Wave 2

**W2-01 Make every description state the same required content**  after: W1-01  acceptance: 7
- Files: loom-code/skills/closing-review/references/finalization.md, loom-code/skills/closing-review/references/refusal.md, loom-code/skills/closing-review/references/reviewer-dispatch.md, loom-code/skills/closing-review/references/external-dispatch.md, loom-code/agents/reviewer.md, loom-code/scripts/loom_checker.py (entry: --help), loom-code/contract/manifest.yaml, loom-code/tests/test_verdict_content.py
- Test: A7 positive: documented-example-with-real-values passes finalization; negative: example with one documented field removed is refused.
- Risk: agent-decided: resumed reviewers return full scores and only unresolved findings; external-dispatch.md points to `agents/reviewer.md` instead of restating its rules; refusals never print a fill-in list.

### Wave 3

**W3-01 Release metadata**  after: W2-01  acceptance: 7
- Files: loom-code/.claude-plugin/plugin.json, loom-code/CHANGELOG.md, loom-code/README.md, loom-code/README.ja.md, loom-code/README.zh-TW.md, README.md, loom-code/tests/test_write_plan_station_text.py, derived manifests from `scripts/sync_codex_manifests.py --all`
- Test: A7 positive: current-release-metadata-is-synchronized; negative: stale-derived-manifest is refused.
- Risk: agent-decided: minor bump, because station guidance and the contract manifest change. An unmerged branch already uses 3.131.0; pick the next free version after the trunk sync.

## Simplicity check
- Pass repo, change-id and digest into the existing outside target check instead of adding a second target rule — taken
- Replace the reviewer rules restated in external-dispatch.md with a pointer — taken
- One dirty-file parser shared with sync-trunk — taken
- The shared `finalize` test helper fills complete scores and HEAD, so importing test modules need no edit; new negative tests bypass it — taken
- Fold the version bump into W2-01 — declined: the free version is known only after the trunk sync

## Questions asked
① — what — "請選擇範圍：A. 兩點都做（建議） / B. 只改善錯誤訊息" — answer: "A"

## Risks
1. user-decided — scope A, both the clearer messages and the required review content, because dropped scores and stale reviews are ordinary mistakes nothing refuses today.
2. A deliberately invented complete review still passes; proving dispatch would need the ledger `AGENTS.md` rules out.
3. Reviewers that omit scores will now be refused; about 60 percent of past attestations omitted some, so orchestrators must keep the reviewer's full output.
