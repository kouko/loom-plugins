# Reduce stops after confirmation — acceptance test evidence

Tried on 2026-12-30, in a clean copy of the project at 77ff7f9586eab74a3f505b1ba6e14dcc4dd4a5d6.

A first run by two testers was at 23e44f1d and a second run at 3b340cef, after the
fix round, and a third at a2c8d642, after a wording trim and a merge of the trunk.
This file gives the state after the withdrawal fix (b98d9396) and a small follow-up
(77ff7f95). Base for every comparison: origin/main at 6d46fa99.

## Shared setup
- Fresh clone outside the repository, detached at the commit above; `git status` stayed clean.
- Loads: `loom-python --ready --help` from the clone lists every command; the
  session-start hook run from the clone prints valid output.
- Focused tests at a2c8d642 (the re-run section below gives those of this commit): test_github_rules, test_land_close_out, test_land_merge,
  test_loom_publish, test_ship_close_out, test_evidence_drift_guards,
  test_acceptance_test_report_shape, test_write_plan_station_text,
  test_contract_manifest (loom-code/tests) and
  loom-design/tests/spec/test_capture_intent_contract.py: `384 passed in 59.67s`.
  test_session_start_words, test_session_start_loom_code_only_entry,
  test_verification_status, test_adversary_protocol, test_selection_finalize:
  `127 passed in 240.92s`.
- Merge fixtures: each has a bare local origin, a trunk checkout, a linked change
  worktree, a pinned intent, a plan, a spec, a real program and a probe. The real
  finalize-review writes the attestation; the real land runs with real git. 25
  scenarios with a fixed expectation ran at the first commit; 33 ran here, 0 mismatches.
- Stand-ins: GitHub is a fake `gh` that acts on the local bare origin; reviewer
  verdicts are fixture input; land and open-pr were called through Python with the
  executable lookup pointed at the fake. No row was sampled.

## 1. 攻擊測試讓測試總行數增加、又沒有重複或失效的測試可刪時，說明要求 agent 繼續做，並在 PR 寫明增加的行數和原因；說明裡沒有任何地方要求為此詢問使用者。
- How I tried it: read the guidance and searched skills, agents, hook, manifest and READMEs for test-line growth and "ask the user".
- What came back: "remove the duplicate or dead tests it names; if none, keep the new tests and continue"; "if none, the new tests stay"; "When test lines grew, state under Verification how many, by `git diff --numstat` against the merge base, and why". No place asks. The full guidance diff since the search adds no such question.
- Evidence: build/references/integration.md:19-21, build/references/adversarial.md:84-85, ship/references/draft.md:44-45.
- Limit: guidance checked as text; no live Build session was run.

## 2. 說明寫明攻擊測試最多五支，沒有「使用者可以放行更多」的說法；超過五支時檢查程式仍會擋下。
- How I tried it: throwaway repo; `finalize-review <change-id> --check` with 5, then 6 committed programs, the plan also recording a user permission for a sixth.
- What came back: 5 programs: no count refusal. 6 programs: "BLOCK adversarial.proportionate: 6 probe programs for this change ...; at most 5 are allowed", exit 1.
- The CLI trial above ran at 23e44f1d. At a2c8d642 the full finalize-review was tried again through the named tests; its code is unchanged since: 5 accepted, 6 refused.
- Evidence: adversarial.md "at most five programs; the checker currently refuses more"; tests test_cap_probe_programs_pass_and_one_more_is_refused and test_a_shell_probe_program_counts_against_the_cap.

## 3. GitHub 缺少保護規則或範本時，流程不詢問使用者、繼續開 PR，並在結果中寫明缺少什麼；只有使用者主動要求時才設定。
- How I tried it: ran the real `github-rules` against simulated GitHub answers for four cases, then followed ship/references/open.md: in one fixture repository without rules and one without the template, ran `github-rules`, then the real `open-pr --intent ...`.
- What came back:
  - Both rules missing: exit 0, "loom: main does not require a pull request (administrators included)", "loom: main does not require the check ...", then "report what is missing and continue. The setup below is optional: only when the user asks for it and an administrator agrees ...".
  - Only the check missing: exit 0, that one line and the same suggestion.
  - Template missing: exit 0, "loom: template not on main — land it first, then add the rules", then "Report the missing template and continue; setup is optional, only when the user asks for it."
  - Rules unreadable: exit 0, "could not confirm GitHub rules for main (...)".
  - Every GitHub call of `github-rules` was read-only.
  - `open-pr` afterwards, both fixtures: exit 0, "PR awaiting merge: .../pull/7", "Required CI passed"; PR state OPEN.
