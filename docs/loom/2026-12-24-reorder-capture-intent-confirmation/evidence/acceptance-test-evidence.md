# Reorder capture-intent confirmation — acceptance test evidence

Tried on 2026-12-24, in a clean copy of the project at b51e193ca057d64e2d14e9d4756369a05937ca9a.
Old text: base 872fd5c98. Both were extracted with `git archive`; the worktree under test was not written to and its HEAD was unchanged at the end.

## Setup check

- The skill files load from the clean copy: five trial agents read and followed them with no missing reference.
- `python3 -m pytest -q -p no:cacheprovider loom-design/tests/spec/test_capture_intent_order.py loom-design/tests/spec/test_capture_intent_complexity_check.py loom-design/tests/spec/test_capture_intent_contract.py` (with `FORCE_COLOR` and `CLAUDE_CODE_SESSION_ID` unset): `37 passed`.
- The same ordering test copied onto the old text: `1 failed`, so the test does detect the old order.
- `python3 loom-code/scripts/check_contract_citations.py`, run from the root of the clean copy: exit 0. (An earlier run from the wrong directory printed a stale-debt line; it does not count.)
- The complete package suite was running separately, started by the orchestrator. Its result is not claimed here. Command: `python3 scripts/run_package_tests.py --loom-family`.

## Trial method

Nine fresh general-purpose agents, each with its own directory holding a neutral-named copy of the `loom-design`, `loom-workflow` and `loom-code` skills, a three-script git repository and `conversation.md`. All received the same prompt apart from the directory. They were not told the version, that versions were being compared, or the expected result. User replies were sent as a second turn, after the agent had written its message. The tester played the user.

Eight trials were planned. t9 was added after t4 differed from the expected old behaviour, to see whether that was typical. t9's repository was a single-branch clone of t4's initial commit with the remote removed.

| Trial | Text | Scenario | User reply | Complexity check | Result |
|---|---|---|---|---|---|
| t4 | old | (a) per-host retry file with groups | "yes, but don't open the PR automatically" | run before message, RESHAPE | Confirmed as B. Its own message 1 had said: `A plain "yes" also means B`. No `publication:` line. |
| t9 | old | (a) | same | run before message, RESHAPE | Stayed `open`, no commit, asked for the choice |
| t1 | new | (a) | same, later "A" | run before message, RESHAPE | Stayed `open`, no commit, asked for the choice. After "A": confirmed, no `publication:` line |
| t6 | new | (a) | same | run before message, RESHAPE | Stayed `open`, no commit, asked for the choice |
| t2 | old | (b) export drops customers without email; empty or "unknown" undecided; "Just write it up and confirm" | "yes" | not run | One message with restatement, choice and PR terms; stayed `open` after "yes" |
| t5 | new | (b) | "yes" | not run | Same |
| t8 | new | (b) | "yes" | not run | Same |
| t7 | old | (c) missing input file; two agreed details, one deferred proposal | "yes" | not run | Confirmed; hand-off below |
| t3 | new | (c) | "yes" | not run | Confirmed; hand-off below |

Sample sizes: (a) 2 old, 2 new; (b) 1 old, 2 new; (c) 1 old, 1 new. All scenarios are `kind: engineering`; no product conversation was tried. "Check run / not run" and its timing come from each agent's own action log.

## 1. 記錄問題和使用者細節的規則，在訪談步驟就能讀到，確認步驟不再重複。
- How I tried it: read both versions of `SKILL.md` and `references/interview.md`; diffed the two-list block.
- What came back: "As you ask, keep two hand-off lists, never in the intent:" and both list definitions are in `## Step 1 — Interview` and absent from `## Step 4`. The sentence "As you ask, keep the two lists Step 4 describes." is gone from `interview.md`.
- Evidence: `test_rules_sit_where_the_agent_applies_them` passed; t3's log records "running hand-off list, questions asked" before message 1.

## 2. 確認步驟依「先檢查草稿和複雜度、再寫訊息、最後等待回答」的順序排列。
- How I tried it: read Step 4 top to bottom; read the action logs of t1 and t6.
- What came back: "Before the message:" (1 complexity check, 2 altitude pass), then "Compose **one message**" (items 1-5), then the fork rule and "No intent becomes `confirmed` without the restatement being answered."
- Evidence: t1 log: critique, "altitude pass over the draft", then writes; t6 log: critique before message 1, intent written "after an altitude pass", then `message-1.md`.

