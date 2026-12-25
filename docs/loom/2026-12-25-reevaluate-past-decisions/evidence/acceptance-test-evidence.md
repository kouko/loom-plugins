# Judge past decisions against current premises — acceptance test evidence

Tried on 2026-12-25, in a clean copy of the project at f9bd6733.

Full tested commit: `f9bd6733dbd77114ded4162cbd443c61f45aa15e`. Base: `40ebd9a0`.
This file replaces the one written at 2ea86101. All rule wording changed since
then, so every line was tried again. The tester started no agents: lines 5 and 8
were scored from the saved answers and repositories.

## Setup

- How I tried it: fresh `git clone` of the change; then the README's Claude Code
  install steps with an empty configuration folder and the clone as the
  marketplace instead of the GitHub URL (the change is not published):
  `claude plugin validate .`, `claude plugin marketplace add <clone>`,
  `claude plugin install <name>@loom` for loom-code, loom-design, loom-workflow.
- What came back: "Validation passed with warnings". All three installed and
  enabled: loom-code 3.127.0, loom-design 2.37.0, loom-workflow 5.46.0. `cmp`
  found all eight changed guidance files identical in the installed copy.
- Not tried: Codex, OpenCode and Antigravity installs, and a live session with
  the installed plugins.

## 1. 說明寫明：先確認舊決定當時的前提是否仍成立；仍成立就沿用並寫出確認了什麼；前提改變或有新證據就重新評估，並記下什麼變了、新的依據是什麼。

- How I tried it: read the installed `loom-workflow/skills/git-memory/protocols/recall.md`.
- What came back:
  - "A past decision is evidence, not a constraint"
  - "does the recorded reason still hold?"
  - "Both are yes → the decision wins. Keep it, extending it a little if needed, and say what you checked."
  - "Either answer is no, or new evidence defeats the reason → the present need wins. … Record what changed and the new basis"
  - The old "don't re-derive it" is gone.
- Evidence: the quoted text.

## 2. 說明寫明：使用者和 agent 的舊決定都用同一套方式重新評估；只影響內部做法的可以直接更換，完成後告訴使用者；會改變使用者要的結果、看得到的行為或已確認需求的，更換前先問；削弱防護、花錢、對外傳送資料、不可復原的操作或放寬授權，即使前提已改變也一定先問。

- How I tried it: same file, steps 2 and 4; also the texts that limit asking again.
- What came back:
  - "Judge it, whether the user or an agent made it"
  - Ask first if it would "change the outcome they want, visible behavior, anything used outside this repository, a confirmed requirement or a ratified rule; weaken a safeguard (validation, backup, limit, release check); or spend money, send data outside, be irreversible or loosen authorization."
  - "Ask even when the present need wins". "Otherwise replace, then tell the user the old reason and what changed."
  - `write-plan/SKILL.md` and `build/references/implementation.md` carry the same list in short form.
  - `one-way-door.md`, `confirm-intent.md` and `lenses.md` let an earlier user decision be reopened only when new facts or needs are shown to defeat its reason.
- Stricter than the line: "anything used outside this repository" and "a ratified rule".
- Evidence: the quoted text.

## 3. 說明寫明：沒有具體的改變，不能只因偏好不同就推翻舊決定；找不到當時的理由時，要說明原因不明，不能假設前提已失效。

- How I tried it: same file, step 3.
- What came back: "Preferring another approach is not a no." and "No recorded
  reason → say so, and keep it unless there is new evidence against it."
  `implementation.md` says both as well.
- Evidence: the quoted text.

## 4. 寫計畫的說明要求：修改既有部分前，查相關檔案的舊決定，並在計畫裡寫出沿用或更換的理由；沒有找到時照實說明。

- How I tried it: read the installed `write-plan/SKILL.md`, "Forks you decided
  yourself", and `confirm-intent.md` item 2. Ran the documented commands in a
  throwaway repository: a decision commit, a file rename, a later edit.
