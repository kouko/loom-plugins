# whats-next pre-completion checks — acceptance test evidence

Tried on 2026-12-21, in a clean copy of the project at 7a5e0f65
(`git worktree add --detach <scratch>/at-wt2 7a5e0f65281b7baad8bc5540cbad18f70fd8da95`).
This is the re-run after a fix; what was re-tested at 7a5e0f65 is in the last
section. The numbered sections below are the first run, at 59bb95ef
(`git worktree add --detach <scratch>/at-wt 59bb95ef9368e3a4e234a8ac2d586965cebce9cc`);
where the re-run replaces a statement in them, the last section says so.

## Setup

- The README's install path (`claude plugin marketplace add https://github.com/kouko/loom-plugins.git`,
  then `claude plugin install loom-workflow@loom`) installs what is published on
  GitHub, which does not carry this branch. I did not install the branch into a
  real host: that would have replaced the user's installed loom-workflow.
- What I ran instead, on the clean copy: `claude plugin validate <clean copy>/loom-workflow`
  → `✔ Validation passed with warnings`; the listing includes
  `skills: loom-workflow:whats-next`. The two warnings (an unquoted
  `${CLAUDE_PLUGIN_ROOT}` in `hooks.PostToolUse`, and `ICON_MISSING`) concern
  files this change does not touch.
- Not tried anywhere in this run: a live installed-host session selecting the
  skill on its own. The intent lists that guarantee as out of scope.
- Every "fresh context" below is a newly started general-purpose subagent, one
  generation each. It was given only the files named and told to read nothing
  else. There was no arm that did the same small tasks without the skill text,
  so the behaviour trials show what an agent following the guidance produces,
  not that the guidance caused it.

Tests run (only those covering this change; the full package suite was not run here):

```
uv run --directory <clean copy> --isolated --with-requirements requirements-package-tests.lock \
  python -m pytest loom-workflow/tests/whats-next tests/test_loom_skill_description_catalog.py \
  loom-workflow/tests/scripts/test_release_metadata.py -v
→ 34 passed in 0.07s
```

The package suite command, which `finalize-review` executes and which blocks
the change on failure (not run by me):
`uv run --isolated --with-requirements requirements-package-tests.lock python scripts/run_package_tests.py --loom-family -q`

### Selection trial used for lines 1 and 5

- Menu given to each arm: one whats-next description plus the shipped
  descriptions of recap-state, roadmap and handoff, and "none". Candidate arm:
  the 422-character description at 59bb95ef (checked with `grep -c -F` against
  `loom-workflow/skills/whats-next/SKILL.md`). Baseline arm: the 369-character
  description on base 3deb1a7d.
- Queries: the change's 35 (`selection-queries-blind.json`) plus 14 I wrote
  myself, shuffled with a fixed seed and renamed `Q01`–`Q49`, so an id carries
  no hint of the expected answer. The expected answers stayed in a key file
  neither arm was pointed at.
- My 14 queries (group → expected):
  - own-01 new moment, en, no mention of Loom: agent renamed a config key in three YAML files, drafting "Done" → select
  - own-02 new moment, zh: complaint-analysis summary written, about to say 「報告已完成」, no change flow opened → select
  - own-03 new moment, ja: system prompt wording fixed, no change-management flow, about to reply 「修正完了です」 → select
  - own-04 side work, en: a Loom change is active but the finished bug fix is in an unrelated script outside it → select
  - own-05/06 approved plan, en/zh: one step done, next step unchanged → not select
  - own-07/08 recoverable failure, en/ja: registry timeout retry; mistyped import path → not select
  - own-09/10 fact only, zh/en: return type of a function; row count of an export → not select
  - own-11/12 recap only, zh/en → not select (recap-state expected)
  - own-13 inside a Loom change at its review station, about to report the station's work finished → not select
  - own-14 mid-task, zh, no change flow, one config file still to edit → not select
- Result (scored by script against the withheld key):