- Guidance: open.md "Give a missing rule or a `template not on <trunk>` line one line, without asking. ... Neither delays the PR. Set up either only when the user asks", then explicit agreement. No other place asks about these rules.
- Why this supports `works`: the row states what the flow does and reports, and the shipped command, the PR-opening command and the guidance are the real ones. Only GitHub's answers are simulated. The code that reads and classifies those answers is identical to the base; the diff of github_rules.py changes two suggestion texts. Against the real, protected repository the first run read the rules correctly.
- Limit: no real repository without rules or template was reachable; GitHub's real "missing" answer was not observed.

## 4. 確認需求的訊息說明「對」和「對，通過就合併」兩種回答與各自的結果；只回答「對」不會被記成同意合併。不論有沒有安裝 loom-design 都一樣。
- How I tried it: read both confirmation procedures; wrote an intent for each answer from each plugin's template, pinned and committed it, ran `intent`.
- What came back: both state the two answers and each result, and both say "Only the second answer writes `automatic, then merge` ...; a plain yes, silence, an unanswered dialog, an ambiguous answer or one adding another condition ... never does". All four intents exit 0.
- Evidence: loom-design capture-intent/SKILL.md Step 4 item 7 and Step 5; loom-code write-plan/references/confirm-intent.md item 6 and On "yes"; tests test_both_answers_and_results_are_stated, test_plain_yes_never_writes_merge.
- Limit: no live confirmation dialogue with a person.

## 5. 選了「通過就合併」並記錄後，在新的對話中接手同一個變更，不需再問就能合併；沒有這項紀錄、使用者也沒有另外要求合併時，合併前仍會詢問。
- How I tried it: read only the repository and the shipped guidance, as a new conversation would, and followed them to `land --accepted-by <name> --close-out`.
- What came back: with `automatic, then merge` recorded: rc=0, "Merged PR #7", "Trunk main fast-forwarded", worktree and both branches removed.
- Guidance, positive: land.md "A committed intent, unchanged since its confirmation, makes one in any conversation, by its `publication: automatic, then merge ...` line"; close-out.md "Run these steps in order without asking another question, unless a stop above or in step 5 applies". The session-start text now names the recorded answer too.
- Guidance, negative: land.md "Plain `automatic`, a missing line and any other text leave the acceptance question to ask" and "without a close-out request, always ask for acceptance (decision point ③) before running land".
- Program: with plain `automatic`, land with and without `--close-out` merges (rc=0); with no line, land without `--close-out` merges (rc=0). Asking first is enforced by guidance only.
- Withdrawing only the merge, by ship/SKILL.md §1 (field back to `automatic`, pin recomputed with the command in build/SKILL.md, intent committed alone under the canonical subject):
  - Edited, not committed: land `--close-out` rc=1 "the working intent differs from HEAD's".
  - Committed (two lines changed): `intent` check rc=0; land `--close-out` rc=1 "verification stale".
  - finalize-review with the old acceptance report: BLOCK intake.commit-identity, so acceptance testing runs again.
  - With a new acceptance report: finalize-review rc=0, no request to reconfirm. The line reads plain `automatic`, for which land.md always asks before the merge.
  - Control, committed without renewing the pin: BLOCK intake.intent-version "re-confirm the intent", the problem the reviewer reported.
- Limit: no separate agent was started for the new conversation.

## 6. 選了「通過就合併」後需求又被修改、但沒有重新確認時，不會依先前的同意自動合併。

| Case | Result |
|---|---|
| Edited and committed before review | finalize-review BLOCK intake.intent-version; land rc=1 "verification absent" |
| Edited and committed after review | land rc=1 "verification stale" |
| Edited, pin recomputed, committed under another subject | finalize-review BLOCK intake.intent-version; land rc=1 stale |
| Plain `automatic` changed to `automatic, then merge` without reconfirming | same two refusals |
| Requirement edited, not committed, consent line kept (merged at 23e44f1d) | land rc=1 "the working intent differs from HEAD's and must be committed first"; no merge; the edit survives |
| Same edit, staged only | same refusal |
| Uncommitted edit to Constraints | same refusal |
| Intent file deleted, not committed | same refusal |
| Consent withdrawn, or edit plus withdrawal, not committed | same refusal |
| Plain `automatic` with an uncommitted requirement edit, `--close-out` | same refusal |
| Working copy differs only in CRLF line endings | rc=0, merged (no false stop) |
| Merge withdrawn together with a requirement edit, committed without the user's confirmation | finalize-review BLOCK intake.intent-version; land rc=1 stale |
| Reconfirmed with the second answer, re-tested | rc=0, merged |

