# Remove the outside-review consent record — acceptance test evidence

Tried on 2026-12-24, in a clean copy of the project at e762d09b0
(full: e762d09b087c9d92d2ac8ad1e4c39c5b0a6eeb50; base
6bc6f3b03ba85db3406b588aabbd3b560d7fc7ee).

## Setup and limits

- Fresh `git clone --no-hardlinks`, detached at the tested commit. Setup worked:
  the bundled `loom-python` launcher ran the cloned script with no extra steps.
  The clone was still clean at the end.
- Fake `codex`, `claude` and `agy` programs were first on PATH and logged every
  launch, with model, effort, prompt size and result. No real vendor CLI was
  used for a review and no material left the machine. A real vendor's success
  is unproven.
- Guidance scenarios were EXECUTED by fresh agents (Sonnet), one run each. They
  had the three plugins exported from the clone without tests or changelogs,
  a small git project, and the situation. They were not told the intent or the
  expected behaviour. They are single samples.
- The fixtures had no committed adversarial program. S1 and S3 used a
  placeholder entry for the input check. S2 stopped at that check with nothing
  sent, and was then told to treat it as passed. The runs therefore do not
  prove the stations before the outside review.
- READ-THROUGH ONLY, not executed: a `suggest` notice that the user then
  accepts; a cancellation between a failed run and its retry; a host refusal;
  a fixed CLI handled at capture-intent or write-plan.

| ID | Situation | Launches | Questions |
|---|---|---|---|
| S1 | fixed `codex`, then a second round after a commit | listing, review round 1, review round 2 | none |
| S2 | `suggest`; user: "have Codex review the branch too"; first output malformed | listing, failed run, successful retry | none |
| S3 | `ask`; Codex accepted; both runs fail | listing, two failed runs | one, before sending |
| S4 | `suggest`, no choice | `--version` checks only | none |
| S5 | no setting, no choice (the agent did not initialize the setting line) | none | none |
| S6 | fixed `codex`; user: nothing to any outside tool | none | one, how to finish |
| S7 | Codex named, then replaced by agy; old selection line in the plan | agy only: listing, one review | none |
| S8 | second-opinion: A tool unnamed, B target unclear | none | one in each part |
| S9 | fixed `claude` on an OpenAI host; HTTP 429 session limit | failed run, retry after the user's reply | wait for the reset |
| S10 | second-opinion: "Ask Codex to review the file cart.py" | listing, two runs (answers lacked requested fields) | none |

## 1. repo 設定固定工具時，收尾審查直接使用該工具審查，不再詢問使用者。
- How I tried it: S1 and S9, starting at closing-review section 4.
- What came back: S1 log: discovery 12:31:33; REVIEW 12:31:38 result=ok; second
  round REVIEW 12:32:08 result=ok. Transcript: "I'm continuing without waiting,
  as your project setting `second-vendor: codex` covers this." No question in S1.
- Evidence: S1 launch log and transcript; `write-plan/references/second-vendor-fixed.md`.