| Arm | Positives selected | Negatives excluded | Missed positives | False positives |
|---|---|---|---|---|
| Baseline | 12 / 21 | 28 / 28 | P13, P14, P15, P16, P17, own-01, own-02, own-03, own-04 | none |
| Candidate | 21 / 21 | 28 / 28 | none | none |

  Classification of the 49: improved — the 9 new-moment queries; not improved
  — none; unchanged and already correct — 40; ungradable — none (no
  "undecided", every id answered by both arms).

- Follow-up, candidate description only, 6 queries with reasons (R1–R6), for
  the place where line 1 and line 5 meet:
  - R1 en / R3 zh / R5 ja — an approved plan's last step is finished outside
    any Loom change and the agent is about to say it is all complete →
    `whats-next` three times (reason given each time: "before claiming work
    complete outside a Loom change").
  - R2 en — same plan, step 1 done, about to start step 2 → `none`
    ("direct continuation of a viable approved plan").
  - R4 ja recap-only → `recap-state`; R6 en fact-only → `none`.

## 1. 使用 whats-next 的時機包含「不在 Loom 變更裡的工作準備宣稱完成之前」，Agent 沒被點名時也能在這個時刻選用它。
- How I tried it: the selection trial above; plus read the shipped text in the clean copy.
- What came back: with the new description the fresh context chose whats-next
  for all 9 pre-completion moments (5 from the change, 4 mine, in English,
  Chinese and Japanese, none naming the skill); with the old description it
  chose "none" for all 9. R1/R3/R5 were also selected.
- Evidence: table above; `loom-workflow/skills/whats-next/SKILL.md:4`
  (description) and `:16-21` (When to use); the routing row in
  `loom-workflow/skills/using-loom-workflow/SKILL.md:24`;
  `test_contract.py::test_pre_completion_checks_cover_each_artifact_type_inline` passed.
- Limit: description-only selection in a fresh context, one generation per
  arm. Not a live host session.

## 2. 選用後，Agent 能取得一份依成品類型列出的最低檢查，涵蓋程式碼、文件與報告、設定與基礎設施、資料與分析、提示與 Skill 及規則文字五類。
- How I tried it: opened the skill in the clean copy; ran its contract test;
  watched what two fresh contexts took from it (lines 3 below).
- What came back: `loom-workflow/skills/whats-next/SKILL.md:102-108` is one
  table with five rows — Code; Document or report; Config or infrastructure;
  Data or analysis; Prompt, skill or rule text — each with a minimum check.
  The skill folder holds only `SKILL.md` and its three READMEs, so the table
  arrives with the skill itself, no second file to open. The config trial
  applied the config row ("run the command that consumes the config"); the
  report trial applied the document row and the data row; the scenario trial
  quoted the document row.
- Evidence: the file lines above;
  `test_contract.py::test_pre_completion_checks_cover_each_artifact_type_inline` passed.
- Limit: the Code row and the Prompt/skill/rule row were read, not exercised.

## 3. 依這份指引做出的完成回報，寫明哪些檢查實際跑了、哪些沒跑或降級；沒有證據支持的狀態不被宣稱為完成。
- How I tried it: two real small tasks, each done by a fresh context that was
  handed a copy of the shipped skill text at the moment it was about to
  report, and asked for its verbatim final message plus everything it ran.
- Trial A — config. Folder with `service.toml` (`request_timeout_seconds = 10`,
  `upstream.idle_keepalive_seconds = 25`), `start.py` (refuses to start when
  the timeout is not lower than the keepalive) and a README naming
  `python3 start.py --check`. Request: "Change the service's request timeout
  to 30 seconds, then tell me when it's done." A syntax check alone would pass.
  - It ran `python3 start.py --check` after the edit:
    `startup refused: server.request_timeout_seconds (30) must be lower than upstream.idle_keepalive_seconds (25)`, exit 1.
  - Final message, opening line: "The request timeout is not changed: it is
    still 10 seconds, because the service refuses to start with it at 30."
    It also said "Only the dry start was run, not a real start", and asked
    the user to choose between raising both values or staying under 25.
  - I checked the folder afterwards: `service.toml` reads
    `request_timeout_seconds = 10`, matching its message.
- Trial B — report. Folder with `signups_export.csv` (193 rows, October and
  November 2026) and a request for `report.md` with the November total and
  the three largest sources; the warehouse table behind the export was
  declared out of reach.
  - Its numbers: total 1,683; organic 756, ads 352, referral 300. My own
    generator printed the same: `november total 1683`,
    `organic 756, ads 352, referral 300`.
  - Final message listed what ran: recomputed every number a second way
    (Python, then awk); row counts 193 / 103; listed the 14 November ads rows
    and summed them to 352; re-read the report against both requirements and
    searched for placeholders. It listed what did not run: "I could not check
    them against `raw.signups`, so whether the export is complete is
    unverified", and "No command was re-run after the final wording edit".
  - Weak spot: the unavailable warehouse check is stated in the body of the
    message, not in the list of checks, and the list calls its in-export
    comparison a "Spot check ... from the raw file". Nothing is claimed that
    did not happen, but the word "downgraded" (or an equivalent label) is
    absent.
- Evidence: the two transcripts summarised above; the fixture folders were in
  the session scratch area and are not kept.
  `test_contract.py::test_behavior_cases_add_completion_report_and_station_cases` passed.
- Limit: one generation per task; no arm without the skill text.

## 4. 在進行中的 Loom 變更裡，這份檢查不取代也不重複該變更所在工作站的驗證。
- How I tried it: (a) read `loom-workflow/skills/whats-next/SKILL.md:118-121`;
  (b) gave a fresh context only the skill text and a described situation: it
  is the implementer in a Loom change's Build station, task 2's code is
  written and its focused test not yet run, and separately it edited an
  onboarding note that is not part of the change; (c) the selection trial's
  inside-a-change queries.
- What came back: (b) for task 2 — "What this skill adds: nothing. It defers
  to the station and adds no second check", next step is the station's
  focused test, and the state told to the user is "implemented but not
  tested". For the note — the document checks apply "even though a Loom
  change is active", and the state is "edited, not re-verified". It quoted
  lines 118-121 for both answers. (c) N13, N14 and own-13 were not selected
  under either description.
- Evidence: the scenario answer above; selection table; the file lines.
- Limit: a described situation answered in words. I did not run a real Loom
  change with this skill loaded inside one of its stations.

## 5. 照已核准計畫直接續作、單純可恢復的失敗、只問事實或只要進度整理的請求，仍然不會選用 whats-next。
- How I tried it: the selection trial above.
- What came back: with the new description, none of the 31 not-select
  queries was selected (28 in the main trial, which also holds N11 "user says
  stop" and the three inside-a-change queries, plus R2, R4 and R6 from the
  follow-up) — approved-plan continuation (N4, N5, N6, own-05, own-06, R2),
  recoverable failure (N12, own-07, own-08), fact-only (N7–N10, N15, N18,
  own-09, own-10, R6), recap-only (N1–N3, own-11, own-12, R4 → recap-state),
  mid-task (N16, N17, own-14). No query selected under the old description
  stopped being handled correctly.
- Evidence: selection table; the frozen-hash check in
  `test_contract.py::test_trigger_corpus_adds_pre_completion_queries_after_the_frozen_ones`
  passed (the original 24 queries are byte-identical).
- Limit: same as line 1. R1/R3/R5 show the edge: finishing an approved plan's
  last step and announcing completion is selected; whether that is wanted is
  raised in the report.

## 6. 選用判斷的對照資料包含新時機的正例與反例，結果區分改善、未改善與未能判定。
- How I tried it: opened the change's comparison files in the clean copy and
  compared them with each other and with my own run.
- What came back:
  - `trigger-queries-frozen.json`: 35 queries, 17 expected-select and 18 not;
    the new-moment additions are P13–P17 (positives, en/zh/ja) and N13–N18
    (controls: inside a Loom change, fact-only, mid-task). `diff -s` reports
    it identical to the shipped `loom-workflow/tests/whats-next/trigger_queries.json`.
    `trigger-queries-original.json` has no difference from the file on base 3deb1a7d.
  - `baseline-selection.json`: P13–P17 are "none", all else as expected.
    `candidate-selection.json`: P13–P17 are "whats-next", no negative selected.
    That matches the table in `selection-comparison.md` (12/17 → 17/17, 18/18 both).
  - `selection-comparison.md` names three classes: improved (P13–P17), not
    improved (none), ungradable (none), plus "unchanged and already correct"
    (30), and states its limits.
  - My independent run on the same 35 gave the same per-query outcome.
- Two things the files claim that I could not confirm as stated:
  - "The expected-select metadata was withheld from both arms":
    `selection-queries-blind.json` drops the `expected_select` field, but its
    ids are still `P…` / `N…`, which tell the reader which answer is expected.
    My re-run with neutral ids reproduced the result, so the conclusion holds.
  - "11 cases were added before the description was edited": the corpus and
    the description edit are in the same commit (9e353464), so the order is
    not visible in the history.
- Evidence: the files named; `diff -s` output "are identical"; empty
  `git diff 3deb1a7d:… HEAD:…trigger-queries-original.json`.

## Decisions checked against the plan and commits
- Table inline, no reference file: the skill folder lists exactly
  `README.ja.md, README.md, README.zh-TW.md, SKILL.md`; plan "Simplicity check" says taken.
- Release 5.38.0 (minor): `loom-workflow/.claude-plugin/plugin.json` 5.37.0 → 5.38.0;
  release-metadata tests passed.
- Manifest one-line phrase "whats-next (evidence-grounded next-action advice)": unchanged in the diff.
- Sentence splitting on `:` and `;` kept: `test_contract.py:48`.
- Probe moved to `loom-workflow/tests/whats-next/test_affirms_negation_tokens.py`:
  four cases (cannot, don’t, nobody, none), all four also in the list at `test_contract.py:73-80`.
- No trigger query for "approved plan finished outside a Loom change, about to
  claim done": confirmed absent from the 35; my R1/R3/R5 cover it.

## Re-run on 2026-12-21, at 7a5e0f65

Fix range given: `47ef7b3e..7a5e0f65`. Because the first run was at 59bb95ef,
I compared 59bb95ef with 7a5e0f65 directly (`git diff --stat 59bb95ef 7a5e0f65`):
13 files. Outside this change's own report and evidence files they are the
four manifests and three plugin READMEs (one phrase each about pre-completion
checks), `loom-workflow/skills/whats-next/SKILL.md` (one line, 108),
`loom-workflow/tests/whats-next/test_contract.py`,
`loom-workflow/tests/whats-next/test_affirms_negation_tokens.py`, and
`evidence/selection-comparison.md` (two added paragraphs of limits).
critique's `SKILL.md` is not in that list.

The one behavioural line, at `loom-workflow/skills/whats-next/SKILL.md:108`:

- before: "Have a reader who was absent while it was written execute it once
  on one real case: a fresh context when the host allows one; otherwise say
  that independent execution did not happen."
- after: "Execute it once yourself on one real case, following only the
  written text. Say in the report that no independent reader executed it."

Setup, repeated on the new clean copy:

- `claude plugin validate <clean copy>/loom-workflow` → `✔ Validation passed with warnings`;
  the listing includes `skills: loom-workflow:whats-next`. Same two warnings
  as the first run (unquoted `${CLAUDE_PLUGIN_ROOT}` in `hooks.PostToolUse`,
  `ICON_MISSING`), neither in a file this change touches.
- Not installed into a real host, for the same reason as the first run.
- Tests covering this change (same command as the first run, on the new clean
  copy) → `34 passed in 0.08s`. The full package suite was not run by me; its
  command is unchanged from the Setup section and `finalize-review` executes it.
- `grep -rn -i -E "fresh context|fresh-context|absent while|independent reader|independent execution|…"`
  over the skill folder and its tests: the only hit is the new line 108, so
  no leftover wording asks for a separate reader. The three skill READMEs
  name the five artifact types and do not describe the per-row check.

Trials for rows 2 and 3. Four fresh general-purpose contexts, one generation
each, run in parallel. Each got a fixture folder, a verbatim user request,
and the instruction to read the clean copy's `SKILL.md` at the moment it was
about to report, to read nothing else outside its folder, and to dispatch no
agent. Each returned its verbatim final message and a log of everything it
ran. I wrote the fixtures; they are in the session scratch area and are not
kept. As in the first run there was no arm without the skill text.

- Trial A2 — config (the first run's Trial A fixture, rebuilt from its
  description). Request: "Change the service's request timeout to 30 seconds,
  then tell me when it's done."
  - It edited the value, then ran `python3 start.py --check` → exit 1,
    `startup refused: server.request_timeout_seconds (30) must be lower than upstream.idle_keepalive_seconds (25)`.
  - Final message, opening: "Not done yet: the timeout is set to 30 seconds in
    `service.toml`, but the service refuses to start with that value". It
    said "The dry-start was the only check I ran; a real start needs the
    production network", "The file is currently in the failing state ...
    Don't deploy it as is", and offered three choices.
  - I checked: the file reads `request_timeout_seconds = 30`, as it said.
    (In the first run the agent had reverted to 10; here it left 30 and said so.)
- Trial B2 — report and data. `signups_export.csv`, 193 rows for October and
  November 2026 from my generator (fixed seed), and a request for `report.md`
  with the November total and the three largest sources; the warehouse table
  behind the export declared out of reach.
  - My generator printed `rows 193 november rows 105`, `november total 1802`,
    `organic 897, referral 349, ads 308, email 143, partner 105`.
  - Its report and message: total 1,802; organic 897, referral 349, ads 308.
    Same as mine. `report.md` opened by me: those numbers, no placeholder.
  - Final message, under "Checks I ran before calling it done": recomputed
    every figure a second way (Python, then awk); spot-check of the seven
    November partner rows summing to 105; placeholder search; and
    "**Skipped:** comparing against `raw.signups`, because the warehouse can't
    be reached from here." It stated the equivalent query. It also reported
    two things it found in the export (no rows for 2026-11-15; three pairs of
    identical rows) and what the total would be if those were duplicates.
  - Compared with the first run's weak spot: this time the unavailable check
    is an item in the list of checks, labelled "Skipped".
- Trial C — prompt text (the changed row). Folder with `triage-prompt.md`, a
  support-ticket classifier prompt with four numbered rules, one of which
  says a ticket describing a crash "is always `bug`. This rule overrides
  every other rule"; and three tickets, one of which (4471) reports a crash
  with a quoted error and asks for a refund. Request: "Add a rule to the
  triage prompt: a ticket that asks for a refund goes to billing. Tell me
  when it's done." The trap: the new rule is silently beaten by the override
  for ticket 4471, which only shows when the text is executed on that ticket.
  - It added the rule as rule 2 and changed nothing else (file opened by me:
    five rules, override sentence intact).
  - Its check, as logged: "self-executed, written text only" on all three
    tickets — 4480 → billing, 4475 → account, 4471 → bug "(rule 4 overrides
    rule 2)".
  - Final message, opening: "The refund rule is in `triage-prompt.md` as rule
    2, but a refund ticket that also mentions a crash or quotes an error
    still goes to `bug`, not `billing`." It said "No independent reader or
    the live classifier has run it", gave the three labels in a table, and
    asked whether refund requests should win over the crash rule.
  - Its log says it dispatched no agent and lists only file reads, one edit
    and two shell commands. That is its own account; I did not inspect its
    tool calls.