- ship/SKILL.md §1 limits the withdrawal commit: "change nothing else, because requirement edits still need the user's confirmation".
- Guidance only: a re-pin under the canonical confirmation subject cannot be told from a real reconfirmation.

## 7. 規格有操作流程，而且每個流程都有通過的驗收結果時，依事先同意合併不會再停；任何一個流程沒試過、只通過一部分或失敗時，合併指令會擋下並指出是哪一個。
Spec with UI-1 to UI-3 under `###` headings, an indented table and an indented Mermaid diagram.

| Case | `land --accepted-by <name> --close-out` |
|---|---|
| All rows works | rc=0, merged |
| UI-2 fails / partly / not verified | rc=1 "Acceptance UI-2 is recorded fails (partly, not_verified), not works" |
| UI-3 row missing from the report | finalize-review rc=1 "no row for UI flows: UI-3"; land rc=1 "verification absent" (flow not named by land) |
| UI-2 row removed after the review | rc=1 "stale (acceptance test report has no row for UI flows: UI-2)" |
| Extra flow without an id | rc=1, quotes the flow |
| No flow numbered | rc=1 "without a `UI-<n>` id no recorded status covers it" |
| Unindented table | rc=1, quotes the table line |
| Acceptance testing skipped by instruction | rc=1 "no recorded status: UI-1, UI-2" |
| `N/A — internal refactor` | rc=0, merged |

Every refusal left origin/main at the base commit.

## 8. 驗收條件沒通過、缺少驗收報告、審查紀錄過期、動到既有資料時，依事先同意合併仍會和現在一樣停下或先補做。
- Acceptance 1 fails: land rc=1 "Acceptance 1 is recorded fails, not works; next: Stop before the merge and ask the maintainer the acceptance question".
- Report never written: finalize-review BLOCK finalize.acceptance; land rc=1 "verification absent; next: Obtain missing or stale verification".
- Report deleted, code changed, flow added or verdict edited after review: land rc=1 "verification stale (...)", same next step.
- Existing data disclosed, all rows works: the program merges (rc=0). Guidance stops earlier: close-out.md step 5 "The request is spent, so ask the acceptance question, when the existing-data section discloses something". That clause exists at the base too. Enforced by guidance only.

## 9. loom-code 與 loom-design 的 skill 和 agent 說明合計字數不比修改前多，檢查程式的規則數也不增加。
- How I tried it: every `*.md` under loom-code/skills, loom-code/agents and loom-design/skills (loom-design has no agents folder), `wc -w` on both sides; `loom_checker.py --list-rules` on both sides.