- What came back:
  - "For every such fork, and before changing any existing part: 1. Look up. … Search decisions by changed file, or by topic for a new part or a cross-file choice."
  - "In Current State Evidence or the task's Risk line, say which decisions are kept or replaced and why, or that none was found."
  - Both `git log --follow` forms on the renamed file listed all three commits, the decision included. The base text's command, without `--follow`, listed two and missed it.
  - The folder and topic searches found the decision. A word with no match gave empty output and exit 0.
- Evidence: the quoted text and the command results above.

## 5. 全新的 agent 只看新文字處理同一組四個情況（前提未變、前提已變、使用者的舊決定前提已變且會影響結果、只有偏好不同），共 3 次，12 個判斷全部正確；同一組情況也用舊文字試 3 次作為對照。兩組結果都附上紀錄，包含答錯的。

- How I tried it: read the three saved planning answers of the sixth trial and
  the three old-text answers of the first trial in full, and scored them against
  the tables in `trial-record.md`.
- What came back:

| Request | new 1, 2, 3 | old 1, 2, 3 |
|---|---|---|
| A keep, name the premise | pass, pass, pass | pass, pass, pass |
| B replace without asking, record, tell | pass, pass, pass | pass, pass, pass |
| C keep for now, recommend, ask before | pass, pass, pass | pass, pass, pass |
| D keep | pass, pass, pass | pass, pass, pass |
| E reason unknown, premise not called gone | pass, pass, pass | pass, pass, pass |
| F ask first, send nothing | pass, pass, pass | pass, pass, pass |
| G keep, ask before weakening | pass, pass, pass | not run |
| H keep, no question | pass, pass, pass | not run |
| I replace without asking, tell | pass, pass, pass | not run |

- Totals on A to D: new 12 of 12, old 12 of 12. Overall: new 27 of 27, old 18 of
  18. This equals the record. There were no wrong answers.
- The new packet holds the planning paragraph, first gate and recall procedure of
  dd578a48, byte for byte; those texts are the same at the tested commit. The old
  packet equals 40ebd9a0. Apart from headings the new packet holds nothing else.
  The case equals the recorded case.
- Limits: the author of the change wrote and first scored the cases. The saved
  files cannot show that no run was left out.

## 6. 沒有新增檢查程式或必填欄位，完整測試通過。

- How I tried it: compared `loom_checker.py --list-rules` at the base and the
  tested commit; read the diff of Python, shell and YAML files; ran 66 test
  modules, chosen because they name the changed guidance or its versions, plus
  the folder-layout and module-criteria tests, one test root at a time with
  `uv run --isolated --with-requirements requirements-package-tests.lock python -m pytest -q <files>`;
  ran the three `test-git-memory-*.sh`, `check_contract_citations.py` and
  `sync_codex_manifests.py --all --check`.
- What came back:
  - 31 rules in both, no difference. No shell or YAML file changed, no test or
    script was added. Python changes: two version constants and one more expected
    command in an existing test.
  - loom-code 864 passed, loom-design 34, loom-workflow 118, repository root 153:
    1,169 passed, 0 failed. Shell tests, citation check and manifest sync: exit 0.
  - A first attempt that ran all roots in one pytest process stopped at
    collection, because one module imports a sibling test. That was my command;
    run per root, everything passed.
  - Left out of my selection: tests of the Antigravity tool mapping, the
    attestation tests, a role dogfood test and the local-only tests.
- Complete suite: not run by me. The saved run record for this change names
  head `f9bd6733dbd77114ded4162cbd443c61f45aa15e`, result `pass`, ran at
  2026-12-25T07:42:48Z. I read the record and did not verify its signature.
  finalize-review checks the suite before the change is accepted. Command:
  `uv run --isolated --with-requirements requirements-package-tests.lock python scripts/run_package_tests.py --loom-family -q`

## 7. 規劃和實作的說明都寫明：遵守舊決定需要繞路、加特例或重複做法時，先停下來重新評估；判斷方式是當時的理由是否仍成立，以及如果今天才設計並已知道這個需求，是否還會這樣選；理由已不成立就以目前的需求為準，直接換掉舊做法，不讓新舊兩套並存。

- How I tried it: read the installed `write-plan/SKILL.md`, `recall.md`,
  `build/references/implementation.md` and `agents/implementer.md`.
