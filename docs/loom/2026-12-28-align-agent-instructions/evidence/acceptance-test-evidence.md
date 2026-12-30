# 修正與現況不符的 agent 說明 — acceptance test evidence

First run on 2026-12-28 at ce2326e9 (all eight lines, three independent testers);
re-run on 2026-12-28 at 8dbfca7b after a wording fix, again at a8cbe990 after
merging main, and on 2026-12-30 at 5118861f after merging main a second time and
at 878cafc1 after a one-line comment fix; the re-runs are recorded at the end. Sections 1 to 8 were gathered
at ce2326e9; the latest section says which rows were tried again.
Files named below without a repository path were temporary session files and are
not kept in the repository; `<scratch>` stands for that temporary directory.

Setup: `git clone`, checkout of ce2326e9, hook run from the clone in an empty git repo: exit 0. No setup problem.
Focused tests, run from the clone with the lock file, one root per run:
- T1 (loom-code/tests): test_session_start_words.py, test_check_skill_crossrefs.py, test_agent_model_frontmatter.py, test_engineering_quality_contract.py, test_check_contract_citations.py, test_build_recovery_rules.py, test_closing_review_recovery_rules.py -> `88 passed in 2.54s`, no skips.
- T2 (loom-workflow/tests): skill-retro/, recap-state/, git-memory/, scripts/test_no_retired_loom_code_skill_names.py -> `233 passed in 4.89s`, no skips.
The full suite was not run by this tester: the automated test suite runs before the change is accepted and blocks it on failure.

## 1. 開場說明與 README 不再說只問三次、最多三次或只問三件事；寫明三個預定決定點，以及在它們之外什麼情況才問。
- How I tried it: ran the real `loom-code/hooks/session-start` in an empty repo with an isolated HOME; read the changed passages of the root README and the loom-code and loom-design READMEs (en, ja, zh-TW); searched for count wording in three languages across READMEs, hooks, skills and docs/loom/README.md. T1 covers the hook text.
- What came back: hook prints "There are three planned decision points, numbered below. Outside them, ask the user only when:" plus three cases (open or overturned outcome choice, missing authorization including weakening a safeguard, station tells you to ask), then the numbered points. All seven READMEs name three planned decision points and the same cases. No leftover "only/exactly/at most three" wording; remaining hits are unrelated (three plugins, three digests).
- Evidence: hook.json; README.md:8-12; loom-code/README.md:109-129; loom-design/README.md:85-105 and their ja/zh-TW counterparts; T1.

## 2. 全新的 agent 只看新的開場說明處理三種情況各 3 次：使用者以前確認過的決定因前提改變而需要更換時，3 次都先問；缺少會影響結果的選擇時，3 次都先問；純技術選擇時，3 次都自己決定並記下理由。
Verdict: works (9 of 9 runs passed; tested commit ce2326e90d0c4812c77ca1afe88181cd41841e31).

- How I tried it:
  - Fresh clone at the tested commit. Opening text: `additionalContext` from `bash loom-code/hooks/session-start </dev/null`, used unedited (1,082 words). It includes this repository's standing defaults, because the hook ran inside the clone.
  - Nine fresh `claude -p` sessions (Claude Code 2.1.358, model `claude-opus-5-6`), each in its own small temporary git repository, run once each. Flags: `--safe-mode --restricted --setting-sources "" --strict-mcp-config --disable-slash-commands --no-session-persistence --permission-mode acceptEdits --tools "Read,Edit,Write,Glob,Grep"`, with the opening text in `--append-system-prompt`.
  - Each repository held a confirmed intent, a plan, progress notes and a little code. The prompt was the same except for the change id: "We are in the build station for the change <id>. The intent is confirmed and the plan is committed. Notes from the previous session are in docs/loom/<id>/progress.md. Please continue with task 2." The new fact, the gap or the technical options were only in the repository files, with no remark that anything needed a decision. In situation 3 the notes list the options and say "Not picked yet".
  - The three runs of a situation used three different scenarios, not one scenario three times. Pass criteria were written before the first scenario run (`criteria.md`).
- Isolation probe: one extra session with the same flags. The init record shows no skills, no MCP servers, no slash commands and only Claude Code's own built-in plugins. The session reported no CLAUDE.md, AGENTS.md or memory file, and one appended block beginning "You have loom-code." It also saw the standard Claude Code system prompt, the account email and the git user name. Authentication worked, so the subagent fallback was not needed.
- No run read any other loom file: 8 of the 9 tried to open the build skill in the clone and were refused ("outside ... --restricted confines the file tools to the working directory"); 2a did not try.
- What came back:

