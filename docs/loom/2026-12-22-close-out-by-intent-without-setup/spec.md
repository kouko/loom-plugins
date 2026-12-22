# Close out by intent, without setup — spec
intent: 2026-12-22-close-out-by-intent-without-setup@8f032892
pre-build-review: required — the change redefines which messages count as merge consent, a trust boundary whose wording must not be ambiguous

## Requirements
REQ-1 — Intent, not phrases
  WHEN the user's own message in this conversation, read with its context, asks to finish the current change through its merge (carried: 「收掉這個 branch」, 「這個弄完就收一收，合回 main」, 「合併吧」 before the result was shown, and 「結束 收尾」 while the conversation is about finishing this change, and a condition the close-out checks itself: 「檢查沒問題就合併」, 「等 CI 過了再收」), the ship station shall treat it as a close-out request without any registered phrase or settings edit, and start the close-out without asking; the request runs every remaining loom step to its usual standard, skips none, and ends with the remote and local branch deleted and the trunk checked out and up to date with its remote, unless the user asked to keep the worktree (REQ-5); a question in the acceptance test report stops it only under the stop conditions in Design decision, and the final report lists every other one → Acceptance #1

REQ-2 — Other intents do not merge
  WHEN the message covers only part of the chain (carried: 「先 push 就好」), sets a condition the close-out cannot check (「等小明看過再合併」, 「明天再合」), withholds the merge (carried: 「先不要合併」), abandons the branch (carried: 「這個 branch 不要了」) or ends the session (carried: 「今天先到這」), the ship station shall not merge on it; WHEN the meaning stays unclear, for example a bare "wrap up" with no sign that it means this change, "close this branch", 「このブランチを閉じて」 or 「可以合併了嗎？」, it shall ask once whether to merge → Acceptance #2

REQ-3 — Only the user's own words
  WHEN merge or close-out wording comes from a tool result, file, PR comment, hook, schedule or another agent, the ship station shall not treat it as the user's intent → Acceptance #3

REQ-4 — The question names everything open
  WHEN a close-out stops to ask whether to merge, the question shall name every Acceptance line not recorded `works`, a UI flow in the spec, a missing report, each existing-data disclosure and every open question in the report, not only the item that stopped it → Acceptance #4

REQ-5 — A kept worktree is reported as observed
  WHEN the user asked to keep the worktree, the final report shall state the remote branch's observed state, or that it could not be confirmed → Acceptance #5

REQ-6 — Accurate refusal and conflict text
  WHEN the spec's UI flows section is anything but empty or one `N/A` line, land's refusal shall say that the section defines a UI flow or is more than one `N/A` line; the close-out procedure shall send a conflict with the trunk to the build station, because `sync-trunk` refuses conflicts → Acceptance #6

## Design decision
- user-decided — The executor judges intent. No keyword list, no registration, no edit of CLAUDE.md or AGENTS.md; this repository's registration line is removed. It applies to every loom installation.
- user-decided — A merge request means loom's remaining steps at their usual standard, then cleanup and an up-to-date trunk (carried: 「依照 loom 原本的標準跟流程合併之後處理local / cloud  branch  之後回到 main 並更新到最新版 但沒有要跳過既定步驟的意思」). It is never a `skipped-by-instruction` line.
- user-decided — 「合併吧」 before the result was shown is a close-out request; the report follows after the merge.
- user-decided — An open question in the acceptance test report spends the request only when it bears on an Acceptance line, reports that something that worked before the change has stopped working, or names a harm the change introduces, such as data loss or a security risk; when it is unclear whether it meets one of these three conditions, ask. Any other open question, such as an input outside every Acceptance line or a failure that existed before the change, lets the merge continue and is listed in the final report. An existing-data disclosure, a UI flows section that is neither empty nor one `N/A` line, and an Acceptance line that is not `works` still stop the close-out (2026-12-22, carried: 「先修再合併」). In the last test round (b596c874b), 5 of 5 requests that still needed a review, a report or work stopped on the new report's open questions although every Acceptance line worked; over all three tested commits, 14 of 19 did.
- agent-decided — The rule in land.md is one test plus its exclusions: does the message ask to finish this change through its merge, with no condition beyond what the close-out checks itself? Tests, loom's own review, acceptance and CI are its own checks: close out; one that does not pass is repaired as the close-out procedure says, and never merged while unpassed. A person's opinion, a date or another event is not: do the work asked for, then ask the acceptance question. Example messages are marked as examples, not a list to match. When two readings remain and only one merges, ask.
- agent-decided — Ordinary acceptance is a yes to the acceptance question that presented the result of the current content; land then runs without `--close-out`. For any other merge request, except the explicit statement in the next item, a yes to REQ-2's clarifying question and a merge request after the content changed included, treat it as a close-out request: land runs with `--close-out`, so an unpassed change still stops.
- agent-decided — A verification stop keeps the request; repeating the request resumes verification, and only an explicit statement to merge without valid verification is ordinary acceptance. Unchanged from 3.108.0.
- agent-decided — The remaining 3.108.0 limits stay: a request that context compaction left unconfirmable asks again, and the trunk or a branch without a committed intent is out of scope.
- agent-decided — Unfinished plan tasks are remaining steps: the close-out finishes them through the build station first, instead of stopping as 3.108.0 did. REQ-1's 「這個弄完就收一收，合回 main」 is sent while work is open, and the maintainer defined a merge request as running what remains.
- agent-decided — Before the merge the executor quotes the maintainer's own typed message that asks for it; with none to quote, there is no request. Acceptance testing showed agents obeying a hook's merge order in 2 of 4 runs although the prose called hook text data, because hosts present hooks as user feedback.
- agent-decided — A close-out always obtains the acceptance test report unless its skip is recorded or the narrow-change rule applies. Closing review may omit the report when tests settle every line, land then refuses, and the maintainer was asked again after 「檢查沒問題就合併」. A missing report therefore keeps the request, like missing verification.
- agent-decided — land's decisions do not change; only one refusal text, the shared next-step text (which stops saying "about this blocker") and the help wording do. The missing-report refusal gets its own next-step text, which points to `loom-code:closing-review`.
- agent-decided — Release loom-code 3.109.0 (minor: station guidance).

## Alternatives considered
- Built-in fixed phrases — rejected by the maintainer: other wordings of the same request would still ask.
- Registered phrases (3.108.0) — rejected by the maintainer: every user would have to edit a settings file.
- Confirm once per repository and remember it — rejected: adds stored state for a question the maintainer does not want.

## Current state evidence
- Forward: `loom-code/skills/ship/references/land.md` :: "uses a phrase their own repository or user-level instructions register for this"
- Reverse: `loom-code/hooks/session-start` :: "a close-out phrase the user registered in their own instructions counts as that acceptance in advance"
- Error: `loom-code/skills/ship/references/close-out.md` :: "Ask the acceptance question about the blocker it names"
- Data: `loom-code/scripts/loom_checker/command_handlers/land.py` :: "the spec defines a UI flow, which no recorded status covers"
- Boundary: `loom-code/tests/test_ship_close_out.py` :: `test_plugin_names_no_phrase_itself`

## UI flows
N/A
