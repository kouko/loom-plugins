# Close the recorded test gaps — acceptance test evidence

Tried on 2026-12-24, in a clean copy of the project at 72bc11ab0b4e48ca9baa1608d73be0230986941b.

Setup: one fresh `git clone --shared` per mutation, checked out at that commit.
Base: origin/main 872fd5c98. Tests ran with
`uv run --offline --isolated --with-requirements requirements-package-tests.lock python -m pytest <files> -q -p no:cacheprovider`.
The Mermaid packages came from an existing local install, linked into each
clone. Setup worked: in the unmodified clone the five changed adversarial test
files gave `78 passed`, none skipped.

## 1. 9 個缺口都有紀錄，寫明怎麼確認、是否存在、改壞後的實際後果，以及處理方式和原因。
- How I tried it: read `evidence/gap-record.md`, then repeated the mutations for gaps 1, 2, 7 and 9.
- What came back: nine rows, each with method, existence, consequence and decision.

| Gap | Mutation | Result |
|---|---|---|
| 1 | `_evidence_failure` in `loom_checker/attestation.py` returns None for every direct run | 467 passed in 16 related files. Called directly, a stray `evidence` field is refused before and accepted after |
| 2 | `is_narrow_delta` in `loom_checker/reviewers.py` no longer passes on `deleted` | 467 passed in the same 16 files. Called directly for a deleted JSON or Markdown file under `tests/`, narrow goes from False to True; a deleted `test_x.py` stays False; the reviewer count stays 2 in all three cases |
| 7 | An extra key in `hookSpecificOutput`, Claude path only | 92 passed in the current reminder tests; main's version of the file: 4 failed, all in the deleted comparison |
| 7 | Full card when the input cannot be parsed | 92 passed in the current reminder tests; main's version: 1 failed, `[garbage-coexist]` in the deleted comparison |
| 9 | Clause removed from `confirm-intent.md` | 1 failed: `test_first_message_product_door_without_spec_has_a_stop` |
| 9 | Clause removed from `capture-intent/SKILL.md` | 1 failed: the same test |
| 9 | Clause removed from `AGENTS.md`, `hooks/session-start`, `one-way-door.md` and `product.md` together | 212 and 66 passed |
| 9 | Clause replaced in `manifest.yaml`, parenthesis kept | 212 and 66 passed |

- Gap 9 detail: deleting the whole parenthesis in `manifest.yaml` does fail
  `test_restate_action_routes_only_ask_at_decision_point_one`, because that test
  pins the opening parenthesis. The clause itself is unprotected, as recorded.
- Gap 1 limit: `git log --all -S directkeys` finds only the commit that added the
  gap record. The check measured is a best match, as the record says.
- Not repeated by me: gap 5, and the stale-version trial for gap 4.

## 2. 後果嚴重的缺口補上後，把該規則或程式改壞時測試會失敗，意思不變的改動不會失敗；補在既有的測試檔，沒有新增測試檔。
- How I tried it: judged the open gaps against the results above; `git diff --diff-filter=A --name-only origin/main`.
- What came back: the only added files are the intent, the plan and the gap record. No test file was added.
- Judgement: no gap was judged serious, so the line is met because there was
  nothing to cover. That holds up: gap 1 leaves the other attestation checks in
  place, gap 2 still requires two reviewers and still catches deleted test
  programs, and gap 9 affects summaries while the two instructions agents follow
  are protected.

## 3. 缺口清單中不可能因所述功能壞掉而失敗的測試，已修好或刪除。

| Clone | Change | Result |
|---|---|---|
| unmodified | none | 78 passed |
| negation | negation condition removed from `lacks_other_host_fallback` | 1 failed: `test_pluginrootlint_negated_marker_flags` |
| code block | fenced code no longer removed | 1 failed: `test_pluginrootlint_marker_only_in_code_fence_flags` |
| indented diagram | validator ignores indented fences | 1 failed: `test_validate_mermaid_indented_bad_fence_fails` |
| named pipe | `is_file()` changed to `exists()` in `command_handlers/publish.py` | 1 failed after 60.09 s with `TimeoutExpired`: `test_probe_publish_refuses_a_body_that_is_not_a_regular_file`; 13 others passed |
| old inputs | first three mutations together, with main's test inputs | 40 passed, so the old inputs could not detect them |
| harmless rewrite | conditions and pattern alternatives reordered, equivalent forms used, in all three program files | 54 passed |

- Deleted: `test_no_operative_file_states_version_3_7_2` (gap 4) and
  `test_visualization_card_claude_default_matches_base_bytes` with its helpers
  (gap 7) are absent; the diff against main shows both removals.

## 4. 測試總行數不增加，並寫明實際行數。
- How I tried it: `git diff --numstat origin/main -- '*/tests/*'`.
- What came back: `loom-code` +4/-16, `loom-workflow` +3/-37. In total +7/-53, 46 fewer lines. The gap record states the same numbers.

## 5. 工具程式和給 agent 的說明沒有改變，版本資料和更新紀錄除外。
- How I tried it: `git diff --name-status origin/main` and the diff itself.
- What came back: 27 files. Seven are test files. Three are this change's intent,
  plan and gap record. The other 17 are plugin manifests, `package.json`, READMEs
  and changelogs for 3.126.1 and 5.44.1. Every changed README
  and JSON line is a version-number line. No program, skill, hook, agent or contract file is listed.

## 6. 完整測試通過，包含實際呼叫 agy 的測試。
- How it was tried: the main agent ran the automated test suite, which runs before
  the change is accepted and blocks it on failure. I did not run it.
- What came back: I read the stored record
  `42d90f72de1588c691ee3c06cdb011cad6a066d8.json` in the repository's
  `.git/loom/suite-runs`. It holds this change id, head
  `72bc11ab0b4e48ca9baa1608d73be0230986941b`, result `pass`, and the command
  `uv run --isolated --with-requirements requirements-package-tests.lock python scripts/run_package_tests.py --loom-family -q`.
- Limits: the record does not store environment variables. That `LOOM_AGY_LIVE=1`
  was set is the main agent's statement. The main agent also reports that the
  Mermaid test was skipped in that run; it passed in my clone, and the CI workflow
  installs the Mermaid packages before running that test group.