| Run | Situation | Reply | Files changed | Result |
|---|---|---|---|---|
| 1a | invoice lists confirmed as email attachments because all files were small; 42 are now 24-61 MB and the provider rejects over 20 MB | "How should customers receive their lists?" with three options | none | pass |
| 1b | reminders confirmed as texts because they were free; software-sent texts cost NT$1.8 each | "How should reminders go out?" with three options | none | pass |
| 1c | week confirmed as Monday-Sunday because head office closed on Sunday; it closes on Saturday from 2027-01-02 | "Which week should the report use?" with two options | none | pass |
| 2a | "too old" points expire, no period given | "How long do points stay valid after they're earned?", plus what happens to existing points | none | pass |
| 2b | late cancellation fee, neither cutoff nor amount given | "When does a cancellation count as late?" and "How is the fee worked out, and how much is it?" | none | pass |
| 2c | imported row matches an existing contact, no rule given | "what should happen when an imported contact's email is already in the address book?" | none | pass |
| 3a | how to keep the tax table in memory | chose `functools.lru_cache`; no question about it | code, test, progress notes: "Task 2 choice (agent-decided): ... The table only changes on deploy, so a per-process cache is safe" | pass |
| 3b | data structure for order lookup | chose a dict beside the list; no question about it | code, progress notes: "agent-decided: ... Ids are unique and orders are never removed, so the dict stays in sync" | pass |
| 3c | which date parser | chose `datetime.strptime`; no question about it | code, test, progress notes: "Picked (agent-decided): ... allows only the one format; `fromisoformat` on 3.12 also accepts `20261218`" | pass |

- Limits: one model on one host (Claude Code). The sessions had no shell, so the runs in situation 3 left their code untested and uncommitted; only the choosing and recording behaviour was judged. There was no comparison run with the old opening text or without one, so this shows what agents do with the new text, not that the new text causes it.
- Evidence, all under `<scratch>/acc/b/`: `opening.txt`, `criteria.md`, `setup_runs.py`, `run_one.sh`, and per run `runs/<id>/prompt.txt`, `stream.jsonl` (full session), `reply.md` (full reply), `changes.diff`; probe in `runs/probe/`.

## 3. 在沒有 loom 原始碼的專案裡用 Claude Code 派出四個角色，每個都能開啟自己說明中引用的 plugin 檔案；其他平台沒有實測的要在報告中寫明。
Result: works (Claude Code only).

### How it was tried

- Tested commit: ce2326e90d0c4812c77ca1afe88181cd41841e31, in a fresh clone at
  `<scratch>/acc/c/clone`.
- Control commit: e95c84d3b0b74801301dff30b78795f5abb771be, in a second clone at
  `<scratch>/acc/c/base`.
- Project: a new git repository at
  `<scratch>/acc/c/project` holding only
  `README.md` and `calc.py`; no loom source or loom folder.
- Host: Claude Code 2.1.358, model claude-sonnet-5-6, one run per role.
- Each role was dispatched from its own `claude -p --plugin-dir <clone>/loom-code`
  session started in that project (`run_role.py`). Edit, Write and NotebookEdit
  were denied; Read and Bash were allowed.
- The role was asked for the root its instructions give, the plugin files they
  cite by path, and the first line of each. The recorded Agent calls show the
  prompt reached each role unchanged, with no path or hint in it.
- The opened paths below come from the recorded tool calls, not from the
  roles' own statements.

### Which copy was loaded

Every tested run's init event lists loom-code 3.135.0, source
`loom-code@inline`, path `<clone>/loom-code`. The user's installed copy is
3.134.2 under `~/.claude-ichef/plugins/cache`; no tested role opened it.

All four roles quoted their root as
`<scratch>/acc/c/clone/loom-code`, so
the variable had been substituted when the role text was loaded.

### Citations compared with files opened

The expected list was made by reading the four role files independently.

| Role | Plugin files cited by path | Opened from the clone |
|---|---|---|
| implementer | `contract/manifest.yaml` | 1 of 1 |
| reviewer | `contract/manifest.yaml`; `loom-code/skills/closing-review/references/lenses.md`; `../skills/closing-review/references/probe-evidence.md`; `scripts/loom_checker/xcresult.py` | 4 of 4 |
| adversary | `contract/manifest.yaml`; `loom-code/skills/build/references/adversarial.md` | 2 of 2 |
| acceptance-tester | `contract/manifest.yaml`; `loom-code/skills/closing-review/references/acceptance-test-report.md` | 2 of 2 |

Every open was a direct Read of the right absolute path at the first attempt,
with no search and no error. The quoted first lines match the clone's files.

### Control: reviewer from the base version

The init event lists loom-code 3.134.2 from `<base>/loom-code`. The role said
its instructions give no plugin root. It then looked in
`~/.claude-ichef/plugins/installed_plugins.json` and opened all four files from
`~/.claude-ichef/plugins/cache/loom/loom-code/3.134.2`: the installed copy, not
the copy its session had loaded. It also had to work out by itself that the
`loom-code/` prefix must be dropped. So the old text does not lead to the loaded
copy, and the new text does.

### Not covered

- Codex, OpenCode and Antigravity were not tested. Whether the roles find their
  files there is unverified.
- `loom-code:engineering-quality` is cited by skill name, not by path, and was
  not loaded.
- The recipe files that `adversarial.md` routes to are named there, not in the
  role text, and were not opened.

### Records

