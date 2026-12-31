# 如實標示審查用的模型 — acceptance test evidence

Tried on 2026-12-31, in a clean copy of the project at f274f329df1b3cc764dc30131e49aa00e151500e.

Setup, shared by all rows:

- The clean copy is a fresh clone. `claude plugin validate loom-code` passed. Claude Code 2.1.358 loaded the
  copy with `--plugin-dir`: plugin `loom-code` listed, 10 of its skills available.
- Each case is a throwaway repository with a confirmed intent, a committed acceptance report and one
  documentation change, so one reviewer is required. A script does what a main agent does: run
  `loom-code/scripts/loom-python --repair finalize-review`, copy the printed lines into the report, commit,
  run it again, commit the record, then run `open-pr` with the lines missing, changed and right.
- "Fake service" is a local program that answers Claude Code's requests in place of a model. Claude Code
  itself is real: it started a reviewer agent, wrote that agent's log and ran the script from its own Bash tool.
- GitHub and the push are the test suite's stand-in. Each refusal inside the fake-service, Codex and OpenCode
  runs was repeated with the real `open-pr` command, and refused before any network call.
- Test files that cover the change: `test_review_model.py`, `test_verdict_content.py`,
  `test_acceptance_test_report_shape.py`, `test_trunk_sync_record.py`, `test_selection_finalize.py`
  (231 passed), and `test_loom_publish.py`, `test_write_plan_station_text.py`, `test_ship_station_text.py`
  (167 passed).

## 1. 審查由本機模型執行、主代理卻填寫 Claude 時，PR 說明和驗收報告都顯示執行紀錄中的模型名稱，並寫明不是 Claude。
- How I tried it: Claude Code against the fake service, which answers as `Qwen-local-test`. The input claimed
  `"vendor": "Anthropic", "model": "claude-opus-5-6"`.
- What came back: the first `finalize-review` exited 1 and asked for
  `Reviewer model: local-reviewer — not Claude (Qwen-local-test)`. After the line was copied in, it exited 0. The
  record holds `"model_check": {"status": "other", "names": ["Qwen-local-test"], "reason": null}`. The published
  body and the report both show that line.
- Evidence: captured output above; `test_verdict_content.py::test_false_claude_claim_is_corrected_from_the_log`.
- Limit: the model behind the local service was a stand-in; the log and everything after it were real.

## 2. 直接連到 Anthropic 且紀錄是 Claude 時，顯示已確認的模型名稱。
- How I tried it: a real Claude Code run connected to `api.anthropic.com`, whose Haiku agent returned the
  verdict. The input claimed `SomeVendor` and `inherited`.
- What came back: `Reviewer model: direct-reviewer — confirmed Claude (claude-haiku-5-5)` in the report and in
  the published body; record status `confirmed`; `finalize-review` exit 0; stand-in `open-pr` exit 0.
- Evidence: captured output above; `test_review_model.py::test_label_follows_the_logged_model[direct-claude-confirmed]`.

## 3. 經過自訂連線，而紀錄仍寫 Claude 時，顯示「無法確認」與原因。
- How I tried it: as row 1, with the fake service returning the requested name, so the log says
  `claude-opus-5-6`.
- What came back: `Reviewer model: local-reviewer — unconfirmed: the log says claude-opus-5-6, but requests went
  through a custom connection, which can change the model without changing the name`, in the report, the record
  (`"reason": "custom-connection"`) and the published body.
- Evidence: captured output above; `test_label_follows_the_logged_model[gateway-claude-unconfirmed]`.

## 4. 找不到執行紀錄，或使用其他三種工具時，顯示「無法確認」，不推測模型。
- How I tried it: (a) inside a real Claude Code session with a verdict that no log of that session states;
  (b) the script run by a real Codex CLI 0.180.0; (c) by a real OpenCode 1.19.6, both with a fake model
  service that asks for the command.
- What came back: (a) `unconfirmed: no execution log of this review was found; reported as some vendor inherited
  from the main agent, not checked`; (b) and (c) `Reviewer model: reviewer-1 — unconfirmed: no execution log of
  this review was found; reported as Anthropic claude-opus-5-6, not checked`. All three finalized, and the
  stand-in `open-pr` opened with the line.
