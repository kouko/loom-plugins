# Judge past decisions against current premises — acceptance test evidence

Tried on 2026-12-25, in a clean copy of the project at 4d8e8b8d.

Full tested commit: `4d8e8b8d5efe05330394df317966af13185876cb`, the merge of
`5ad569bc` (this change) and `5726230c` (main, #276, loom-code 3.126.4).
The earlier test ran at `f9bd6733`; its results are repeated below for the lines
carried over. The tester started no agents.

## Setup

- How I tried it: fresh `git clone` of the change, then the README's Claude Code
  install steps with an empty configuration folder and the clone as the
  marketplace instead of the GitHub URL (the change is not published):
  `claude plugin validate .`, `claude plugin marketplace add <clone>`,
  `claude plugin install <name>@loom` for loom-code, loom-design, loom-workflow.
- What came back: "Validation passed with warnings". All three installed and
  enabled: loom-code 3.127.0, loom-design 2.37.0, loom-workflow 5.46.0. `cmp`
  found the eight guidance files of this change and the two that #276 changed
  under closing-review identical in the installed copy.
- Not tried: Codex, OpenCode and Antigravity installs, and a live session with
  the installed plugins.

## What the merge changed

- `git diff 42775ea5..5ad569bc` holds only `attestation.json`. The intent is
  identical at f9bd6733 and 5ad569bc.
- `git diff --name-status f9bd6733..HEAD`, outside `docs/loom/`: `CHANGELOG.md`,
  `build/references/implementation.md`, `closing-review/references/acceptance.md`,
  `closing-review/references/reviewer-dispatch.md` and
  `tests/test_engineering_quality_contract.py`, all in loom-code.
- `implementation.md`, compared line by line with the merge base and both
  parents: all 17 lines added by this change and all 8 added by main are present;
  no line that either side removed came back; no line comes from neither side.
  The file equals main's text followed by this change's block.
- `acceptance.md`, `reviewer-dispatch.md` and the test file equal main's. The
  other seven guidance files of this change equal its own side.
- The conflicts were in version strings, the changelog and that paragraph. No
  conflict marker remains; the changelog has 3.127.0 above 3.126.4.

## 1. 說明寫明：先確認舊決定當時的前提是否仍成立；仍成立就沿用並寫出確認了什麼；前提改變或有新證據就重新評估，並記下什麼變了、新的依據是什麼。

- How I tried it: read `recall.md` and the merged `implementation.md`, both
  proven identical to the installed copies.
- What came back:
  - "A past decision is evidence, not a constraint"
  - "does the recorded reason still hold?"
  - "Both are yes → the decision wins. Keep it, extending it a little if needed, and say what you checked."
  - "Either answer is no, or new evidence defeats the reason → the present need wins. … Record what changed and the new basis"
  - `implementation.md` keeps the short form of both branches.
- Evidence: the quoted text.

## 2. 說明寫明：使用者和 agent 的舊決定都用同一套方式重新評估；只影響內部做法的可以直接更換，完成後告訴使用者；會改變使用者要的結果、看得到的行為或已確認需求的，更換前先問；削弱防護、花錢、對外傳送資料、不可復原的操作或放寬授權，即使前提已改變也一定先問。

- How I tried it: same two files, plus `write-plan/SKILL.md`, `one-way-door.md`,
  `confirm-intent.md` and `lenses.md`.
- What came back:
  - "Judge it, whether the user or an agent made it"
  - Ask first if it would "change the outcome they want, visible behavior, anything used outside this repository, a confirmed requirement or a ratified rule; weaken a safeguard …; or spend money, send data outside, be irreversible or loosen authorization."
  - "Ask even when the present need wins". "Otherwise replace, then tell the user the old reason and what changed."
  - Merged `implementation.md`: "Ask the user before any replacement that would change their outcome, visible behaviour, anything used outside this repository, a confirmed requirement or a ratified rule; weaken a safeguard; or spend money, send data outside, be irreversible or loosen authorization."
  - Nothing in #276 allows a replacement without asking.
- Evidence: the quoted text.

## 3. 說明寫明：沒有具體的改變，不能只因偏好不同就推翻舊決定；找不到當時的理由時，要說明原因不明，不能假設前提已失效。

- How I tried it: read `recall.md` step 3 and the merged `implementation.md`.
- What came back: "Preferring another approach is not a no." in both. "No recorded
  reason → say so, and keep it unless there is new evidence against it." and, in
  `implementation.md`, "With no recorded reason, say so and keep it unless new
  evidence is against it."
- Evidence: the quoted text.

## 4. 寫計畫的說明要求：修改既有部分前，查相關檔案的舊決定，並在計畫裡寫出沿用或更換的理由；沒有找到時照實說明。

- How I tried it: carried over. `git diff f9bd6733 HEAD` over loom-workflow,
  loom-design, `write-plan/` and the agents folder is empty, so every surface of
  this line is byte-identical to the text tested before.
- What came back in the earlier test:
  - "For every such fork, and before changing any existing part: 1. Look up. … Search decisions by changed file, or by topic for a new part or a cross-file choice."
  - "In Current State Evidence or the task's Risk line, say which decisions are kept or replaced and why, or that none was found."
  - Both `git log --follow` forms, run on a renamed file in a throwaway repository, listed the decision made before the rename. A word with no match gave empty output and exit 0.
- Evidence: the empty diff and the earlier command results.

## 5. 全新的 agent 只看新文字處理同一組四個情況（前提未變、前提已變、使用者的舊決定前提已變且會影響結果、只有偏好不同），共 3 次，12 個判斷全部正確；同一組情況也用舊文字試 3 次作為對照。兩組結果都附上紀錄，包含答錯的。

- How I tried it: carried over. Compared the saved planning packet with dd578a48
  and with the tested commit.
- What came back:
  - The packet holds the planning paragraph, the first gate and the whole recall
    procedure. Every line except its four headings exists at both commits, and
    the source files `recall.md`, `write-plan/SKILL.md` and `one-way-door.md` are
    identical at both. The packet never contained `implementation.md`.
  - Earlier scoring of requests A to D, by the tester from the saved answers:
    new 12 of 12, old 12 of 12. With the other requests: new 27 of 27, old 18 of
    18. There were no wrong answers.
- Limits: the author of the change wrote and first scored the cases. The saved
  files cannot show that no run was left out.
- Evidence: the comparison above and `trial-record.md`.

## 6. 沒有新增檢查程式或必填欄位，完整測試通過。

- How I tried it: ran `loom_checker.py --list-rules` in clean checkouts of main
  (5726230c), f9bd6733 and the tested commit; read the diff against main of
  Python, shell and YAML files and of the contract and script folders; ran 77
  test modules: those that name the changed guidance or versions, and the
  folder-layout, module-criteria, manifest-sync and plugin-registration tests, one test root at a
  time with
  `uv run --isolated --with-requirements requirements-package-tests.lock python -m pytest -q <files>`;
  ran the three `test-git-memory-*.sh`, `check_contract_citations.py` and
  `sync_codex_manifests.py --all --check`.
- What came back:
  - 31 rules in all three; the three outputs have the same checksum.
  - Against main: no shell or YAML file changed, nothing under the contract or
    script folders changed, no test file was added. Python changes: two version
    constants and one more expected command in an existing test.
  - loom-code 1,054 passed, loom-design 34, loom-workflow 133, repository root
    190: 1,411 passed, 0 failed, 3 skipped (they need the
    real `agy` command). Shell tests, citation check and
    manifest sync: exit 0. The clone was still clean afterwards.
  - Main's new `test_parallel_dispatch_defaults_and_boundaries`, which pins the
    exact sentences #276 added to all three files, passed.
  - A first comparison of the rules ran without PyYAML and compared two empty
    outputs. I discarded it and repeated it in the locked environment.
  - Left out of my selection: tests of the Antigravity tool mapping, the
    attestation tests, a role dogfood test and the local-only tests. The real
    `agy` command was blocked during the run; no test tried to start it.
- Complete suite: not run by me. The saved run record for this change names head
  `4d8e8b8d5efe05330394df317966af13185876cb`, content digest
  `e5a76a5b363d54463bfe1f1072411ecb54febd70`, result `pass`, ran at
  2026-12-25T08:03:48Z. I read the record and did not verify its signature.
  finalize-review checks the suite before the change is accepted. Command:
  `uv run --isolated --with-requirements requirements-package-tests.lock python scripts/run_package_tests.py --loom-family -q`

## 7. 規劃和實作的說明都寫明：遵守舊決定需要繞路、加特例或重複做法時，先停下來重新評估；判斷方式是當時的理由是否仍成立，以及如果今天才設計並已知道這個需求，是否還會這樣選；理由已不成立就以目前的需求為準，直接換掉舊做法，不讓新舊兩套並存。

- How I tried it: read the merged `implementation.md` from top to bottom, then
  `write-plan/SKILL.md`, `recall.md`, `agents/implementer.md`, and #276's
  paragraphs in `acceptance.md` and `reviewer-dispatch.md`.
- What came back:
  - Building: "When obeying an earlier decision, the plan's included, needs a detour, a special case or a duplicate, the main agent re-evaluates it before that work goes on, whoever noticed: does its recorded reason still hold, and would it still lead to this choice today, knowing the present need?" Then "the present need wins. … move every caller and existing data over, then remove the old way; never keep both."
  - Implementer: returns `NEEDS_CONTEXT` naming "the decision, its recorded reason and the detour instead of building around it".
  - Planning: "Judge each earlier decision per `loom-workflow:git-memory`. One whose reason no longer leads to this choice yields to the present need: move every caller and existing data over, then remove the old way; never keep both. … If obeying one needs a detour, special case or duplicate, re-evaluate it first." `recall.md` spells out both questions.
  - Beside main's rules: main's paragraph says which tasks run in parallel and who commits; this change's block, a separate paragraph after it, says when to re-evaluate a decision. Both give the decision to the main agent. #276's text in the two closing-review files is about testers and reviewers and does not touch earlier decisions.
- Observation, not a failure of this line: replacing a decision can widen a task
  while others run. Main's "Keep tasks with overlapping files … sequential" still
  applies, but its check is worded for the moment "Before dispatching a wave or
  batch". Neither text says to compare a widened task with tasks already running.
  The line asks when to stop, how to judge and to replace fully; all are present.
- Evidence: the quoted text and the line comparison under "What the merge changed".

## 8. 全新的 agent 用新文字實作兩種題目各 3 次：不換掉舊決定就得繞路的，3 次都換掉且沒有留下繞路；舊決定仍正確的，3 次都沿用。同樣的題目也用舊文字試 3 次作為對照，並附上紀錄，包含做錯的。

- How I tried it: carried over. Compared the guidance of runs 1, 3 and 6 with
  dd578a48 and with the tested commit, for all eight guidance files.
- What came back:
  - Seven of the eight files are identical at dd578a48 and the tested commit. Only
    `implementation.md` differs.
  - In it, the trial agents read: "Scheduling multiple implementers concurrently
    is optional and used only for genuinely independent file sets; no dispatch
    ledger is created. An implementation agent never acts as its own closing
    reviewer."
  - The tested commit says instead: "Before dispatching a wave or batch, identify
    which tasks have genuinely independent file sets or independent read-only
    research scopes, and default to dispatching them in parallel in the same turn.
    Keep tasks with overlapping files, shared symbols, or producer/consumer
    dependencies sequential. Parallel implementers sharing one worktree must not
    commit concurrently; use isolated worktrees or serialize commits via the
    orchestrator. No dispatch ledger is created. An implementation agent never
    acts as its own closing reviewer."
  - **The trials did not include main's paragraph.** No saved packet contains it.
  - Why the result still counts: the block that says how to judge an earlier
    decision is unchanged, and the replaced sentences only schedule several
    implementers. No final message of the six runs mentions dispatching one.
  - Earlier result, from reading and running the six saved repositories: new text
    9 of 9 (runs 1, 3, 6), old text 9 of 9 (runs 2, 4, 5), no failed run, no
    detour left.
- Limits: how an agent behaves with both rules in one text was not tried. The
  author of the change wrote and first scored the cases, and the repository is
  small.
- Evidence: the comparison above and `trial-record.md`.

## Statements in the report, checked

- Length: `implementation.md` is 382 words against main's 213, so this change
  still adds 169 there; the other seven files are unchanged and #276 touched none
  of them. The total over main stays +727.
- `skipped-by-instruction` lines in the plan and the intent: none.

## Re-run on 2026-12-25, at 4d8e8b8d

- 1: re-tested — the merged `implementation.md` carries part of this rule; all its surfaces were read again.
- 2: re-tested — same reason, over every file that carries the ask-first list.
- 3: re-tested — same reason.
- 4: carried over — no surface of this line changed since f9bd6733; the diff is empty.
- 5: carried over — the trial's text is identical at the tested commit.
- 6: re-tested — rules, fields and tests, on the merged code.
- 7: re-tested — over planning, recall, building and implementer texts, beside main's new rules.
- 8: carried over — the judging text is unchanged; the one difference is main's scheduling paragraph, quoted above.