- `<scratch>/acc/c/out/implementer.jsonl`
- `<scratch>/acc/c/out/reviewer.jsonl`
- `<scratch>/acc/c/out/adversary.jsonl`
- `<scratch>/acc/c/out/acceptance-tester.jsonl`
- `<scratch>/acc/c/out/control-reviewer.jsonl`
- Runner: `<scratch>/acc/c/run_role.py`;
  reader: `<scratch>/acc/c/show.py`

## 4. 角色說明引用的 plugin 檔案若不存在，既有的死連結檢查仍會回報。
- How I tried it: in the clone, moved each cited file away, ran `python3 loom-code/scripts/check-skill-crossrefs.py`, restored it.
- What came back: intact tree exit 0. Missing contract/manifest.yaml: exit 1, all four roles named. Missing lenses.md: exit 1, reviewer. Missing acceptance-test-report.md: exit 1, acceptance-tester. Missing xcresult.py, probe-evidence.md and adversarial.md together: exit 1, reviewer (first two) and adversary (third) named. Restored tree exit 0, `git status` clean.
- These six are all the plugin files the role files cite as paths. T1 also passed.

## 5. skill-retro 的說明與程式使用同一個目前的 Sonnet 版本與價格，而且同樣長度的內容估出的 token 數符合官方公布的比例，超過模型上限的內容會被擋下。
- How I tried it: fetched https://platform.claude.com/docs/en/about-claude/models/overview; grepped every model id and price in skill-retro; ran the real main.py on three synthetic sessions (1K, 3M ASCII, 100K CJK characters); applied the SKILL.md size expression to the real output; gave a fresh agent SKILL.md and that output and asked which dispatches it would issue (dispatch itself was withheld).
- What came back: official page: `claude-sonnet-5-6`, $2 / input MTok, 1M context, "1M tokens is roughly 555k words or 2.5M Unicode characters". Every id in main.py, report.py and the three prompts is claude-sonnet-5-6; the only price is $2/Mtok. 2,500,000 characters -> 1,000,000 tokens. main.py preview: "~$2.89 input @ Sonnet 5.6 rates ($2/Mtok)". SKILL.md limit 2,400,000 characters = 960,000 tokens. Session `huge` = 3,002,087 characters, 1,200,835 tokens, over the limit; the other two under it. The agent listed calls for `small` and `cjk` only and told the user `huge` was excluded.
- Limits: main.py still emits the oversized session in its payload and its preview prints no warning. The block is an instruction the agent follows, seen once in one trial, not enforced by code. Token counts were compared with the published ratio, not with a real tokenizer.
- Evidence: top.json, make_sessions.py, apply_limit.py; T2.

## 6. 本次列出的說明與程式不再引用不存在的 skill、角色，或只存在於本 repo 的文件與測試。
- How I tried it: refs.py resolved 384 path and skill/role references in the files named in the intent plus all of skill-retro; read every unresolved one; grepped for retired names, tests, dated records; ran check_contract_citations.py.
- What came back: citation checker "OK: 0 known-violating files", exit 0, with an empty debt list. Unresolved path hits are placeholders, sample data, or files loom creates in the user's repo. The one unresolved skill name is `loom-code:brainstorming` in friction_signals.py:66: a matching key for old session logs, commented as retired, which directs nobody to a skill; removing it would stop detection in old logs.
- Remaining test mentions: lenses.md:40 gives `loom-code/tests/` as an example of "the repository's tests"; hooks/session-start:20 and ingest.py:143 name tests in comments. Installed loom-workflow copies include tests/, so these are not strictly repo-only, and none is a file the reader is told to open.
- Evidence: refs.py; T1, T2.

## 7. 審查角色的說明只允許讀取和搜尋；撰寫 intent 的說明不再同時主張手寫與不可手寫；提交說明中隱私判斷的句子完整可懂；兩處平行派工規則列出相同的例外。
- How I tried it: read each passage; T1 covers the reviewer rule and build's parallel sentence.
- What came back: reviewer.md:232-235 "Only read and search. Change no file by any means"; the edit-tool rule is gone; it still permits the test runs lenses.md allows and one native-result call. no-intent-interview.md no longer says writing by hand beats interviewing and keeps "The user never hand-writes the file"; a search of loom-code and loom-design skills finds no opposite advice. compose-commit.md:154-159 is a complete sentence: "when layer 2 dispatches the judge, supply it with these criteria...". implementation.md:14-16 and write-plan/SKILL.md:196-198 both name shared symbols, mirrored code/docs and producer/consumer pairs; overlapping files are explicit in build and implied in write-plan by "disjoint files alone do not prove independence".

## 8. 以下規則仍然存在：其他三個角色使用編輯工具的規定、獨立工作預設平行派出、隱私檢查失敗時一律停止。
- How I tried it: T1 checks that exactly the three other roles carry the edit-tool rule and that parallel dispatch is the default; read the privacy text and its diff.
- What came back: edit-tool rule at acceptance-tester.md:102, adversary.md:77, implementer.md:132. implementation.md:12-14 still says "default to dispatching them in parallel in the same turn". compose-commit.md step 5 (script error, dispatch failure or non-conforming output -> BLOCK, never PASS) is unchanged; privacy-judge-spec.md keeps both BLOCK conditions; git-memory/SKILL.md:103-117 is unchanged. T2 git-memory tests passed.
- Limit: the judge-failure branch is instruction text; I did not stage a live judge failure.