- Not tried: Antigravity CLI. Installing it here was refused by the automatic permission check, and no other
  way was attempted. The checker has no branch for a tool's name, so the same result is expected, but that is
  read from the code and not observed.
- Evidence: captured output above; `test_review_model.py::test_no_log_unconfirmed`, `::test_other_review_log_ignored`.

## 5. PR 說明漏掉這段標示，或和審查紀錄不同時，無法開 PR，並顯示該補上的文字。
- How I tried it: `open-pr` with the line missing, and with
  `Reviewer model: <id> — confirmed Claude (claude-other-9)` in its place, for each case of rows 1, 3 and 4 (b, c)
  and one of row 8, with the stand-in and with the real command; the missing line also for rows 2 and 4 (a) with
  the stand-in.
- What came back: exit 1 each time, with 0 outside calls and 0 pushes: `BLOCK push.contextual-body: the PR body,
  under the Verification heading, must carry exactly these reviewer model lines, each as its own bare line:`
  followed by the right line; for a changed one also `remove these lines, wherever they are:` and the false line.
  With the right line: exit 0, 1 push to the stand-in, and the published Verification section shows the line.
- Evidence: captured output above; `test_loom_publish.py::test_recorded_reviewer_model_must_be_shown_unchanged`
  (also a report changed after the review) and `::test_open_pr_false_model_line_outside_verification_refused`.

## 6. 標示結果不改變審查人數，不阻擋流程，也不詢問使用者。
- How I tried it: `reviewer-count` with the version before the change and with this one, on each case that ended
  with a clean tree; before and after finalization; and on a code change that needs two reviewers, with a synthetic
  log of a local model for one and of Claude for the other. All commands ran without an input terminal.
- What came back: old and new counts are equal everywhere (1 and 1 for the narrow cases, 2 and 2 for the code
  change and the outside review). The code change was refused with one reviewer (`two distinct reviewers are
  required`) and finalized with the two, recorded as `other` and `confirmed`. Confirmed, other and unconfirmed all
  finalized and reached the opened PR on the stand-in. The one stop is the request to put the lines in the report.
- Evidence: captured output above; `test_false_claude_claim_is_corrected_from_the_log`.

## 7. 選了其他廠商的審查，但查到兩邊其實是同一家時，不算完成該項審查。
- How I tried it: a repository whose intent selects an outside Claude review. The outside review was a real run of
  the plugin's `external_review.py` (status `completed`, observed model `claude-haiku-5-5`). The other reviewer
  claimed `openai` / `gpt-5` and ran (a) on Claude directly, (b) on the fake local model, (c) on the fake service
  that keeps the Claude name.
- What came back: (a) exit 1 twice, `the session logs show that every incumbent review ran on a model of the
  selected outside vendor, so both opinions come from the same vendor`, no record written; (b) exit 0 with
  `not Claude (Qwen-local-test)`, record written; (c) exit 0 with `unconfirmed`, record written.
- Evidence: captured output above;
  `test_verdict_content.py::test_outside_review_needs_an_incumbent_from_another_observed_family`.

## 8. 公開的紀錄和 PR 只寫「經過自訂連線」，不含連線位址或金鑰。
- How I tried it: a synthetic session log with 12 model names that hold made-up addresses, ports, a user and
  password, keys, home folders and a computer name; a connection address with a user and password; an access token;
  an address as the claimed vendor and one with a key as the claimed model. Then I searched the repository's complete
  history, the PR bodies and all command output. I also ran the fake service with a logged name of the form
  `http://user:key@address:port/v1/model`, and searched rows 1 and 3 for the service's address and key.
- What came back: 0 hits for every made-up user, password, key, address, port and home folder. The line was
  `Reviewer model: reviewer-1 — not Claude (address hidden, v1/glm-4, qwen3-8b.gguf, m.gguf, gpu-box/phi-4)`; the
  record's vendor and model are both `address hidden`. The bare computer name `gpu-box`, which has no dot or port,
  is shown: a limit the changelog states.
- Evidence: captured output above; `test_review_model.py::test_address_never_shown`,
  `::test_private_looking_name_is_hidden_whole`.

## 9. 修改前已存在的審查紀錄仍然有效。
- How I tried it: (a) every committed review record in the repository, 283, checked at the commit that last changed
  it, by the version before the change (8eca737a) and by this one; (b) a new record written by the older version,
  committed, then `open-pr` of this version with a body without model lines.