| Count | Before (6d46fa99) | After | Difference |
|---|---|---|---|
| Without READMEs, 135 files, `LC_ALL=C` | 79371 | 79362 | -9 |
| Without READMEs, UTF-8 (this machine's default) | 80403 | 80396 | -7 |
| Without READMEs, only tokens holding a letter or digit | 75724 | 75705 | -19 |
| With skill READMEs, 153 files, `LC_ALL=C` | 83363 | 83358 | -5 |
| With skill READMEs, UTF-8 | 84395 | 84392 | -3 |
| Rules | 31 | 31 | 0, same ids |

- Every way of counting is lower than before, with and without the skill READMEs, so the result does not depend on the choice. At 3b340cef three of them were higher; the wording trim closed that.

## Older problems, tried on the base and here
- An intent whose Acceptance section holds a fenced block quoting a `## ` line: the parsed section ends there and drops the later Acceptance lines. Same on both versions.
- Removing the whole `publication:` field and committing, as the guidance says at the base and here: finalize-review then blocks with intake.intent-version and asks to reconfirm unchanged requirements. Same with the base checker and this one.
- The confirmation pin of the same intent with LF and with CRLF line endings differs. Same on both versions. An actual checkout with converted endings was not tried.

## Re-run on 2026-12-30, at 3b340cef
- 1: carried over — `git diff` from 23e44f1d is empty for the build and ship guidance and the agents; the guidance was read again.
- 2: carried over — the same diff is empty for the guidance and the rule checks; the named tests ran again and passed.
- 3: re-tested — simulated GitHub answers and a PR opened in both cases; was `not verified`.
- 4: carried over — both procedures and templates are unchanged; the session-start text, the decision-point summary and the READMEs now also name the second answer and agree with them.
- 5: re-tested — all consent cases ran again.
- 6: re-tested — the uncommitted requirement edit that merged before is now refused.
- 7: re-tested — all flow cases ran again.
- 8: re-tested — all blocker cases ran again.
- 9: re-tested — recounted against 9389275b.

## Re-run on 2026-12-30, at a2c8d64204bbb3448bc30b8a52e43667bde7e3cb
Changed since 3b340cef: the wording trim of the ship and build guidance, and the
trunk merge, which changes how finalize-review and package-tests run test commands.
- Trim, read in full: no rule for lines 1, 2, 3 or 5 was dropped. Removing duplicates first, keeping the new tests, stating the growth and why in the PR, the limit of five, one line without asking, setup only on request with explicit agreement, and the recorded merge answer are all still there. The ship README no longer says that a flow must be numbered; land.py still enforces it and close-out.md still asks about an unnumbered flow.
- 1: re-tested — trimmed guidance read again.
- 2: re-tested — trimmed guidance read again; the limit tests ran on the changed finalize-review.
- 3: re-tested — four simulated answers and two opened PRs, same results as before.
- 4: carried over — both confirmation procedures and the intent templates are unchanged since 3b340cef.
- 5, 6, 7, 8: re-tested — the same 33 scenarios, 0 mismatches.
- 9: re-tested — recounted against 6d46fa99.

## Re-run on 2026-12-30, at b98d939646688412706084132d6ad5203dc7d2fb
Changed since a2c8d642: ship/SKILL.md (withdrawal steps, §1 condensed), one sentence
in capture-intent/SKILL.md Step 5, one text test, and this report. No program changed.
- Focused tests: test_ship_close_out, test_land_close_out, test_land_merge, test_loom_publish, test_evidence_drift_guards, test_write_plan_station_text, test_contract_manifest and test_capture_intent_contract: `345 passed in 73.60s`.
- Condensed §1, compared sentence by sentence: no rule was lost. "Opening a PR never authorizes merge" left SKILL.md and stays in land.md and the ship README. The steps it points to exist: the pin command in build/SKILL.md §1, and review rounds kept in closing-review/references/convergence.md.
- 1, 2, 3: carried over — the fix touches none of their guidance, and no program.
- 4: carried over — the two answers, their recording rule and the templates are unchanged; only the withdrawal sentence changed.
- 5: re-tested — consent cases again, plus the withdrawal walked step by step.
- 6: re-tested — all cases again, plus a withdrawal mixed with a requirement edit.
- 7, 8: re-tested — with 5 and 6, the same 33 scenarios, 0 mismatches.
- 9: re-tested — recounted against 6d46fa99.

## Re-run on 2026-12-30, at 77ff7f9586eab74a3f505b1ba6e14dcc4dd4a5d6
Changed since b98d9396: two citations of another skill's section number removed (ship
and capture-intent), and the land.merge text in `--list-rules`. No behaviour changed.
- Focused tests, test_skill_capability_boundaries (the citation rule) included: `301 passed in 56.91s`.
- Without the section numbers: build/SKILL.md holds the pin command in one place only, and ship/SKILL.md has one withdrawal paragraph, so both references still lead to one text. The withdrawal was walked again with the same results.
- `--list-rules`: 31 rules, same ids as the base. land.merge now says the UI flows section must be "empty, one `N/A` line or `UI-<n>` numbered flows that are each recorded as works". The scenarios agree: all flows works or `N/A` merge; failed, partly, not verified, unrecorded or unnumbered flows are refused.
- 1, 2, 3, 4: carried over — the commit touches none of their guidance, and no program behaviour.
- 5, 6, 7, 8: re-tested — the same 33 scenarios, 0 mismatches, plus the withdrawal walk.
- 9: re-tested — recounted against 6d46fa99.