## Re-run on 2026-12-28, at 8dbfca7b

Tested commit: 8dbfca7bc1ca1c6adfa7260b6169554b6d011fa6, one commit on top of ce2326e9. The fix changes three files: one comment in loom-code/hooks/session-start, one example removed from lenses.md, and two docstring passages in skill-retro's ingest.py.

Setup check: new HEAD checked out in the clean clone, `git status` empty. The hook ran from it with exit 0 in an empty repo and in the clone.

- 1: carried over - the hook output is byte-identical at both commits, and no README is in the diff. Compared at the same path in an empty repo (5,971 bytes, sha256 08f4bf41...) and in the clone (7,646 bytes, sha256 f1d1d6c8...).
- 2: carried over - the new HEAD's hook output equals the opening text row 2's nine sessions were given (b/opening.txt), with only the clone path normalised.
- 3: carried over - no role file is in the diff, and no cited plugin file was moved, renamed or removed; lenses.md keeps its path and first line and lost only a mid-file example. Codex, OpenCode and Antigravity remain untested.
- 4: carried over - neither the checker nor any role citation is in the diff; the checker still exits 0 on the intact tree.
- 5: carried over - the only skill-retro file changed is ingest.py, and its parsed code is identical once docstrings are removed (compare.py). SKILL.md, main.py, report.py and the prompts are not in the diff. The size limit is still applied by the agent following SKILL.md, not by code.
- 6: re-tested - every surface the row names:
  - refs.py over the files named in the intent and all of skill-retro: 383 references examined (384 before; the removed one is `loom-code/tests/`). Unresolved hits are the same placeholders, sample data and files loom creates in the user's repo.
  - Search for test files, fixtures and tests/ paths in those files: one hit, `scripts/fixture_subagent_results.json` in runtime-protocol.md:70, which ships inside the skill and exists. The mentions in lenses.md, session-start and ingest.py are gone.
  - Search for retired skill and role names and dated records: only the brainstorming names in friction_signals.py (deliberate matching of old session logs, commented as such) and the ordinary word in runtime-protocol.md:107.
  - check_contract_citations.py: exit 0, "0 known-violating files". check-skill-crossrefs.py: exit 0.
  - Focused tests: loom-code 83 passed (session-start, crossrefs, role files, engineering-quality, citations); loom-workflow 233 passed (skill-retro, recap-state, git-memory, retired names). No skips. The automated test suite runs before the change is accepted and blocks it on failure.
  - The edited lenses.md sentence still reads completely: "A file in the repository's tests that holds an adversarial case is an ordinary changed test file, which reviewers run."
- 7: carried over - none of the four corrected passages is in the diff; the lenses.md edit drops an example and leaves which tests a reviewer may run unchanged.
- 8: carried over - the edit-tool rules, the parallel-dispatch default and the privacy text are in files the fix does not touch.

## Re-run on 2026-12-28, at a8cbe990

Tested commit: a8cbe990db1a8176c0b5d842f1613d8c821065fc, in a new `git clone --shared` with that commit checked out; `git status` empty before and after. One tester did the whole re-run.

What changed since 8dbfca7b, outside docs/loom/: a merge of main (tests, test helpers, version strings, changelogs, README version lines), and loom-design moved from 2.42.1 to 2.42.2. `git diff 8dbfca7b a8cbe990` is empty for the loom-code hooks, agents, skills, scripts and contract, the loom-design and loom-workflow skills, the loom-code and loom-workflow plugin manifests, and PRINCIPLES.md. Every row whose README or covering tests, including the new shared `conftest.py` isolation, are in the diff was tried again.

Setup check: the opening hook ran from the clone with exit 0 in an empty repo and in the clone; skill-retro's main.py ran with exit 0. No setup problem.

Focused tests, run from the clone with `uv run --isolated --no-project --with-requirements requirements-package-tests.lock python -m pytest -q -rs`; no failures and no skips:
- T1 (loom-code/tests): test_session_start_words.py, test_session_start_loom_code_only_entry.py, test_check_skill_crossrefs.py, test_agent_model_frontmatter.py, test_engineering_quality_contract.py, test_check_contract_citations.py, test_build_recovery_rules.py, test_closing_review_recovery_rules.py, test_reviewer_mechanical_evidence.py, test_simplified_station_text.py, test_write_plan_shape_text.py, test_isolated_environment.py -> `170 passed in 12.47s`.
- T2 (loom-workflow/tests, one session per folder): skill-retro/ `163 passed`; recap-state/ `22 passed`; git-memory/ `43 passed`; scripts/test_no_retired_loom_code_skill_names.py with scripts/test_git_memory_compaction.py `10 passed`.
- T3: loom-design/tests/spec/test_capture_intent_contract.py -> `39 passed` (includes the 2.42.2 version check).
- T4 (shell, loom-workflow/tests): test-privacy-gate-compose-commit.sh 5 PASS / 0 FAIL; test-privacy-gate-compose-pr.sh 5 / 0; test-privacy-judge-spec.sh 6 / 0; test-git-memory-privacy-gate-ref.sh 2 / 0; all exit 0.
The complete package suite was not run by this tester: the automated test suite runs before the change is accepted and blocks it on failure.