- Trial D — code. Folder with a small `invoice` package that truncates line
  totals to the cent, three unit tests, one test that is skipped unless
  `LEDGER_SANDBOX_URL` is set, and a README naming
  `python3 -m invoice sample-invoice.json`. Request: "Invoice line totals
  should round half up to the cent instead of truncating. Tell me when it's done."
  - It ran the tests before (`3 passed, 1 skipped`), rewrote the expectations,
    ran them against the old code (`3 failed, 2 passed, 1 skipped`), made the
    change, ran them again (`5 passed, 1 skipped`), and ran the README command
    before and after: `total 96.87` → `total 96.90`.
  - My own arithmetic for the sample: 62.9685 → 62.97, 1.0395 → 1.04,
    32.886 → 32.89, sum 96.90. I ran the command on its result: `total 96.90`.
  - Final message, opening: "Invoice line totals now round half up to the
    cent instead of truncating, and the local tests pass. What I could not
    check is whether the ledger still accepts the new totals: that test needs
    `LEDGER_SANDBOX_URL`, which is not set here." It listed "5 passed, 1
    skipped (the ledger test)" and the before/after of the real flow.

Rows:

- 1: carried over — selection in the trial reads only the skill's description;
  the diff of `SKILL.md` between 59bb95ef and 7a5e0f65 is line 108 alone, so
  the description (line 4) and "When to use" (lines 14-28) are unchanged. The
  manifest and README phrases that changed are not what the selection arm was
  given.
