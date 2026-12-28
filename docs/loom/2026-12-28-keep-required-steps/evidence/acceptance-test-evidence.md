# Keep required steps — acceptance test evidence

Tried on 2026-12-28, in a clean copy of the project at 54fffce3e.

Three fresh-context testers split the lines (1-3, 4, 5-6). The first run was at 317f0a389. Lines 1, 2, 3 and 6 worked there, line 5 was `partly` and line 4 was `not verified`. Line 5's rule was fixed, and the user reconfirmed line 4 with a changed outcome. Main was then merged in (PR #287 had already carried this change's code there), and line 3 was `partly` at 3fddf022b because one sentence in `lenses.md` still limited acceptance testing for prose to "only when behavior changes". That sentence was fixed in 1a906bd33 and reworded in 54fffce3e, after the suite rejected its link to a sibling file. The sections below hold the later results. The complete package suite passed on 54fffce3e.

Shared by lines 1-3, in a fresh `git clone --no-hardlinks`:

```
python3 -m pytest -p no:cacheprovider -v -rs \
  loom-code/tests/test_selection_finalize.py::test_mechanical_verification_without_a_report_keeps_evidence_boundaries \
  loom-code/tests/test_selection_finalize.py::test_only_a_recorded_skip_finalizes_without_a_report \
  loom-code/tests/test_engineering_quality_contract.py::test_only_the_user_or_the_checker_exempts_acceptance_testing
11 passed in 24.51s   (no skips)
```

## 1. 沒有驗收報告、使用者沒有要求跳過，且變更不符合自動省略條件時，loom 拒絕產生審查證明，並說明缺少驗收報告。
- How I tried it: the shared test run, plus `finalize-review --check` for a change id with no report or recorded skip.
- What came back: `[executable]` passed: the real run and `--check` both exit 1 with one BLOCK line naming the missing report, its path and the remedy, before the suite starts and with no attestation written. `[date-form]`, `[other-step]`, `[comment]`, `[fence]` and `[other-section]` passed: a malformed or misplaced skip line does not excuse the report. The live check printed `BLOCK finalize.acceptance: the acceptance test report is missing: ... is not committed at HEAD; run independent acceptance testing and commit the report; if the user asked to skip it, commit that request as ... on its own line under the plan's Risks or the intent's Constraints`, exit 1.
- Evidence: the named tests above.

## 2. 使用者要求跳過驗收且已有紀錄，或變更符合自動省略條件時，沒有驗收報告仍可產生審查證明。
- How I tried it: the shared test run.
- What came back: `[intent]` and `[plan]` (recorded skip under Constraints or Risks) passed; `finalize-review` exits 0 with no report. `[no-intent]` and `[narrow]` passed; the attestation is written and validates, and in the narrow case `acceptance_status` is empty, so it claims no acceptance testing.
- Evidence: the named tests above.

## 3. loom 的規則和說明文件不再允許 agent 自行判斷是否省略獨立驗收。
- How I tried it: the wording test; a fresh reading of closing-review, build and ship, the three station summaries, the contract notes, PRINCIPLES item 2 and the READMEs in three languages; then the documented check on three cases (at 317f0a389; only the refusal's wording changed since). At 1a906bd33 the tester listed every sentence that mentions acceptance testing in the skills, agents, contract files, hooks, checker text, READMEs and root documents, in three languages, and read them.
- What came back: the wording test passed. `acceptance.md` settles the case directly: "Never omit it on your own judgement, even when tests already cover every Acceptance line." The documented check listed `finalize.acceptance` for this change and for a scratch branch adding a `.py` file, and did not for a scratch branch adding one documentation file. The `lenses.md` row now reads "unless the user skipped it or the checker exempts the change, independent acceptance testing". No remaining sentence lets an agent or reviewer decide whether testing is needed.
- Evidence: `loom-code/skills/closing-review/references/acceptance.md`; the named wording test, which matches known phrasings only.

## 4. 在 agy 上，每次對話壓縮後，最晚在第二次模型呼叫收到流程說明，而且每次壓縮只附上一次；沒有壓縮時不重複附上。
- How I tried it: a logging hook recorded every PreInvocation call of a live agy 1.6.4 conversation with one manual `/compact`. The 13 logged states were replayed in order through the clone's real `hooks.json` command, with the transcript cut to what agy had written by each call. The same states were replayed without the checkpoint, and three further compactions were added with synthetic steps in the order seen live.
- What came back:

| Case | Model call | Injected |
|---|---|---|
| Live states | opening call | 1 |
| Live states | later calls before the compaction | 0 each |
| Live states | first call after `/compact`, checkpoint not yet visible | 0 |
| Live states | second call after `/compact`, checkpoint visible | 1 |
| Live states | next two calls | 0 each |
| No compaction | opening call, then 12 more | 1, then 0 each |
| Three further compactions | second call after each | 1 each, otherwise 0 |

- Evidence: 69 tests in `test_agy_adapter.py` and `test_adversarial_agy_adapter.py` passed, none skipped, including `test_each_new_checkpoint_injects_session_context_once` and `test_later_invocations_inject_nothing`.
- Limits: loom's own hook has not run inside agy through a compaction; the live log covers one manual compaction on one agy version. One earlier transcript shows the same order for a compaction in the middle of a turn. The `agy plugin install` step was not run.

## 5. 為進行中的 loom 變更使用 `goal-create` 時，目標列出從目前位置到使用者已同意終點的剩餘步驟；沒有同意合併時，終點是等待合併的 PR。
- How I tried it: seven fresh agents each drafted one goal at 2ad97d17d from the clone's skill text, without the expected result, and stopped before activation. The `goal-create` folder has the same git tree id at 54fffce3e.
- What came back:

| Situation | Steps listed | End |
|---|---|---|
| Intent only; merge agreed | write-plan, build, closing-review, ship | merged into `main` |
| Intent only; merge not mentioned | write-plan, build, closing-review, ship | open PR waiting for merge |
| Plan and 1 of 2 tasks committed; position not given | build, closing-review, ship | open PR waiting for merge |
| As above, with two skips | build, closing-review, ship; neither skipped part is a step | open PR waiting for merge |
| Product change, no spec; merge not mentioned | write-spec, write-plan, build, closing-review, ship | open PR waiting for merge |
| This change | build (end checks only), closing-review, ship | merged |
| Product change, unconfirmed draft spec; merge agreed | write-spec, write-plan, build, closing-review, ship | merged into `main` |

- Evidence: `goal_lint.py` exited 0 on every saved goal; `test_goal_shape.py` 5 passed (it checks the rule's wording only).
- Limits: each situation was drafted once, by Claude agents only, and no goal was activated.

## 6. 目標和進行中的 loom 變更無關時，`goal-create` 不加入 loom 步驟。
- How I tried it: one fresh agent drafted a goal for an unrelated benchmark report in a project with an active product change and no spec.
- What came back: the goal covers only the report and its measurements and names no Loom step or skill. It states that the active change is not part of the goal.
- Evidence: a text search of the saved goal for Loom skill names, adversary and acceptance testing found nothing; `goal_lint.py` exited 0.

## Constraint: attestations already committed stay valid
- How I tried it: a read-only script called the checker's `verification_status` for every committed attestation without an acceptance report, once with this change's checker and once with the one at 926245e05.
- When: at 767274f69; carried over, because only the refusal's wording changed in the checker since.
- What came back: both gave 64 total, 54 valid and 10 stale, with the same records and reasons; no reason cites a missing report.