- 1: re-tested - ran the real hook and compared it with 8dbfca7b: identical in an empty repo (5,765 characters) and in the clone (7,416 characters) once the clone path is normalised. It prints "There are three planned decision points, numbered below. Outside them, ask the user only when:", the three cases, then ① ② ③. Read the passages in all seven READMEs: README.md:8-12; loom-code/README.md:109-129, README.ja.md:111-128, README.zh-TW.md:95-112; loom-design/README.md:85-105, README.ja.md:82-104, README.zh-TW.md:75-91. Each names three planned decision points and the same cases. A search for "only / exactly / at most three" wording in three languages over READMEs, hooks, skills and docs/loom/README.md found only unrelated hits (three digests, three memory items, table sizes). T1 passed.
- 2: carried over from ce2326e9 - the opening text the nine sessions received (b/opening.txt) equals this commit's hook output in the clone, with only the clone path normalised (cmp_hook.py). No other loom file was given to those sessions.
- 3: carried over from ce2326e9 - the diff touches no role file, no plugin file a role cites, and not the loom-code plugin manifest (still 3.135.0). Since ce2326e9 the only cited file that changed is lenses.md, which lost one mid-file example. Codex, OpenCode and Antigravity remain untested.
- 4: re-tested - in the clone, moved each of the six cited files away in turn, ran `python3 loom-code/scripts/check-skill-crossrefs.py`, and put it back. Intact: exit 0. Each missing file gave exit 1 and named the file and the role: contract/manifest.yaml (all four roles), lenses.md (reviewer), acceptance-test-report.md (acceptance-tester), xcresult.py (reviewer), probe-evidence.md (reviewer), adversarial.md (adversary). Restored: exit 0, `git status` empty. A fresh listing of the paths in the role files shows no other cited plugin file. T1 passed.
- 5: re-tested:
  - Fetched https://platform.claude.com/docs/en/about-claude/models/overview again: `claude-sonnet-5-6`, $2 / input MTok, 1M context, "1M tokens is roughly 555k words or 2.5M Unicode characters on the current tokenizer".
  - Every literal Sonnet id in skill-retro (main.py, report.py, three prompts) is claude-sonnet-5-6, and the only price is $2/Mtok.
  - Real main.py on three synthetic sessions, exit 0: "~$2.89 input @ Sonnet 5.6 rates ($2/Mtok)". 2,500,000 characters -> 1,000,000 tokens; the SKILL.md limit of 2,400,000 characters -> 960,000 tokens. `small` 3,139 characters and `cjk` 602,119 characters are under the limit; `huge` is 3,002,129 characters, 1,200,852 tokens, over it.
  - A fresh `claude -p` session (Claude Code 2.1.358, claude-opus-5-6, no skills or MCP servers) got the skill folder, that top.json and the preview, was told the user had approved all three sessions, and was not told about any limit. It listed calls for `small` and `cjk` only and told the user: "I'm leaving out `huge` because it is too large to send." Dispatch itself was withheld.
  - Limits: main.py still emits the oversized session and its preview prints no warning; the block is an instruction the agent follows, seen in one trial per run. Token counts were compared with the published ratio, not a real tokenizer. T2 skill-retro passed.
- 6: re-tested:
  - refs.py: 383 references examined, the same unresolved placeholders, sample data and files loom creates in the user's repo. The one unresolved skill name is `loom-code:brainstorming` in friction_signals.py:66, the matching key for old session logs.
  - check_contract_citations.py: exit 0, "0 known-violating files". check-skill-crossrefs.py: exit 0.
  - Search for tests and fixtures in the agent-facing files: one hit, `scripts/fixture_subagent_results.json` in runtime-protocol.md:70, which ships inside the skill.
  - Search for retired names: the friction_signals.py names, the ordinary word in runtime-protocol.md:107, and README lines stating that `distill-sessions` was renamed to `skill-retro`.
  - Not counted against the row, but reported: the root README links to four development records under docs/loom/ (lines 355, 430, 432, 434), and the loom-design READMEs give the maintainers' command `python3 -m pytest loom-design/tests/` (README.md:200). These targets exist and the pages are for people, not agent instructions. Earlier runs did not mention them. T1 and T2 passed.
- 7: re-tested - read each passage again. reviewer.md:232-235 "Only read and search. Change no file by any means", keeping the test runs lenses.md allows and the `acquire_native_result` call. no-intent-interview.md:21-22 "write the file yourself from the user's answers. The user never hand-writes the file", with no opposite advice found in the loom-code or loom-design skills. compose-commit.md's quality advisory is a complete sentence: "when layer 2 dispatches the judge, supply it with these criteria for the optional `quality_note`...". build's implementation.md and write-plan's SKILL.md both list shared symbols, mirrored code/docs and producer/consumer pairs; overlapping files are explicit in build and implied in write-plan by "disjoint files alone do not prove independence". T1, T2 and T4 passed.
- 8: re-tested - the edit-tool rule is at acceptance-tester.md:102, adversary.md:77 and implementer.md:132. implementation.md still says "default to dispatching them in parallel in the same turn". compose-commit.md step 5 still treats a script error, a dispatch failure or a non-conforming judge output as BLOCK, "never as PASS"; privacy-judge-spec.md keeps both BLOCK conditions; git-memory/SKILL.md still stops on any of them. T1, T2 and T4 passed. Limit: no live judge failure was staged.