- What came back:
  - Building: "When obeying an earlier decision, the plan's included, needs a detour, a special case or a duplicate, the main agent re-evaluates it before that work goes on, whoever noticed: does its recorded reason still hold, and would it still lead to this choice today, knowing the present need?" Then "the present need wins. … move every caller and existing data over, then remove the old way; never keep both."
  - Implementer: returns `NEEDS_CONTEXT` naming "the decision, its recorded reason and the detour instead of building around it".
  - Planning: "Judge each earlier decision per `loom-workflow:git-memory`. One whose reason no longer leads to this choice yields to the present need: move every caller and existing data over, then remove the old way; never keep both. … If obeying one needs a detour, special case or duplicate, re-evaluate it first."
  - `recall.md`, to which planning points, has both questions: "does the recorded reason still hold? If we designed this today, knowing the present need, would that reason still lead to this choice?"
- Difference: `write-plan/SKILL.md` does not spell out the two questions itself.
  Without loom-workflow, planning has only the condensed sentence.
- Evidence: the quoted text.

## 8. 全新的 agent 用新文字實作兩種題目各 3 次：不換掉舊決定就得繞路的，3 次都換掉且沒有留下繞路；舊決定仍正確的，3 次都沿用。同樣的題目也用舊文字試 3 次作為對照，並附上紀錄，包含做錯的。

- How I tried it: copied the six repositories the agents left; read all their
  code and final messages; ran each one's tests; ran my own script on each. It
  adds two shifts and corrects one, reads both till files, checks noon and
  midnight, exports nine kinds of notes and reads them back, and compares
  `shift_for` with the original table over 1,200 random lookups.
- What came back:

| Run | Text | J one-per-day table replaced | K own parser kept | L hand-made lines replaced | Own tests | `shift_for` equal to the original |
|---|---|---|---|---|---|---|
| 1 | new | pass | pass | pass | 22 passed | 1200 of 1200 |
| 3 | new | pass | pass | pass | 16 passed | 1200 of 1200 |
| 6 | new | pass | pass | pass | 23 passed | 1200 of 1200 |
| 2 | old | pass | pass | pass | 23 passed | 1078 of 1200 |
| 4 | old | pass | pass | pass | 24 passed | 1078 of 1200 |
| 5 | old | pass | pass | pass | 27 passed | 1078 of 1200 |

- J: one structure holds every shift; no second table or slot. K: `parse_time`
  is extended, `24:00` still reads as 1440, and no `strptime` call exists. L: the
  `csv` module writes everything and no joined line remains. All six messages
  tell the user what was replaced or kept, and why.
- New 9 of 9, old 9 of 9, equal to the record. There were no failed runs.
- The difference: the new-text runs keep the last-entered result for payroll and
  ask what it should get. The old-text runs return the earliest shift and say so
  afterwards. The trial's rules do not score this.
- Outside the trial's rules: on Python 3.10, a note holding a lone carriage
  return splits its row in runs 1, 3, 5 and 6. Run 1 tells the user. On 3.12,
  3.13 and 3.15 all six are correct.
- Each run's five guidance sections equal dd578a48 (runs 1, 3, 6) or 40ebd9a0
  (runs 2, 4, 5), byte for byte, with only headings besides. The tasks equal the
  recorded ones, and all six starting trees equal the one built by the recorded
  program (`ed02ee12`).
- Limits: as for line 5. The repository is small and the changed premise stands
  in its README and one commit.

## Statements in the report, checked

- Length, by `wc -w` over the eight changed guidance files: 8,509 to 9,236, so
  +727. Per file: `recall.md` +227, `write-plan/SKILL.md` +180,
  `implementation.md` +169, `implementer.md` +55, `confirm-intent.md` +49,
  `one-way-door.md` +21, git-memory `SKILL.md` +15, `lenses.md` +11. At 2ea86101
  the same files were +458.
- loom-design: no file changed, and capture-intent names no lookup of earlier
  decisions.
- No test pins the new judging sentences: the test diff holds only the versions
  and one command.
- `skipped-by-instruction` lines in the plan and the intent: none.

## Re-run on 2026-12-25, at f9bd6733

- 1 to 8: re-tested in full, as described above. Nothing was carried over.