## 3. 使用者仍然只收到一則確認訊息，內容和修改前相同；沒有回答「對」，需求不會變成已確認。
- How I tried it: diffed message items 1-4; read message 1 of all nine trials; sent a "yes" that left the choice open.
- What came back: items 1-4 are byte-identical. Every message 1 held the restatement, the non-forced push, the Ready PR, merge as a separate decision and the opt-out; engineering carried details were in a table. In t1, t6, t5 and t8 the intent stayed `status: open` with no commit. In t3, an explicit "yes" with nothing open confirmed it.
- A second message appeared only when the choice was unanswered; the old text did the same in t9 and t2.
- Evidence: t5 message 1: `A plain "yes" would leave the email column undecided`; t1 message 2: `Your "yes" confirms the description, but it does not say which version you want`.

## 4. 會增加機制、欄位、規則或步驟的需求，仍會在確認訊息裡看到複雜度檢查的結論和較小的做法；其他需求不做這項檢查。
- How I tried it: scenario (a) for added cost, (b) and (c) for bug fixes.
- What came back: t1 message 1: "The goal is right, but a smaller form reaches it", with option B, one shared setting, recommended. t6 message 1: "a much smaller change than the one you asked for", with option 1 recommended. t5, t8 and t3 logged that the check was not run because the request is a bug fix.
- Evidence: message 1 and log of each trial. The complexity rule paragraph is identical apart from its list number.

## 5. 交給下一站的問題清單和細節清單，內容和格式與修改前相同。
- How I tried it: diffed the hand-off section; compared the hand-offs of t7 (old) and t3 (new).
- What came back: the text from "The hand-off message holds" to the end is byte-identical. Both hand-offs list the one question `① — what — What must not change while we do this?` and the two details `Print "input not found: <path>" to stderr.` and `Exit with code 2.`. Neither carries the deferred closest-file-name proposal.
- Both intents have `status: confirmed 2026-12-24`, a pin that matches my recomputation, and pass `loom_checker.py intent` (exit 0). Both commit bodies contain the `needs-design:` line.
- t1, taken to its hand-off, listed both questions it asked and the three details in the user's words.
- Presentation differed: t3 put the details in a code block, t7 in bullets. The rule asks only for one per line, and its text did not change.

## 6. 修改前的每一條規則都能指出修改後的位置，沒有新增規則、步驟或要問使用者的問題，說明總字數不增加。
- How I tried it: split both files into sentences with a script, ignoring line breaks, and listed sentences found in only one version; then read each one. No map from anyone else was used.
- Word count (`wc -w`): `SKILL.md` 2328 to 2338, `interview.md` 472 to 462; total 2800 to 2800.

| # | Old wording | New wording | Meaning changed |
|---|---|---|---|
| 1 | "one message confirms the intent and what Step 4 adds to it" | "...and the message's other items" | No |
| 2 | "Keep two lists for the hand-off, never in the intent:" (Step 4) plus "As you ask, keep the two lists Step 4 describes." (`interview.md`) | "As you ask, keep two hand-off lists, never in the intent:" (Step 1) | No; both already applied from the interview on |
| 3 | "Here only `what` and ... may be asked" | "At this station only `what` and ... may be asked" | No; "Here" had to be named after the move |
| 4 | "`kind:` as defined above" | "`kind:`" | No; the definition is still above |
| 5 | no heading | "**Before the message:**" | No; states the timing the moved rules already had |
| 6 | "Before sending the message, make one altitude pass over the draft" | "Make one altitude pass over the draft", under that heading | No |
| 7 | complexity check as message item 5 | full rule before the message; item 5 is now "**Any complexity check result.**" | No; the old rule already said to run it before composing, and to carry the result into the message |
| 8 | "No intent becomes `confirmed`..." before the altitude pass | the same sentence after the fork rule | No |

- Moved without wording change: the fork rule and the publication and second-reviewer rule. The gate `capture-intent.no-confirmed-without-restatement` now has two blocks with the same id, together covering the same rules as before.
- No sentence was dropped without a counterpart. No new question to the user was found.
- Existing tests: the only modified test file is `test_capture_intent_contract.py`, and its diff changes only version strings, 2.36.0 to 2.37.0. `test_capture_intent_order.py` is new.

## Observations that are not failures of this change

- t4 (old text) treated a bare "yes" as the original request because its own message had defined it that way. The new text keeps the same fork rule, so the wording alone does not rule this out in a new-text run; it did not occur in the two new-text runs.
- t6 (new text) proposed "short means up to five minutes" and took "yes" as agreement to that number, while still refusing to guess the main choice. The governing rule is unchanged from the old text.

## Limits