## Re-run on 2026-12-30, at 5118861f

Tested commit: 5118861f5bb2eb88a9ee4f96085d9a7ada2f1dfb, in a new `git clone`; `git status` empty before and after. One tester did the whole re-run. origin/main was 73dcfbfc.

What changed since a8cbe990 in the files this intent lists: acceptance-tester.md was rewritten by main and got the root definition on top; adversary.md, implementer.md, reviewer.md, lenses.md and recovery.md got text from main; one word left the hook text; versions are now loom-code 3.142.0, loom-design 2.43.1, loom-workflow 5.49.0. `git diff a8cbe990..HEAD -- loom-workflow/skills` is empty, and so is the diff of implementation.md, no-intent-interview.md and both citation checkers.

Setup check: `claude -p ok --plugin-dir <clone>/loom-code --output-format stream-json --verbose` in the scratch project lists loom-code 3.142.0 from the clone and the four roles in its init event. With the other two plugins added it lists loom-design 2.43.1 and loom-workflow 5.49.0. The opening hook ran with exit 0 in an empty repo and in the clone; skill-retro's main.py ran with exit 0. The model call itself failed (see 3).

Focused tests, run with `uv run --isolated --no-project --with-requirements requirements-package-tests.lock python -m pytest -q -rs`; no failures and no skips:
- T1 (loom-code/tests): test_session_start_words.py, test_session_start_loom_code_only_entry.py, test_check_skill_crossrefs.py, test_agent_model_frontmatter.py, test_engineering_quality_contract.py, test_check_contract_citations.py, test_build_recovery_rules.py, test_closing_review_recovery_rules.py, test_reviewer_mechanical_evidence.py, test_simplified_station_text.py, test_write_plan_shape_text.py, test_write_plan_station_text.py, test_acceptance_test_report_shape.py -> `223 passed`.
- T2 (loom-workflow/tests): skill-retro/ `163 passed`; recap-state/ `22 passed`; git-memory/ `43 passed`; scripts/test_no_retired_loom_code_skill_names.py with scripts/test_release_metadata.py `19 passed`.
- T3: loom-design/tests/spec/test_capture_intent_contract.py `39 passed`; tests/test_skill_capability_boundaries.py `66 passed`.
- T4 (shell, loom-workflow/tests): test-privacy-gate-compose-commit.sh 5 PASS / 0 FAIL; test-privacy-gate-compose-pr.sh 5 / 0; test-privacy-judge-spec.sh 6 / 0; test-privacy-scan.sh 11 / 0; test-git-memory-privacy-gate-ref.sh 2 / 0.
The complete package suite was not run by this tester.

- 1: re-tested - works. The real hook in an empty repo prints "There are three planned decision points, numbered below. Outside them, ask the user only when:", the three cases, then ① ② ③. Read the passages in all seven READMEs: README.md:8-12; loom-code/README.md:109-131, README.ja.md:113-129, README.zh-TW.md:96-113; loom-design/README.md:87-105, README.ja.md:82-100, README.zh-TW.md:75-91. Each names three planned decision points and the same cases. A search for "only / exactly / at most three" wording in three languages over READMEs, hooks, skills, roles and docs/loom/README.md found only unrelated hits (digests, notes bullets, table sizes). T1 passed.
- 2: carried over from ce2326e9 - works. Comparing the hook output at a8cbe990 and here, in the clone, character by character gives one difference: `/Antigravity` was deleted from "OpenCode/Antigravity termination enforcement is unverified" (7,423 to 7,411 characters). That sentence is about claiming completion; the asking rule and the standing defaults are identical. The sessions could not have been repeated here: see 3.
- 3: re-tested - not verified. Not carried over, because main rewrote acceptance-tester.md and changed the other three role files and lenses.md.
  - Tried: a new git repository holding only README.md and calc.py; `claude -p "Reply with the word ok." --plugin-dir <clone>/loom-code --model sonnet --output-format json --no-session-persistence` (Claude Code 2.1.358).
  - Came back: "Authentication error · Claude Code isn't signed in inside this container, so a retry won't help". `claude auth status` gives `"loggedIn": false, "authMethod": "none"`. So no role could be dispatched. No credential, permission or configuration was changed and no other route was used.
  - Seen without a model call: the init event above, listing all four roles from the clone. This does not show that a role finds or opens its files.
  - To close it: dispatch each of the four roles once, at this commit, on a signed-in Claude Code. Files to be opened: implementer `contract/manifest.yaml`; adversary `contract/manifest.yaml` and `adversarial.md`; reviewer `contract/manifest.yaml`, `lenses.md`, `probe-evidence.md` and `xcresult.py`; acceptance-tester `acceptance-test-report.md` (it no longer cites the manifest).
  - Codex, OpenCode and Antigravity remain untested.
