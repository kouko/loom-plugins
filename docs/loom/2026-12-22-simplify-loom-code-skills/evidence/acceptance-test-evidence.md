# 簡化 loom-code 的 skill 說明 — acceptance test evidence

Tried on 2026-12-22, in a clean copy of the project at 654eeda3d1e800dbebcefa96af7d3098bab57523.
First run at 70fab00fce5ead2fd422f4683b76ccc20c978a4d; the two re-runs are the last sections.

Setup: `git clone` of the branch into a scratch directory; the base
3ac512b58 (`origin/main`) was checked out beside it as a second worktree of
that clone. `claude plugin validate loom-code` in the clone: `Validation
passed` (it also printed advisory directory notes, such as a missing icon).
The packaged launcher `loom-code/scripts/loom-python --repair` ran from the
clone. The complete package suite was not run here.

## 1. dispatch-profile.md 的四份（plugin 層原版和三個 skill 的副本）都比修改前短，三個 skill 的副本彼此相同，而且不再重述程式會計算的升降級、上限和重試次數規則。
- How I tried it: `wc -w` and `shasum` on the four files at base and at HEAD; read the old and new text side by side.
- What came back:
  - plugin-level original 1607 -> 858 words; each skill copy 1600 -> 851 words.
  - The three skill copies share SHA-1 `977fdccb42ed118ab882a33837f044aea0882ee1`; the original differs only in the sentence that locates the plugin root.
  - Absent from the new text: raise/lower one tier, clamping, the `xhigh` generation ceiling, inheritance-only values, the preserved-effort rules and "at most two completed redispatches".
- Limit check: `after-execution` with `completed_redispatches: 2` returns `execution-failed` / `no-legal-redispatch`; count 3 exits 2 (`must be an integer from 0 through 2`) for both events. `initial` with count 2 still returns `dispatch`, so a repaired packet sent as `initial` can start one execution beyond the old written limit of two. The script is unchanged, so only the prose used to forbid this.
- Evidence: captured output above; `loom-code/tests/test_dispatch_profile_contract.py`, `tests/test_skill_capability_boundaries.py` (passed, see 10).

## 2. 只看 dispatch-profile.md 就能填出程式接受的資料：mechanical 的三個欄位名，以及 failure_kind、failure_trigger 的每一個可用值都有列出，和程式接受的值一致。
- How I tried it: cold read. Before opening the script, its tests, the intent, the plan or any other guide, I read only `loom-code/skills/build/references/dispatch-profile.md`, wrote 15 JSON inputs to a file, recorded its SHA-256 (`1d75975b63c1715af4c56a489bb94866e50014939699bce2df79e80895ccb9d3`), then fed them to `dispatch_profile.py`. No input was corrected.
- What came back:

| Input | Result |
|---|---|
| mechanical, main frontier/high | accepted; `initial-mechanical`, standard/high |
| complex, main standard/medium | accepted; `initial-complex`, frontier/medium |
| no task evidence | accepted; `initial-ordinary`, `insufficient-task-evidence` |
| main model and effort both null | accepted; `unobservable-main-profile`, no overrides |
| only effort null | accepted; `unobservable-main-profile`, no overrides |
| frontier/medium, `capability-quality`, `blocker-survived-substantive-fix` | accepted; dispatch at frontier/high |
| frontier/high, `capability-quality`, `same-high-risk-blocker-with-artifact` | accepted; dispatch at frontier/xhigh |
| non-conforming, `malformed-response` | accepted; `nonconforming-output-redispatch`, same profile |
| host rejection | accepted; `host-rejection-replacement`, no overrides |
| repeated host rejection | accepted; `execution-failed`, `host-rejection-repeated` |
| success | accepted; `routed`, `execution-succeeded` |
| `missing-input`, profile `inherited` | accepted; `execution-failed`, `non-routing-failure` |
| `timeout`, `completed: false` | accepted; `execution-failed`, `no-legal-redispatch` |
| ordinary `capability-quality` at standard/medium, no trigger | accepted; dispatch at frontier/medium |
| unknown `task_evidence` field (meant to be refused) | refused; exit 2, `task_evidence contains unknown fields` |

- What had to be guessed: one value. The guide does not say what `conforming` should be when an execution times out and returns nothing; I sent `false`. Trying both values afterwards for every non-routing kind with `completed: false` gave the same outcome, so the guess has no effect. That `failure_kind` is omitted on success had to be inferred, but follows from "an unsuccessful or non-conforming attempt needs" one.
- Afterwards a script compared the listed values with the resolver constants in all four copies: mechanical fields, complex fields, failure kinds and both trigger sets are equal. Each of the seven triggers produced an escalation (frontier/medium to high, frontier/high to xhigh); the same failure without a trigger gave `no-legal-escalation`.

## 3. dispatch_profile.py 沒有改動，相同輸入得到和修改前相同的結果。
- How I tried it: `shasum -a 256` on both versions; the same 15 inputs run through the base launcher and script; `cmp` of the two outputs.
- What came back: both files are `fd5675b38b9c01617712ed93c85c9eaec6c195c170eca92c12582fc4b55b5347`; `outputs identical`. `git diff --stat` for `loom-code/scripts`, `loom-code/contract` and `loom-code/hooks` is empty.

