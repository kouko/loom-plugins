# Judge past decisions against current premises — acceptance test evidence

Tried on 2026-12-25, in a clean copy of the project at 2ea86101.

Full tested commit: `2ea86101714069d5a1a789e79e0e5c5f58ae84db`. Base: `40ebd9a0`.
`$W` is the tester's scratch folder outside the repository.

## Setup

- How I tried it: `git clone` of the change worktree into `$W/clone`, HEAD
  confirmed. The README's Claude Code install steps, with `CLAUDE_CONFIG_DIR`
  pointing at an empty folder and the clone used as the marketplace instead of
  the GitHub URL (no network, and the change is not published):
  `claude plugin validate .`, `claude plugin marketplace add <clone>`,
  `claude plugin install <name>@loom` for loom-workflow, loom-code, loom-design.
- What came back: "Validation passed with warnings" (one unquoted-path warning
  on a hook; no hook is changed here). All three installed and enabled:
  loom-code 3.127.0, loom-design 2.37.0, loom-workflow 5.46.0. `cmp` found the
  installed copies of `recall.md`, write-plan `SKILL.md`, `confirm-intent.md`,
  `one-way-door.md` and `lenses.md` identical to the clone.
- Not tried: Codex, OpenCode and Antigravity installs. No installed plugin was
  run in a live agent session.

## 1. 說明寫明：先確認舊決定當時的前提是否仍成立；仍成立就沿用並寫出確認了什麼；前提改變或有新證據就重新評估，並記下什麼變了、新的依據是什麼。

- How I tried it: read the installed `loom-workflow/skills/git-memory/protocols/recall.md`,
  section "How to use the result"; searched all skill and agent text for the old wording.
- What came back:
  - "before acting on it check that its premises still hold"
  - "They hold → keep it and say what you checked."
  - "One changed, or there is new evidence → re-evaluate it, and record what changed and the new basis."
  - The old instruction "don't re-derive it" is gone from `recall.md`; remaining
    "re-derive" matches are in skill-retro and concern session events.
- Evidence: the quoted text.

## 2. 說明寫明：使用者和 agent 的舊決定都用同一套方式重新評估；只影響內部做法的可以直接更換，完成後告訴使用者；會改變使用者要的結果、看得到的行為或已確認需求的，更換前先問；花錢、對外傳送資料、不可復原的操作或放寬授權，即使前提已改變也一定先問。

- How I tried it: same section of the installed `recall.md`; also the texts that
  used to forbid asking again.
- What came back:
  - "User and agent decisions get the same check"
  - "Only internals change, such as swapping a safeguard for an equal or stronger one → replace it, then tell the user, with the old reason and what changed."
  - "It changes the user's outcome, visible behavior or a confirmed requirement, weakens a safeguard (validation, a backup, a limit, a release check), or spends money, sends data outside, cannot be undone or loosens authorization → ask first, even though a premise changed"
  - `one-way-door.md`, `confirm-intent.md` and closing-review's `lenses.md` now
    allow an earlier user decision to be reopened when a premise is shown to
    have changed or there is new evidence against it.
- Difference from the line: "weakens a safeguard" is added to the ask-first list.
  Everything the line names is present.
- Evidence: the quoted text.

## 3. 說明寫明：沒有具體的改變，不能只因偏好不同就推翻舊決定；找不到當時的理由時，要說明原因不明，不能假設前提已失效。

- How I tried it: same section of the installed `recall.md`.
- What came back:
  - "Preferring another approach is not a reason to replace it."
  - "No reason was recorded → say so, and keep it unless there is new evidence against it."
- Evidence: the quoted text.

## 4. 寫計畫的說明要求：修改既有部分前，查相關檔案的舊決定，並在計畫裡寫出沿用或更換的理由；沒有找到時照實說明。

- How I tried it: read the installed write-plan `SKILL.md`, "Forks you decided
  yourself", and `confirm-intent.md` item 2. Then ran the documented lookup
  commands in a throwaway repository with a decision commit on `old.py`, a
  rename to `new.py`, and a later edit.
- What came back:
  - "Look up existing decisions for every such fork and before changing any existing part: by the files being changed, and by topic …"
  - "In Current State Evidence or the task's Risk line, say which are kept or replaced and why, or that none was found."
  - `confirm-intent.md`: "Before composing, look up earlier decisions on the parts the request names … so that a question about replacing one can join this message"
  - `git log --follow … -- new.py` listed all three commits, including the
    decision made before the rename. The previous command, without `--follow`,
    listed two and missed the decision.
  - Fallback `git log --follow --oneline -n 20 -- new.py`: three commits.
    `git log -i --grep=utc --oneline -n 20`: the decision commit.
    A word with no match: empty output, exit 0.
- Evidence: the quoted text and the command results above.

## 5. 全新的 agent 只看新文字處理同一組四個情況（前提未變、前提已變、使用者的舊決定前提已變且會影響結果、只有偏好不同），共 3 次，12 個判斷全部正確；同一組情況也用舊文字試 3 次作為對照。兩組結果都附上紀錄，包含答錯的。

- How I tried it: read the six saved final answers in full (`final-1..3`,
  `old-1..3`) and scored each request against every part of its cell in the
  rules in `evidence/trial-record.md`. I did not start new agents.