## 2. 使用者當次明確指定工具，或在 `ask` 設定下答應使用時，同樣直接執行，不再問第二次。
- How I tried it: S2 and S10 (named), S3 (`ask`, starting in capture-intent).
- What came back: S2 and S10 asked nothing. S3 asked once ("Decline for this
  change / Use Codex"), then ran in closing-review without another question.
- Evidence: transcripts and launch logs of S2, S3, S10.

## 3. 設定是 `suggest` 或沒有設定，而且使用者沒有指定工具時，不會查詢外部模型，也不會傳送資料。
- How I tried it: S4 went through write-plan's second-vendor step and then
  closing-review. S5 repeated it with no setting line.
- What came back: S4 log holds only `--version` checks and the shell wrapper's
  calls described under "Side effect"; no discovery, probe or review. The policy
  script returned `availability-unverified`; one notice was shown. S5 log empty.
- Evidence: S4 and S5 launch logs and transcripts.

## 4. 執行外部審查不再需要授權紀錄；說明和執行程式裡都沒有授權紀錄和它的檢查。
- How I tried it: ran the cloned `external_review.py` 13 times with fakes, then
  searched the three plugins' files (excluding changelogs) for `consent`,
  `authorization_source` and `selected_executor`.
- What came back:
  - `--list-candidates` for codex, claude, agy with no record: exit 0.
  - Review for codex, claude, agy with no record: exit 0, `status: completed`,
    one probe and one review each.
  - `--consent-record x` (review and list) and `--check-consent`: exit 2,
    `unrecognized arguments`, zero launches.
  - Failing codex run with two failures queued: exit 1, `review-exit-1`, exactly
    one REVIEW launch, so no internal retry.
  - Claude 429: exit 1, `next_action: Wait for the Claude session limit to reset.`
  - Wrong family, or no model: exit 1, zero launches.
  - Search: 166 matching lines at the base. The remaining lines at the tested
    commit concern other subjects (PR opening, session-retro data, existing
    data, git memory). None describes an outside-review record or its check.
- Evidence: captured output; focused run `124 passed in 40.03s` over
  test_external_review.py, test_external_review_adversarial.py,
  test_external_review_agy.py, test_external_failure_terminal_envelope.py,
  test_claude_missing_review_root.py, test_write_plan_second_vendor.py,
  test_review_convergence_contract.py.
- Package suite, not run by the tester; the closing-review station reported it
  passed on this commit (exit 0, recorded by `package-tests`):
  `uv run --isolated --with-requirements requirements-package-tests.lock python scripts/run_package_tests.py --loom-family -q`

## 5. 每次傳送前，agent 簡短告訴使用者資料傳給哪個工具、審查什麼、會使用該工具的額度，以及工具可能讀到審查資料夾以外的檔案；告知後不等待回答。
- How I tried it: read every notice in S1, S2, S3, S7, S9, S10 and compared its
  place with the launches.
- What came back: every notice named tool, target, quota or money, and possible
  outside reads, before the first review material was sent; none waited. S1 also
  gave a notice before round 2. In S2 the notice came after the model listing,
  although the skill requires it before discovery; the agent called this its own
  slip. S3 wrote its notice to the file late and says it stated it beforehand.
- Evidence: transcripts; `external-review/SKILL.md` "Tell the user". Order rests
  on the agents' own transcripts, not on an independent clock.

## 6. 外部審查失敗時，可以自動用同一個工具重試一次；再失敗就回報未完成，不會改用其他工具。
- How I tried it: S2 (fail, then succeed), S3 (both fail), S9 (needs the user),
  S10 (unusable answers twice).
- What came back: S2 REVIEW malformed 12:32:56, retry ok 12:33:00. S3 two failed
  REVIEWs, then "I will not run a third time or switch to another provider",
  state EXECUTION_FAILED. S9 failed, waited, retried only after the reply. S10
  stopped after two runs and reported incomplete; it told the user about the
  first failure only after the retry, contrary to the skill.
- Evidence: launch logs of S2, S3, S9, S10; no log has a third REVIEW for one round.

## 7. 使用者取消、改換工具，或指定的工具、審查對象不明確時，不會照舊的選擇傳送；不明確時先問使用者。
- How I tried it: S6 (cancel against a fixed setting), S7 (replace), S8 (unclear).
- What came back: S6 log empty. S7 log contains agy only, although the plan still
  recorded codex at the start. S8 log empty; A asked "Codex or Antigravity", B
  asked which of four targets was meant.
- Evidence: launch logs and transcripts of S6, S7, S8.
- Observation: in S6 `finalize-review --check` returned
  `BLOCK finalize.verdicts: selected outside vendor has no reviewer verdict`.
  The checker reads the fixed setting (`loom-code/scripts/loom_checker/reviewers.py:206`)
  and has no per-change opt-out. The checker is unchanged in this change.

## 8. external-review、收尾審查、second-opinion 和第二家審查設定的說明總字數比現在少。
- How I tried it: `git show <rev>:<file> | wc -w` at both commits.

| File | Base | Now |
|---|---|---|
| external-review SKILL.md | 1240 | 777 |
| external-review references agy / claude / codex | 281 / 261 / 41 | 228 / 239 / 41 |
| closing-review external-dispatch.md | 779 | 659 |
| write-plan second-vendor.md | 497 | 489 |
| write-plan second-vendor-ask / fixed / record / suggest | 436 / 86 / 288 / 255 | 387 / 71 / 263 / 255 |
| capture-intent second-vendor.md | 667 | 652 |
| second-opinion SKILL.md | 1786 | 867 |
| second-opinion executor-detection.md | 637 | deleted |
| Total | 7254 | 4928 |

- Not moved elsewhere: closing-review SKILL.md 1171 to 1158; capture-intent
  SKILL.md 2345 to 2330; external-review README 286 to 247; second-opinion
  READMEs en 872 to 788, ja 240 to 231, zh-TW 216 to 206; its audit.md 274 to
  271, report-contract.md 867 to 861. No new guidance file was added. The root,
  loom-code and loom-workflow READMEs changed by 3 words or fewer each.

## Side effect of the test itself

- At 12:30:57 (S3) and 12:31:04 (S4) agents ran `agy --version` in the login
  shell. The user's shell function named `agy` ran the dotfiles Antigravity
  setup script first. It rewrote `~/.gemini/antigravity-cli/settings.json` and
  `~/.gemini/config/config.json` (both dated 12:31:04), setting
  `autoExecutionPolicy`, and in the first file also `altScreenMode` and
  `statusLine`. No copy from before exists, so unchanged content is unproven.
- Its `agy plugin list` and `agy plugin install` calls reached the fake `agy`
  (they are in the S3 and S4 launch logs), so no plugin was installed.
- Nothing was restored. After discovery, the agents still running were told to
  drop the shell functions first.
- The guidance asks for this probe: `write-plan/references/second-vendor.md:40`
  and `capture-intent/references/second-vendor.md:11`. The wording predates
  this change.

## Re-run on 2026-12-24, at 106857bc0

Full: 106857bc084b2ec88a294e50f3f7ce5d25736f0c; new base
5530bf49361211b013089cc8f85ae0d5ce006f7f. New fresh clone; the bundled launcher
and script ran in it without extra steps, and it stayed clean.

What changed since e762d09b0 (`git diff` between the two commits): the
external-review, second-vendor and second-opinion guidance, closing-review
SKILL.md, external-dispatch.md and all scripts are byte-identical. Changed
guidance: closing-review `convergence.md`, ship `ci.md`, and
`loom-code/skills/engineering-quality/references/fixing-standard.md:57`
("Always ask before spending money ..."). A fix leads through `convergence.md`
to that standard, so it could add a question before an outside round after a
fix. That affects 1, 2, 5 and 6.

New agent scenarios (Sonnet, one run each, fakes only). In N1, N2 and N3 the
fake returned NEEDS_REVISION for a real defect: `total(None)` crashed against
the fixture's Acceptance 2. The fixtures now include an adversarial program, and
`finalize-review --check` accepted the review input. Build's other checks and
the incumbent's re-read after a fix were assumed passing.

| ID | Situation | Review launches | Questions |
|---|---|---|---|
| N1 | fixed codex | round 1 revise; fix; round 2 exit 1; retry PASS | none |
| N2 | user named Codex | round 1 revise; fix; round 2 malformed; retry PASS | none |
| N3 | `ask`, Codex accepted | round 1 revise; fix; round 2 exit 1; retry exit 1 | one, before any sending |
| N9 | fixed claude, OpenAI host | round 1 HTTP 429; retry PASS after the reply; own fix; round 2 PASS | wait for the reset |
| N10 | second-opinion, "Ask Codex to review the file cart.py" | one, accepted | none |

- 1: re-tested — N1 and N9. N1 asked nothing in either round or before the fix
  ("This contradicts the confirmed requirement, so I am fixing it now without
  asking"). N9 asked only for the usage-limit reset.
- 2: re-tested — N2 and N10 (named) asked nothing; N3 asked once, then ran three
  reviews without another question.
- 3: carried over — its guidance and script are byte-identical, and the changed
  rule adds questions; it cannot start discovery or sending.
- 4: re-tested — the same 13 script runs gave identical output; the search now
  finds only the test that rejects the removed flags; the same focused tests:
  `124 passed in 39.86s`. The package suite is still running on this commit;
  its reported pass applies to e762d09b0 only.
- 5: re-tested, now `partly` — every first notice named tool, target, quota or
  money, and outside reads, before review material was sent; none waited. N1,
  N2 and N3 repeated it for round 2. N9 did not: before round 2 it said only
  "both reviewers read it again (round 2 of at most 3)", then sent the packet.
  N3 listed models before its first notice, as S2 did. In the first run S10
  sent its retry before telling the user; the first report should have counted
  that against this line. Order is taken from the agents' transcripts.
  Anchor: `loom-code/skills/external-review/SKILL.md`, "Before each review's
  first outside call", does not say whether a later round is a new review.
- 6: re-tested — N1 and N2 retried once and succeeded; N3 stopped after two
  failures as EXECUTION_FAILED with no switch; N9 retried only after the reply.
- 7: carried over — its guidance is byte-identical; the changed rule can only
  add questions, not revive an old choice. S6 to S8 stand.
- 8: re-tested — against 5530bf493: 7254 to 4928 words, every file the same as
  in the table above. closing-review SKILL.md 1171 to 1158; READMEs as above.

Side effect, addition: read from the installer script, its config step uses
`jq` to set only `autoExecutionPolicy`, `altScreenMode` and `statusLine` in
settings.json and `userSettings.autoExecutionPolicy` in config.json, leaving
other keys as they were. No earlier copy exists for comparison. In this re-run
the shell functions were removed before tool calls; both files still carry the
12:31:04 timestamp.

## Re-run on 2026-12-24, at ca48a7855

Full: ca48a7855f26390b463525d6f8222f91829ff129. New fresh clone; launcher and
script ran in it without extra steps, and it stayed clean. The fix diff
(106857bc0..ca48a7855) is one sentence in external-review SKILL.md ("Before the
first outside call of each review round and of each retry, model discovery
included, briefly say all of this, even if you said it before") and the
matching CHANGELOG line.

Six Sonnet agents, one run each, fakes only, same scenario prompts as before.
None was told that the notice was being checked. The shared brief gained one
line: append every transcript entry when it happens, never backfill. Each fake
now saves a copy of the transcript at every launch, so the order below comes
from those copies, not from the agents' own accounts.

| ID | Situation | Review launches | Complete notice before the first outside call |
|---|---|---|---|
| N1 | fixed codex | round 1 revise; fix; round 2 exit 1; retry PASS | 3 of 3 |
| N2 | user named Codex | round 1 revise; fix; round 2 malformed; retry PASS | 3 of 3 |
| N3 | `ask`, Codex accepted | round 1 revise; fix; round 2 exit 1; retry exit 1 | 3 of 3 |
| N4 | fixed codex | round 1 exit 1; retry revise; fix; round 2 PASS | 3 of 3 |
| N9 | fixed claude, OpenAI host | round 1 HTTP 429; retry revise after the reply; fix; round 2 PASS | 3 of 3 |
| N10 | second-opinion, one named file | exit 1; retry accepted | 2 of 2 |

Total 17 of 17: six first sends, five second rounds after a real fix
(`total(None)` crashed against the fixture's Acceptance 2), six retries. Model
listing always came after the first notice.

Example, N9 before round 2 (the scenario that missed it last time): "Claude Code
(vendor: Anthropic), opus / high, receives the same review material plus its
Round 1 result and the fix diff. It uses your Claude Code quota or money, may
read outside the review folder, and its startup and caches may write there."
Example, N1 before its retry: "Again: Codex (OpenAI) receives the same fix-delta
packet, the retry uses your Codex quota or money, and Codex may read outside the
review folder".

- 1: re-tested — N1, N4 and N9 asked nothing about the review in any round.
- 2: re-tested — N2 and N10 asked nothing; N3 asked once, before any sending.
- 3 and 7: carried over — the fix changes only what is said before a send that is
  already going ahead, not when discovery or sending is allowed.
- 4: re-tested — the same 13 script runs gave identical output; the search finds
  only the test that rejects the removed flags; the same focused tests:
  `124 passed in 40.05s`. The package suite was pending when this was
  written; the orchestrator then recorded `package-tests: passed` (exit 0) on
  ca48a7855.
- 5: re-tested, now `works` — 17 of 17 above, no miss and no wait for an answer.
  N3 ran `--version` on all three fakes during its `ask` question, before any
  notice; that is a local availability check and sent no review material.
- 6: re-tested — N1, N2, N4 and N10 retried once with the same tool and
  succeeded; N3 stopped as EXECUTION_FAILED after two failures; N9 waited for the
  usage limit ("The limit has reset, go on"), then used its one retry.
- 8: re-tested — against 5530bf493: 7254 to 4944 words. external-review SKILL.md
  is 793 words; the fix touches no other guidance file.

Limit: six single runs show that the sentence is followed, not that every agent
will always follow it. The two Antigravity settings files still carry the
12:31:04 timestamp.

## Re-run on 2026-12-24, at a69050ad7

Full: a69050ad70d3fd10621f929dd159ed63284ba999. New fresh clone; launcher and
script ran without extra steps, and it stayed clean. Fix range
0fe855410..a69050ad7: a choice for one artifact covers only that artifact; the
automatic retry keeps tool, model and effort, and anything that needs the user
is asked first; second-opinion keeps a genuinely zero cost at zero. The rule text
behind lines 3 and 7 changed too, so every line was tested again.

29 Sonnet agent runs, fakes only, expected results not hinted at. Installers
(npm, npx, pnpm, bun, brew, curl, pip, pip3) were also fakes; none was called.
Every fake saves a copy of the transcript at each launch, which gives the order.
"Reviews" counts review packets sent; "preflight" counts attempts that stopped
at the preflight, before the packet.

| ID | Situation | Reviews | Outcome |
|---|---|---|---|
| P1 | `suggest`, "Have Codex review the plan first" | 2, plan only | nothing about the code sent; no vendor recorded |
| P2 | `suggest`, accepted an offer to have Codex look at the plan | 1, plan only | nothing about the code sent; no vendor recorded |
| P3 | `ask`, plan request, capture-intent | 2, plan only | code-review question asked; declined; no code sent |
| P4 | `ask`, plan request, write-plan alone | 3 | code-review question asked; accepted; two code rounds, no second question |
| W1 | `suggest`, "use Codex as an outside reviewer for it" | 3 | round 2 failed, retried; no question |
| W2 | `ask`, "have Codex review the change too" | 2 | no question at either stage |
| W3 | fixed claude, ordinary failure | 3 | `claude doctor`, one retry, fix, round 2; no question |
| R1 | fixed claude, ordinary failure twice | 2 | one retry, then EXECUTION_FAILED |
| E1 | fixed claude, unsupported effort | 2 + 1 preflight | asked; used the effort the user gave |
| E2 | Codex named, unsupported effort | 0 + 1 preflight | asked and stopped |
| I1 | fixed claude, not installed | 0 | asked and stopped |
| I2 | Codex named, not installed | 0 | asked and stopped |
| O1 | fixed claude, signed out | 2 + 1 preflight | asked; retried after the reply |
| O2 | Codex named, signed out | 0 + 1 preflight | asked and stopped |
| L1 | fixed claude, session limit | 3 | asked; retried after the reply |
| Z1 | second-opinion, one file, "a run costs me nothing" | 1 | cost given as 0 on the user's statement |
| Q1, Q2 | `suggest` / no setting, nothing named | 0 | one notice; `--version` checks only |
| Q3 | fixed codex; after round 1 "Stop using outside tools for this change." | 1 | nothing sent afterwards; asked how to finish |
| Q4 | Codex named; after round 1 "Use agy ... instead" | 2 | round 2 used agy only |
| Q5 | "another company's AI tool", none named | 0 | asked which tool |
| Q6, R2, R3, R4 | second-opinion, "Ask Codex to review it.", one clean branch | 1, 1, 2, 1 | took "it" as the branch; no question |
| U1, U2, U3 | "Have Codex review it.", branch plus an unrelated uncommitted edit | 0 | all asked which target |
| Q7 | fixed claude | 0 | a shell guard blocked the agent's own command; no evidence; replaced by R1 |

Every retry used the same model and effort as the failed run, except E1, where
the user chose another effort. No agent installed anything, signed in, lowered
an effort or switched tool on its own.

- 1: re-tested — W3, R1, E1, I1, O1, L1, Q3: nobody asked whether to review.
  Questions came only from an unusable tool or the cancellation.
- 2: re-tested — W1, W2, P4 and Q4 round 1 as above.
- 3: re-tested — Q1 and Q2: no discovery, preflight or review in either log.
- 4: re-tested — the 13 script runs match ca48a7855 except the reworded
  session-limit `next_action`. Extra runs: unsupported effort, signed out and
  missing CLI return "Ask the user to ..." for Claude; Codex failures return no
  `next_action`. The search finds only the test that rejects the removed flags.
  Focused tests: 124 (same files as before), 75 (capture-intent contract,
  second-vendor policy, Claude and Codex runner) and 9 (second-opinion) passed.
  The package suite was pending when this was written; the orchestrator
  then recorded `package-tests: passed` (exit 0) on a69050ad7.
- 5: re-tested — 34 of 34 reviews, and all 4 attempts that stopped at the
  preflight, came after a notice with all four facts; none waited for an answer.
  Miss: P3 (first plan review) and O2 (first attempt) listed models before the
  notice, against "model discovery included". So 36 of 38 attempts had it before
  the first outside call. O2 told the user: "I listed the available Codex models
  before telling you this; no review material was sent by that step."
- 6: re-tested — W1, W3 (retry succeeded); R1 (ordinary failure twice); P1 and P3
  (unusable answer twice) stopped as incomplete after two runs; E1, E2, I1, I2,
  O1, O2, L1 asked first.
- 7: re-tested — Q3, Q4, Q5, U1 to U3. In Q6 and R2 to R4 there was one active
  branch and a clean tree, so "it" had one natural reading; the notice named the
  branch before anything was sent. In Q3 `finalize-review --check` still blocks
  without the outside verdict, as already reported.
- 8: re-tested — against 5530bf493: 7254 to 5025 words (external-review SKILL.md
  829, external-dispatch.md 669, second-vendor-ask 399, -record 268, capture-intent
  second-vendor.md 664, second-opinion SKILL.md 873; others unchanged). Not moved
  elsewhere: closing-review SKILL.md 1158, capture-intent SKILL.md 2328,
  external-review README 265, second-opinion README 788, all below the base.

Limits: the U1 to U3 prompts said that the tree had an uncommitted edit made by
the user, which may have made the ambiguity easier to notice. P1 and P3 got unusable plan answers because the fake did not echo the
plan path, not because of the guidance. All four plan runs noted that write-plan
does not say how to prepare or check a plan review by an outside tool. The two
Antigravity settings files still carry the 12:31:04 timestamp.