## 4. write-plan 和 Codex 首次使用的說明不再要求檢查 loom-code 自己的合約版本，Codex 的 hook 檢查和信任確認仍然保留；合約版本檢查指令本身仍可使用，結果不變。
- How I tried it: read the write-plan entry and `codex-first-contact.md`; searched every skill for `contract --require`; ran `contract --require` with 2.1, 2.99 and `bad`, directly and through `checked_readonly.py`, at base and at HEAD; ran `--list-rules`.
- What came back:
  - No skill in loom-code, loom-design or loom-workflow contains `contract --require`.
  - `codex-first-contact.md` still requires `push.contextual-body` in `--list-rules` and asks the user to review each trust prompt; the trust-bypass prohibition remains. `--list-rules` prints that rule.
  - 2.1: exit 0; 2.99: exit 1 `BLOCK contract.requires`; `bad`: exit 2. Direct and checked output is the same at base and HEAD.
- Observation: the write-plan entry now starts at `Step 0b` with no `Step 0`.

## 5. closing-review 不再讀 cli-results.md，只看 reviewer-dispatch.md 就能執行審查人數指令；結果無效或執行失敗時，仍然不派審查者，也不採用預設人數。
- How I tried it: read `reviewer-dispatch.md` and the closing-review entry that links it, then ran the command as written, before opening the CLI guide.
- What came back:
  - `reviewer-count 2026-12-22-simplify-loom-code-skills`: exit 0, `status: passed`, `reviewer_floor: 2`.
  - No change id: exit 2, `status: error`, `reviewer-count needs one change-id.`, `reviewer_floor: null`.
  - From a directory outside a repository: exit 2, `status: error`, `reviewer_floor: null`.
  - The guide's text for these results: "dispatch no reviewers and supply no default floor".
  - No closing-review file mentions `cli-results`.
- Observation: `<loom-code>` is not defined inside `reviewer-dispatch.md`; the closing-review entry defines it and is always read first.
- Observation: an unknown change id (`no-such-change`) also returns `passed` with floor 2. The script is unchanged from base.
- Evidence: captured output; invalid-output cases in `loom-code/tests/test_checked_readonly.py` (passed, see 10).

## 6. 驗收報告的說明裡不再有 Gate-only 段落，其餘必填內容不變。
- How I tried it: `git diff 3ac512b58 HEAD` on `acceptance-test-report.md`; searched the three plugins, root README and tests for `Gate-only`, excluding changelogs.
- What came back: the diff removes only the 8-line Gate-only section; no other line changed; the search found nothing. This report was written from the resulting template.
- Evidence: `loom-code/tests/test_acceptance_test_report_shape.py` (passed, see 10).

## 7. ship 的 CI 和交付說明比修改前短，並保留 agent 要遵守的內容：不自行建立背景監控、CI 失敗時的修復流程、交付前的查證指令、不能把未確認說成完成，以及 OpenCode 和 Antigravity 沒有已驗證的停止檢查。land.md 和 close-out.md 沒有改動。
- How I tried it: `wc -w`, diff and a full read of `ci.md` and `delivery.md`; diff of `land.md` and `close-out.md`.
- What came back:
  - `ci.md` 462 -> 373 words; `delivery.md` 460 -> 363 words.
  - No background monitoring: "Do not create a scheduler, daemon, persistent polling record, or restart recovery mechanism."
  - Repair flow: the two paragraphs from "CI is the external trust boundary" are unchanged.
  - Delivery check: the `delivery --goal published --intent ... --json` command is unchanged.
  - Unconfirmed: "Incomplete or unavailable evidence remains incomplete or unconfirmed, never success."
  - "OpenCode and Antigravity do not have verified termination enforcement" is unchanged.
  - `land.md` (645 words) and `close-out.md` (902 words): no diff.
- Evidence: `loom-code/tests/test_ship_station_text.py` (passed, see 10).

## 8. loom-code 的 skills 和 references 說明總字數比修改前（67,018 字）少，而且沒有在其中新增檔案、步驟或規則。
- How I tried it: `find loom-code/skills loom-code/references -name '*.md' -type f -print0 | xargs -0 cat | wc -w` at base and HEAD; `git diff --diff-filter=A`; read every changed line.
- What came back: 67018 -> 61147 words, 5,871 fewer. Files 104 -> 102. The only added files in the change are its own intent and plan. No step or new obligation was found in the diff; the short meanings for `timeout`, `host-unavailable`, `missing-input`, `transient-executor` and `reasoning-depth` are new wording for values the script already accepted.