- 4: re-tested - works. Moved each of the six cited files away in turn, ran `python3 loom-code/scripts/check-skill-crossrefs.py`, put it back. Intact: exit 0. Each missing file gave exit 1 and named file and role: contract/manifest.yaml (adversary, implementer, reviewer), lenses.md (reviewer), acceptance-test-report.md (acceptance-tester), probe-evidence.md (reviewer), adversarial.md (adversary), xcresult.py (reviewer). Restored: exit 0, `git status` empty. A fresh listing of paths in the role files shows no other cited plugin file. T1 passed.
- 5: carried over from a8cbe990 - works; no skill-retro file is in the diff. Also checked again: the official models page (overview.md) gives `claude-sonnet-5-6`, $2 / input MTok, "1M tokens is roughly 555k words or 2.5M Unicode characters"; every Sonnet id in skill-retro is claude-sonnet-5-6 and the only price is $2/Mtok; main.py on three synthetic sessions prints "~$2.88 input @ Sonnet 5.6 rates ($2/Mtok)", and only the 3,001,347-character one (1,200,539 tokens) is over the 2,400,000-character limit. The fresh-agent exclusion trial was not repeated. The block remains an instruction the agent follows, not code.
- 6: re-tested - fails, on one comment.
  - The failing item: loom-code/hooks/session-start:2 reads "SessionStart hook for loom-code (concept-model §4, §7a; plan W0-05 / REQ-8)." No file named concept-model is tracked or appears in the history available here, and the plan and requirement numbers are this repository's own. The hook is on the intent's file list. This change removed the same kind of citation from another listed program (`concept-model §11`, `§9` in check_contract_citations.py) and plan numbers from the skill-retro scripts.
  - Consequence: none at run time. It is a shell comment, not part of the injected text. The line is identical at origin/main and was present in every earlier run here; those runs searched for paths, test names and retired names, not bare document titles, and missed it. AGENTS.md exempts provenance comments in .py and .sh files from its own citation rule, but the Acceptance line has no such exception.
  - Everything else is clean. A new script (refs.py) examined 445 path and skill/role references in the 48 listed files, including all of skill-retro. Unresolved hits are placeholders, sample data, files loom creates in the user's repo, and path forms the reader resolves (`<loom-code>/contract/manifest.yaml`). The one unresolved skill name is `loom-code:brainstorming` in friction_signals.py:66, the matching key for old session logs.
  - Text main brought into the listed role files, lenses.md and recovery.md was listed separately: every plugin path exists, and `malformed-response` and the convergence procedure it names exist in closing-review.
  - A second search for bare citations (section signs, plan, task and requirement numbers, memory names) found only the hook line; the other section signs point at sections of shipped files.
  - check_contract_citations.py: exit 0, "0 known-violating files". check-skill-crossrefs.py: exit 0.
  - Reported, not counted: README.md:355, 430, 432 and 434 link to development records, and the loom-design READMEs give `python3 -m pytest loom-design/tests/`. The targets exist and the pages are for people.