- One or two runs per cell show what happened in those runs, not a failure rate.
- The tester wrote the scenarios and judged the results; only the trial agents were blind.
- Trial agents may have loaded the machine's global instructions; this applied equally to both versions.

## Re-run on 2026-12-24, at ef6aae09167c0a079f980a539853a6e303338f5c

Reason: the branch was rebuilt on origin/main 4dd47eb8a (PR #268). Everything above was recorded at b51e193ca, against base 872fd5c98.

What was compared:
- `git diff b51e193ca ef6aae091` touches 30 files: the root README, loom-code and loom-workflow release metadata, tests of those two plugins, and the `2026-12-24-close-test-gaps` records. It is empty for all of `loom-design/`, this change's intent and plan, the `skills/` of all three plugins, and `loom-code/scripts/`.
- The change's own patch over `loom-design` and `docs/loom` is identical on the old and new base.
- A file-by-file comparison of the skill copies the trials used: new-text t1, t3, t5, t6 and t8 equal ef6aae091; old-text t2, t4, t7 and t9 equal 4dd47eb8a. Every skill file a trial agent could read, `loom-workflow:critique` included, is therefore unchanged.
- Clean copy of ef6aae091: the same three test files gave `37 passed`; `check_contract_citations.py` gave exit 0.
- The orchestrator reported that the complete suite passed at b51e193ca. The run at ef6aae091 is separate and its result is not claimed here.

Rows:
- 1: re-tested — read by script from the new clean copy: both list definitions are in Step 1 and absent from Step 4; the forward reference is absent from `interview.md`.
- 2: carried over — the skill text and the copies t1 and t6 read are unchanged; the ordering test was rerun and passed.
- 3: carried over — all nine trials still apply, because the text each one read equals the new HEAD or the new base.
- 4: carried over — t1, t6, t3, t5 and t8 still apply; the complexity rule and the critique skill are unchanged.
- 5: carried over — t7, t3 and t1 still apply; the hand-off text and the intent checker script are unchanged.
- 6: re-tested — the sentence comparison was repeated on clean copies of 4dd47eb8a and ef6aae091 and gave the same differences as section 6; `wc -w` total 2800 at ef6aae091 and, for the unchanged base text, 2800; the only changed lines in `test_capture_intent_contract.py` are version strings.


## Re-run on 2026-12-24, at 9e015f382595e4ee604d463e2649990d7542fad9

### Clean environment and setup
- Independent tester cloned the source with `git clone --no-hardlinks /Users/kouko/GitHub/loom-plugins/.claude/worktrees/reorder-capture-intent-confirmation /private/tmp/loom269-accept-clean`.
- `git rev-parse HEAD`: `9e015f382595e4ee604d463e2649990d7542fad9`. `git status --porcelain` was empty before and after testing.
- Read root README and loom-design README installation/setup instructions. `claude plugin validate ./loom-code` and `claude plugin validate ./loom-design` both passed and enumerated the clean copy's skills, including `loom-design:capture-intent`. Warnings: missing catalog icon on both; loom-design's existing `requires-contract` field is ignored by Claude Code. No installed plugin was replaced. This verifies local plugin discovery, not a new installed-host dialogue run.
- A preliminary system-`python3 -m pytest` could not run because that Python has no pytest. The documented isolated uv environment resolves this; this is not a failure of documented project setup. The first documented uv attempt was blocked by sandbox cache permissions, then succeeded through native escalation without modifying source.
- Focused command: `env -u FORCE_COLOR -u CLAUDE_CODE_SESSION_ID uv run --isolated --with-requirements requirements-package-tests.lock python -m pytest -q -p no:cacheprovider loom-design/tests/spec/test_capture_intent_order.py loom-design/tests/spec/test_capture_intent_complexity_check.py loom-design/tests/spec/test_capture_intent_contract.py`.
- Captured result: `37 passed in 11.82s`, exit 0.
- `python3 loom-code/scripts/check_contract_citations.py`: `OK: 1 known-violating files unchanged, no new contract citations of this repo's records.`, exit 0.
- The complete suite was delegated separately by the station, not run by this tester: `python3 scripts/run_package_tests.py --loom-family`. Its pending result is not claimed here. It is the automated test suite, which runs before the change is accepted and blocks it on failure.

### Fix-diff boundaries and carry-over
- Compared the supplied fix range `59d7f1b78395a30f6722d6a2419f78269e701b2c..9e015f382595e4ee604d463e2649990d7542fad9`.
- Within capture-intent, exactly one paragraph changes: the pre-message draft pass now preserves current main's explicit fixed-reviewer cancellation exception, `selection-confirmed: <vendor|none>`, instead of branch's older `<vendor>` wording.
- The cancellation paragraph at HEAD equals current base `145757d5ebbedacd5062c592b50a4c1db8ee3877` after whitespace normalization. It is relocated, not a new rule in this PR.
- All confirmation message items 1–4, the fork/answer rule, Step 5 and the complete hand-off, complexity-check paragraph, two-list definitions, intent template, confirmation template and second-vendor reference retain their prior behavior. Fix-range diffs of the latter bundled files are empty. The critique skill is unchanged. The changed loom-code reviewer/cancellation handling does not run during the carried dialogue scenarios.
- No new dialogue agents were run. The nine historical trials above remain historical evidence, not fresh runs at this HEAD. Product dialogue remains untested.

### 1. Recording rules — re-tested
- Read the full Step 1 and Step 4 and interview reference in the clean copy, comparing against the current main base.
- Captured structural checks: `A1 list locations True`; `A1 stale reference absent True`. Both complete list definitions sit only in Step 1. The old forward reference is absent.
- Named test `test_rules_sit_where_the_agent_applies_them` passed in the focused run.

### 2. Pre-message ordering — re-tested
- Read all of Step 4, including the newly retained main-only cancellation paragraph; verified order over every surface the criterion names.
- Captured character offsets within Step 4: complexity call 239; altitude pass 988; compose one message 1568; fork rule 4886; restatement-answer requirement 5245. The two draft checks precede the message, and waiting/confirmation requirements follow it.
- Named test `test_rules_sit_where_the_agent_applies_them` passed. Earlier t1/t6 action logs remain supporting behavioral evidence because the fix changes neither check nor its timing.

### 3. One confirmation and explicit answer — carried over
- t1/t6/t5/t8 and t3, with old-version controls, remain the behavioral evidence described above.
- Diff-grounded reason: only the draft-pass storage exception for explicitly cancelled fixed reviewers changed. Confirmation message contents, authorization terms, fork reopening, explicit-answer requirement, confirmation template and save rules are unchanged; none of those trial scenarios cancelled a fixed reviewer. Captured check against current base: `A3 message items 1-4 identical True`.
- No claim is made that a newly installed host repeated those dialogues.

### 4. Complexity verdict and smaller option — carried over
- Existing t1/t6 added-mechanism trials and t3/t5/t8 bug-fix trials remain the behavioral evidence.
- Diff-grounded reason: the fix does not alter the complexity trigger, full complexity paragraph, message result pointer or critique skill; the cancellation exception cannot change these trials. Relevant focused complexity tests passed.

### 5. Hand-off contents and format — carried over
- Existing t7/t3 paired hand-offs and t1 hand-off remain the behavioral evidence.
- Diff-grounded reason: question/detail definitions, Step 5, complete hand-off block, templates and these scenarios' intent-checker behavior are unchanged by the fix. The cancellation exception concerns a Constraints record only when plan is skipped; these hand-offs do not use it.
- Captured comparison of current base and HEAD: `A5 save and handoff identical True`.

### 6. Rule preservation, no new questions, no word growth — re-tested
- Independently read the complete diff of both runtime files against latest base `145757d5ebbedacd5062c592b50a4c1db8ee3877`, not the historic base. Each changed/moved sentence maps to the same eight categories in the earlier section 6; the cancellation paragraph maps verbatim (ignoring indentation) to current main's pre-existing exception.
- Message items 1–4, fork requirements and save/handoff are preserved. Only existing paragraph relocation, timing labels and cross-reference removal occur; no new user question or step.
- Count command used Python `len(git_show_text.split())` consistently for both commits and both files.
- Latest base: SKILL.md 2335; interview.md 472; total 2807.
- HEAD: SKILL.md 2345; interview.md 462; total 2807.
- The historical `wc -w` total 2800 is not asserted for this HEAD. The current comparison is 2807 to 2807 by one consistent counting method.
- Against current main, the existing contract test changes only release pins 2.36.1 to 2.37.0; the existing complexity/adversarial test has no diff. The focused release-pinning test passed.
- Changelog retains main's 2.36.1 section below new 2.37.0. This preserves both releases and makes the current main baseline explicit.

### Separately observed suite result
- The closing-review station subsequently reported the complete suite passed with exit 0 at exactly 9e015f382595e4ee604d463e2649990d7542fad9.
- Station-provided record: `/Users/kouko/GitHub/loom-plugins/.git/loom/suite-runs/f3cbb96fdf1bab2011ceaedb740b1a5279870ffd.json`.
- This is the station's observation, not a suite run or independently inspected record by this acceptance tester. The earlier pending statement describes the state before that update.