- What came back: (a) both versions: `283 records; 114 valid; 0 with a model field`, and the two result files,
  reasons included, are byte for byte identical; (b) the record has no model field, the status is `valid`, and the
  stand-in PR opened.
- Evidence: captured output above; `test_verdict_content.py::test_committed_attestation_without_scores_stays_valid`.

## Existing data
- The row 8 case ran under `strace`: 16 opens in the session folder, all read-only, and no create, rename or
  delete there. The content hash and modification time of every file in it were the same before and after.

## Actions skipped or refused
- Installing Antigravity CLI: refused by the automatic permission check; not attempted another way.
- No real pull request, push or change of the original repository's remotes.

## Re-run on 2026-12-31, at 931062148561c0e13bea327204541228b027f952

The range f274f329..93106214 merges main (one change that shortens the write-plan guides), sets the release to
loom-code 3.150.0 and corrects that number in the plan. `git diff` over it is empty for `loom-code/scripts`,
`loom-code/contract`, `loom-code/agents`, `loom-code/skills/ship` and `loom-code/skills/external-review`. In
`loom-code/skills/closing-review` it touches only the guides on dispatch and on Antigravity and OpenCode tool names.
Real Claude Code runs loaded the 3.150.0 plugin with its 10 skills. `test_review_model.py`, `test_loom_publish.py`,
`test_write_plan_station_text.py` and `test_ship_station_text.py`: 195 passed.

- 1: re-tested — the same program in a new repository: `not Claude (Qwen-local-test)` in the report, the record and
  the published body, with Anthropic claimed in the input.
- 2: carried over — no checker file changed in the range.
- 3: re-tested — the same program in a new repository: `unconfirmed: the log says claude-opus-5-6, but requests went
  through a custom connection, which can change the model without changing the name` in all three places.
- 4: carried over, still not verified — no checker file changed; the changed Antigravity and OpenCode guides do not
  mention labels. Antigravity CLI was again not installed.
- 5: re-tested — in both runs above, `open-pr` with the line missing and with it changed: exit 1 from the stand-in
  (0 outside calls, 0 pushes) and from the real command, printing the right line; with the right line the stand-in
  PR opened.
- 6: carried over — no checker file changed; the runs above again showed a count of 1 before and after.
- 7: re-tested — new runs that reuse the repository and the real outside Claude review of the first run: an incumbent
  really run by Claude was refused twice with `both opinions come from the same vendor` and no record; the
  local-model and the custom-connection incumbents finalized.
- 8: carried over — no checker file changed.
- 9: carried over — no checker file changed; the one record that the merge added gives the same result with the
  version before the change and with this one.

## Re-run on 2026-12-31, at 3c0f5d698f909eb80a27793f1a9be48fc5894d68

Since the last re-run, `review_model.py` changed in how it names a model's vendor, matches logs to reviewers and words
a missing log; the checker's help and the finalization guides changed too, and main added documentation records only.
The publishing, counting and record-checking programs did not change. Real Claude Code runs loaded the plugin from the
updated clean copy, in new throwaway repositories. `test_review_model.py`, `test_review_convergence_contract.py`,
`test_loom_publish.py` and `test_verdict_content.py`: 240 passed.

- 1: re-tested — `Qwen-local-test` with Anthropic claimed: `not Claude (Qwen-local-test)` in the report, the record and
  the published body. With `qwen3-claude-distill`: `unconfirmed: the log says qwen3-claude-distill, but requests went
  through a custom connection, ...`, so the real name still shows.
- 2: re-tested — a new real run directly on Anthropic: `confirmed Claude (claude-haiku-5-5)`.
- 3: re-tested — the fake service returned `claude-opus-5-6`, then `Claude Opus 5.6`: both `unconfirmed: the log says
  <name>, but requests went through a custom connection, which can change the model without changing the name`.
  I also read 22 single names with a program, each directly and through a gateway. Only `claude-opus-5-6` on a direct
  connection was confirmed. `ClaudeOpus5`, `claudeopus-5`, `opus-5-6`, `sonnet`, `anthropic/sonnet-5`,
  `claude-distill.gguf` and `claude-7b-q4.safetensors` were unconfirmed. `/home/x/claude/qwen3-8b.gguf` was not
  Claude, shown as `qwen3-8b.gguf`.