## 9. loom-code 的 README 三種語言版本，內容和修改後的流程一致。
- How I tried it: read the CLI sections and the diff of `loom-code/README.md`, `README.ja.md` and `README.zh-TW.md`, and the matching root `README.md` passages; searched for remaining planning claims.
- What came back: all three say closing review reads the reviewer count through the checked consumer, that `contract` is a manual check no station runs, and that one station consumer exists. No README claims planning runs the compatibility check. All show 3.110.0, as do the four manifests and the root README.

## 10. 完整測試通過。
- How I tried it: ran only the test files that cover the lines above, not the complete suite:
  `python3 -m pytest -q -p no:cacheprovider loom-code/tests/test_dispatch_profile_contract.py loom-code/tests/test_dispatch_profile_resolver.py loom-code/tests/test_checked_readonly.py loom-code/tests/test_acceptance_test_report_shape.py loom-code/tests/test_ship_station_text.py loom-code/tests/test_write_plan_station_text.py loom-code/tests/test_loom_runtime_skill_commands.py loom-code/tests/test_legacy_contract_removed.py tests/test_skill_capability_boundaries.py tests/test_skill_folder_flatness.py`
- What came back: `329 passed in 8.49s`.
- The complete suite, `python3 scripts/run_package_tests.py --loom-family`, is executed by `finalize-review`, which refuses the attestation when it fails. Its result is not claimed here.

## Re-run on 2026-12-22, at 4074421cd19ca355cd88da3bf66c3269b9bd4ef7
Fix range `fa302315f..4074421cd`: one sentence added to `completed_redispatches`
in the four `dispatch-profile.md` files; nothing else changed. Fresh `git clone`;
`claude plugin validate loom-code`: `Validation passed`; the launcher ran from it.
Sections 1-10 above record the first run at 70fab00fc; this section supersedes
their numbers for the re-tested lines.

- 1: re-tested — original 1607 -> 874 words, each skill copy 1600 -> 867; the three copies share SHA-1 `0f5bfc584b89c1d9247d4a091c567e4fa16dad39`, and the original differs only in the plugin-root sentence. Full reread: the tier, effort, clamping and inheritance rules remain absent. The restored sentence is "The limit is two, but only `after-execution` enforces it: at 2, never dispatch this task again." Checked against the script:

  | count | `initial` | `host-rejection` | `after-execution` (failed, standard/medium) |
  |---|---|---|---|
  | 0, 1 | dispatch | dispatch | dispatch |
  | 2 | dispatch | dispatch | `execution-failed`, `no-legal-redispatch` |
  | 3 | exit 2 | exit 2 | exit 2 |

  The sentence is accurate, and it states a duty the script leaves to the agent on two of three events. It is not a restatement of a computed rule there, so the line holds.
- 2: re-tested — the same input file (same SHA-256) through the new clone: 14 accepted, the unknown field refused, output identical to the base output. All listed values equal the resolver constants in all four copies, and all seven triggers escalate. The inputs come from the first cold read; the tester had seen the script by this run, so this was not a second cold read.
- 3: re-tested — script SHA-256 is `fd5675b38b9c01617712ed93c85c9eaec6c195c170eca92c12582fc4b55b5347` at base and here; `cmp` of the 15 outputs: same as base.
- 4: carried over — the fix changes no planning or Codex text and no command.
- 5: carried over — the fix changes neither `reviewer-dispatch.md`, the closing-review entry nor the script.
- 6: carried over — the fix does not touch the report template.
- 7: carried over — the fix does not touch any ship file.
- 8: re-tested — 67018 -> 61211 words, 5,807 fewer; 104 -> 102 files; the only added files in the change are its own intent, plan, report and evidence. The restored limit was in the base text ("One task permits at most two completed redispatches"), so it is not a new rule.
- 9: carried over — the fix touches no README, and a search of the root and loom-code READMEs for the redispatch limit finds nothing.
- 10: re-tested — the same ten test files: `329 passed in 16.67s`. The complete suite is still left to `finalize-review`.

## Re-run on 2026-12-22 after a trunk sync, at 654eeda3d1e800dbebcefa96af7d3098bab57523
Delta since the last tested content: an attestation commit and the merge of
main 100217459 (loom-workflow git-memory). `git diff --stat daa7e1d44 654eeda3d -- loom-code`
is empty. Fresh `git clone`; `claude plugin validate loom-code`: `Validation
passed`; the launcher ran the dispatch resolver from it (exit with a decision).

- 1, 2, 3, 4, 5, 6, 7, 8: carried over — every file these lines name is under `loom-code/`, where the sync changed nothing.
- 9: re-tested — read the CLI sections of the three loom-code READMEs and the full root `README.md` diff against both parents. All three READMEs still name closing review as the one station consumer and `contract` as a manual check. Against daa7e1d44 the root README changes only the two loom-workflow version strings (5.39.0); against main 100217459 it changes only this change's loom-code passages. No conflict marker remains. loom-code shows 3.110.0 and loom-workflow 5.39.0 in the root table, the root sections, their own READMEs and their manifests.
- 10: re-tested — the ten test files of section 10 plus `loom-workflow/tests/scripts/test_release_metadata.py`: `344 passed in 12.85s`. The complete suite is still left to `finalize-review`.