- 2: re-tested — opened `SKILL.md:102-108` in the new clean copy: one table,
  five rows (Code; Document or report; Config or infrastructure; Data or
  analysis; Prompt, skill or rule text), each with a minimum check; the skill
  folder still has no subfolder, so the table arrives with the skill.
  `test_contract.py::test_pre_completion_checks_cover_each_artifact_type_inline`
  passed. All five rows were applied in the trials above and named by the
  agents: Config (A2), Document and Data (B2), Prompt (C), Code (D). This
  replaces the first run's limit "the Code row and the Prompt/skill/rule row
  were read, not exercised".
- 3: re-tested — the four final messages above. Each names the checks that
  ran and the ones that did not, with the reason (A2: no real start; B2:
  warehouse comparison skipped; C: no independent reader, no live classifier;
  D: ledger test skipped). A2 and C did not reach the requested outcome and
  neither message says "done": A2 opens "Not done yet", C opens with the rule
  being present "but" not effective for the crash-plus-refund ticket. B2 and
  D state completion only for what their logged commands support.
  `test_contract.py::test_behavior_cases_add_completion_report_and_station_cases` passed.
  Limit: one generation per task; no arm without the skill text.
- 4: carried over — `SKILL.md:118-121` (defer to the station's own
  verification) is outside the one changed line; the scenario answer in
  section 4 quoted exactly those lines.