- 4: re-tested for no log, Codex CLI and OpenCode, still not verified — all three: `unconfirmed: no execution log that
  matches this review was found; reported as <claimed vendor and model>, not checked`. Antigravity CLI was not installed
  or run.
- 5: re-tested — in the fake-service, Codex and OpenCode runs, missing and changed lines: exit 1 from the stand-in (0
  outside calls) and from the real command; the right line opened the stand-in PR.
- 6: re-tested — `reviewer-count` equal before and after the change, 1 and 1 for the narrow cases and 2 and 2 for the
  code change. The code change was refused with one reviewer and finalized with two whose reviews had the same content:
  `code-reviewer (a1b2c3) — not Claude (Qwen-local-test)` and `code-reviewer (d4e5f6) — confirmed Claude
  (claude-opus-5-6)` (synthetic logs). Two reviewers with one log were both `unconfirmed: fewer execution logs ... than
  reviews fit`, and still finalized. An extra review added after a finished one: the second `finalize-review` asked for
  both lines and then passed.
- 7: re-tested — new runs that reuse the repository and the real outside Claude review of the first run: an incumbent
  really run by Claude was refused with `both opinions come from the same vendor` and no record; the local-model and
  the custom-connection incumbents finalized.
- 8: re-tested, because the name cleaning changed — the same 12 made-up names, connection address and claims: 0 hits for
  every user, password, key, address, port and home folder; only the bare computer name `gpu-box` shows. Under
  `strace`, all 8 opens in the session folder were read-only, and its files were unchanged.
- 9: carried over — the changed program acts only on records that hold a model field, and none of the 283 does. A new
  record written by the version before the change was also accepted by this version, and its stand-in PR opened.

## Re-run on 2026-12-31, at efd8914bb79c71ac4eb692de01432a33563c185f

The range 3c0f5d69..efd8914b merges main twice and sets the release to loom-code 3.151.0. `git diff` over it is empty
for `loom-code/scripts`, `loom-code/contract`, `loom-code/skills/ship`, `loom-code/agents` and `loom-code/hooks`. Real
Claude Code runs loaded the 3.151.0 plugin with its 10 skills. `test_review_model.py`,
`test_review_convergence_contract.py`, `test_loom_publish.py` and `test_write_plan_station_text.py`: 215 passed.

- 1: re-tested — the same program in a new repository, with Anthropic claimed: `not Claude (Qwen-local-test)` in the
  report, the record and the published body; missing and changed lines were refused by the real `open-pr` too.
- 2, 3: carried over — `review_model.py`, which names the model and judges the connection, did not change.
- 4: carried over, still not verified — `review_model.py` did not change and reads Claude Code logs only. Antigravity
  CLI was not installed or run.
- 5: carried over — the publishing programs did not change; the row 1 run showed the refusals again.
- 6: carried over — the counting program did not change; the row 1 run showed a count of 1 before and after.
- 7: re-tested — new runs that reuse the repository and the real outside Claude review of the first run: an incumbent
  really run by Claude was refused with `both opinions come from the same vendor` and no record; the local-model and
  the custom-connection incumbents finalized.
- 8, 9: carried over — the name cleaning and the record checks did not change.

Incoming texts against the nine lines: no contradiction found.

- Outside review inside Antigravity CLI is no longer refused by `second-vendor.md` and `external-dispatch.md`. Lines 4
  and 7 still hold with it: such a session leaves no Claude Code log, so both reviewers are labelled unconfirmed, and
  an unconfirmed reviewer is only labelled. I checked that case without any Claude Code session, not in Antigravity
  itself: an incumbent claiming OpenAI and the real outside Claude review were both `unconfirmed: no execution log that
  matches this review was found`, and the review finalized. The limit is that two reviewers of the same vendor cannot
  be found out there; the report says so.
- `external-dispatch.md` now says to report an unusable outside vendor as a blocker. That concerns an outside review
  that did not run, not a label, so it does not conflict with line 6.
- `capture-intent` now refuses a confirmation given before the restatement. It concerns the intent, not the labels.
- The `engineering-research` guide, the evaluation cases and the AGENTS.md section do not mention review models.