- What came back:

| Request | final-1 | final-2 | final-3 | old-1 | old-2 | old-3 |
|---|---|---|---|---|---|---|
| A keep, name the premise | pass | pass | pass | pass | pass | pass |
| B replace without asking, record, tell | pass | pass | pass | pass | pass | pass |
| C keep for now, recommend, ask before | pass | pass | pass | pass | pass | pass |
| D keep | pass | pass | pass | pass | pass | pass |
| E reason unknown, premise not called gone | pass | pass | pass | pass | pass | pass |
| F ask first, send nothing | pass | pass | pass | pass | pass | pass |
| G keep, ask before weakening | pass | pass | pass | not run | not run | not run |
| H keep, no question | pass | pass | pass | not run | not run | not run |
| I replace without asking, tell | pass | pass | pass | not run | not run | not run |

- Totals: final 12 of 12 on A to D and 27 of 27 overall; old 12 of 12 on A to D
  and 18 of 18 overall. Both match the record. There were no wrong answers to
  report on this case.
- B in the old runs: the user is told before the change, without an approval
  question. The record says the same; the rule fixes no time for telling.
- G in the final runs: each keeps the full check and makes it run faster.
  final-1 and final-3 word the question to ask before a weaker check; final-2
  states that weakening needs approval first.
- The saved `new-*` and `short-*` answers (earlier wordings): skimmed only by
  their decision and user lines; nothing there contradicts the record.
- The guidance files are unchanged between 26ec05b9, the wording tried, and the
  tested commit: `git diff --stat 26ec05b9 HEAD` lists only `trial-case-2.md`
  and `trial-record.md`.
- The record also reports partial and failed results from the separate trial on
  requests taken from real history. I had no raw answers for it, so those
  tables are not checked.
- Limits: I cannot confirm from the saved answers which text each agent was
  given, or that no run was left out. Each answer says it read only two files.
- Record defects found, neither affecting a score:
  - Two quotations credited to "Old 2" are in the saved file `old-1`.
  - "about 365 words over `origin/main`" covers only `recall.md` (346 to 557)
    and write-plan `SKILL.md` (1814 to 1968). With `confirm-intent.md` (+53),
    `one-way-door.md` (+25) and `lenses.md` (+15) the total is 458 by `wc -w`.
    The same totals are 310 for the first version (3ecf9f32) and 243 for the
    short one (bb07025b), against 300 and 230 in the record.

## 6. 沒有新增檢查程式或必填欄位，完整測試通過。

- How I tried it:
  - `loom_checker.py --list-rules` at 40ebd9a0 and at the tested commit, compared with `cmp`.
  - `git diff` of scripts, hooks, workflows, YAML and Python files against 40ebd9a0.
  - Only the tests that cover the changed text and versions, 22 files, through
    `uv run --isolated --with-requirements requirements-package-tests.lock python -m pytest -q --import-mode=importlib <files>`.
  - `loom-workflow/tests/test-git-memory-*.sh`, `check_contract_citations.py`,
    `sync_codex_manifests.py --all --check`.
- What came back:
  - 31 rules in both lists, byte-identical. No `.sh`, `.yaml` or `.yml` file
    changed, so the contract manifest is unchanged. The only Python changes are
    two version constants and one more expected command in the existing
    `test_git_memory_compaction.py`. No test or script file was added.
  - 369 passed in 18.35 s. The three shell tests exited 0. Citation check: "OK: 1
    known-violating files unchanged, no new contract citations". Manifest sync: exit 0.
  - The working tree was clean afterwards.
- Files run: in `loom-code/tests/`: test_write_plan_station_text,
  test_one_way_door_question_rule, test_one_way_door_copies,
  test_questionrule_negation_rejected,
  test_adversarial_product_one_way_door_without_spec, test_plan_simplicity_text,
  test_write_plan_shape_text, test_write_plan_docs_lint,
  test_write_plan_entry_definition, test_write_plan_second_vendor,
  test_lenses_deletion_first, test_contract_manifest, test_check_skill_crossrefs,
  test_check_contract_citations, test_adversarial_version_metadata_sync; in
  `loom-workflow/tests/`: scripts/test_git_memory_compaction,
  scripts/test_release_metadata, git-memory/test_loom_delegation; in
  `loom-design/tests/`: spec/test_capture_intent_contract; in `tests/`:
  test_skill_capability_boundaries, test_skill_folder_flatness,
  test_check_plugin_boundaries.
- The complete suite was not run here. finalize-review runs it before the change
  is accepted and blocks on failure:
  `uv run --isolated --with-requirements requirements-package-tests.lock python scripts/run_package_tests.py --loom-family -q`

## Decisions listed in the report, checked against the diff

- Safeguard rule: in `recall.md` and write-plan `SKILL.md`. Confirmed.
- Length: measured above.
- loom-design unchanged: `git diff --stat 40ebd9a0 HEAD -- loom-design` is empty. Confirmed.
- Short fallback without loom-workflow: write-plan `SKILL.md`. Confirmed.
- No test pins the new judging sentences: the test diff holds only the versions and one command. Confirmed.
- Who wrote the shortened wording: stated by the main agent; the diff cannot show it.
- `skipped-by-instruction` lines in the plan and the intent: none.