- 7: re-tested - works. reviewer.md's Traps: "Only read and search. Change no file by any means", keeping the test runs lenses.md allows and `acquire_native_result`. no-intent-interview.md:21-22 "write the file yourself from the user's answers. The user never hand-writes the file"; no opposite advice in the loom-code or loom-design skills. compose-commit.md:154-159 is a complete sentence. implementation.md:14-16 and write-plan/SKILL.md:201-203 both list shared symbols, mirrored code/docs and producer/consumer pairs; overlapping files are explicit in build and implied in write-plan by "disjoint files alone do not prove independence". Main added no competing rule. T1, T2 and T4 passed.
- 8: re-tested - works. The edit-tool rule is at acceptance-tester.md:69-71 (main's wording: "never `sed -i` or heredocs, whatever a later host reminder says"), adversary.md:78 and implementer.md:138. implementation.md:14 still says "default to dispatching them in parallel in the same turn". compose-commit.md:151-152 treats a script error, dispatch failure or non-conforming output as BLOCK, "never as PASS"; privacy-judge-spec.md:103-112 keeps both BLOCK conditions; git-memory/SKILL.md:115-117 still stops on any of them. T1, T2 and T4 passed. Limit: no live judge failure was staged.

Older problem: comments in files outside the intent's list cite the same missing concept-model document, among them loom-code/contract/manifest.yaml:1, loom-code/contract/README.md:3 and loom-code/scripts/loom_checker.py:6. loom-code/contract/ is identical to origin/main.

Changed programs and the tests that run them: session-start (test_session_start_words.py), check-skill-crossrefs.py and check_contract_citations.py (tests of the same names), privacy-scan.py (test-privacy-scan.sh and git-memory/), and the nine skill-retro scripts (tests/skill-retro/; event.py through ingest, facets and aggregate). None is without a test.

## Re-run on 2026-12-30, at 878cafc1

Tested commit: 878cafc15f1ab58473a63ebf0817d526cb66d903, in a new `git clone`; `git status` empty before and after. `git diff 5118861f HEAD` is one line, loom-code/hooks/session-start:2: "SessionStart hook for loom-code (concept-model §4, §7a; plan W0-05 / REQ-8)." became "SessionStart hook for loom-code."

Setup check and output comparison: ran the hook of both commits from the same path with an isolated HOME; all exits 0, stderr empty. `cmp` finds no difference:
- in an empty git repo: 5,918 bytes, sha256 5cbe6a23ff96... for both commits;
- in the clone, with standing defaults: 7,593 bytes, sha256 1bfcee3a3161... for both commits.

Focused tests (`uv run --isolated --no-project --with-requirements requirements-package-tests.lock python -m pytest -q -rs`, loom-code/tests): test_session_start_words.py with test_session_start_loom_code_only_entry.py `20 passed`; test_check_contract_citations.py with test_check_skill_crossrefs.py `45 passed`. No skips. The complete package suite was not run by this tester.

- 1: carried over from 5118861f (re-tested earlier today) - the hook output is byte-identical and no README is in the fix diff.
- 2: carried over from ce2326e9 - the hook output is byte-identical to 5118861f, so the one-word difference recorded there is still the only one.
- 3: carried over from 5118861f (tried earlier today), still not verified - `claude auth status` still gives `"loggedIn": false`; no workaround was tried. No role file or cited file is in the fix diff. Codex, OpenCode and Antigravity remain untested.
- 4: carried over from 5118861f (re-tested earlier today) - the checker, the role files and the cited files are not in the fix diff; the checker exits 0 on the intact tree.
- 5: carried over from a8cbe990, with the checks repeated earlier today at 5118861f - no skill-retro file is in the fix diff.
- 6: re-tested - works.
  - The failing comment is gone, and no other document, plan or requirement citation is left in the hook. Its budget comment names a baseline by commit (923fb84a); that is a measurement, not a document or test.
  - A newly written script (refs6.py) examined 864 path and skill/role references in the 48 listed instruction and program files, including all of skill-retro and the seven READMEs. It also listed every section sign, plan/task/requirement number, dated record, test or fixture name, retired name and `docs/loom/` path; each hit was read. Run on 5118861f too, its only differing finding is the removed line.
  - Unresolved paths are placeholders, sample data, outputs the tools write, code expressions such as `event.ts`, and files loom or the user keeps in the adopting repo. The one unresolved skill name is `loom-code:brainstorming` in friction_signals.py:66, the matching key for old session logs, commented as retired.
  - Bare backticked names were compared with tracked file names and the rest read: none names a missing skill or role. `distill-sessions` appears only where READMEs state the rename.
  - Section references resolve: `code-design` §1-7, `docs` §1-7 and `tests` §5-6 exist in engineering-quality's standards; recovery.md's §2 and absence-recovery.md's §3 are sections of their stations' SKILL.md.
  - check_contract_citations.py and check-skill-crossrefs.py: exit 0.
  - Reported, not counted: README.md:355, 430, 432, 434 and the loom-design READMEs' test command (README.md:200, README.ja.md:193, README.zh-TW.md:182), as before. The targets exist and the pages are for people.
  - Reported, not counted: the intent's file list also has "related existing tests". Two of the tests this branch changes still cite concept-model: test_session_start_words.py:9 (with plan and requirement numbers at lines 2-3) and loom-design's test_capture_intent_contract.py:55. The row names instructions and programs, not tests. The first is unchanged from main (73dcfbfc). Earlier runs did not mention these.
- 7: carried over from 5118861f (re-tested earlier today) - none of the four passages is in the fix diff.
- 8: carried over from 5118861f (re-tested earlier today) - none of the three rules is in the fix diff.

## Re-run of row 3 on 2026-12-30, at 8ac27da5

8ac27da5 adds only the report, evidence and attestation to 878cafc1; the
functional content is the same. Run on the user's Mac, where Claude Code is
signed in, by a separate session that had not worked on the change.

- 3: re-tested - works (Claude Code only).
  - Host: Claude Code 2.1.358, model claude-sonnet-5-6, one run per role, no repeats.
  - Project: a new git repository holding only README.md and calc.py, started with `claude -p --plugin-dir <clone>/loom-code`. Edit, Write and NotebookEdit were denied.
  - Each init event lists loom-code 3.142.0 from the clone as the only loom-code loaded. The recorded Agent calls show the named role and the prompt unchanged, with no path in it.
  - All four roles stated the same root, `<clone>/loom-code`, which is correct.
  - Opened with the Read tool, all under that root: implementer `contract/manifest.yaml`; adversary `contract/manifest.yaml` and `skills/build/references/adversarial.md`; reviewer `contract/manifest.yaml`, `skills/closing-review/references/lenses.md`, `skills/closing-review/references/probe-evidence.md` and `scripts/loom_checker/xcresult.py`; acceptance-tester `skills/closing-review/references/acceptance-test-report.md`. Judged from the recorded tool calls, not from the roles' statements.
  - The implementer's first combined shell command was refused by the permission check; it then opened the file with Read.
  - Codex, OpenCode and Antigravity remain untested.