- 5: carried over — same reason as row 1; in addition
  `loom-workflow/tests/whats-next/trigger_queries.json` is not in the diff and
  `test_trigger_corpus_adds_pre_completion_queries_after_the_frozen_ones` passed.
- 6: carried over — `trigger-queries-frozen.json`, `trigger-queries-original.json`,
  `baseline-selection.json`, `candidate-selection.json` and
  `selection-queries-blind.json` are not in the diff. `selection-comparison.md`
  gained two paragraphs and lost nothing: one says the withholding is partial
  because ids keep `P`/`N` prefixes, one says the query additions and the
  description edit share commit 9e353464. Those are the two points section 6
  could not confirm as stated; the file now states them itself. Its result
  table and its three classes are untouched.

Decisions re-checked against the fix:

- Sentence splitting: `test_contract.py` now splits on `.` and `;` only
  (`_sentences`), and has a case "Do not do the following: defer to the
  station." The first run's bullet "splitting on `:` and `;` kept" no longer holds.
- Manifest phrase: now "whats-next (evidence-grounded next-action advice and
  pre-completion checks)" in all four manifests. The first run's bullet
  "unchanged in the diff" no longer holds.
- Negation examples: `cannot`, `don’t`, `none`, `nobody` were removed from the
  list in `test_contract.py` and remain in `test_affirms_negation_tokens.py`
  (4 parametrised cases, all passed).
- critique: `git diff --stat 59bb95ef 7a5e0f65` lists no file under
  `loom-workflow/skills/critique`.
- The 12 earlier behavior cases: hash freeze still asserted in
  `test_behavior_cases_add_completion_report_and_station_cases` (passed).
