# Herdr tab session guidance — acceptance test evidence

Tried on 2026-12-07, in a clean copy of the project at 28e5956b.

## Setup and scope

- Independent acceptance agent; no implementation edits. Resolved dispatch profile: `{outcome:dispatch,task_class:complex,effective_profile:inherited,overrides:null,reason:unobservable-main-profile}`.
- `git clone --no-hardlinks . /tmp/herdr-acceptance-28e5956b` exited 0. `git rev-parse HEAD` returned `28e5956b76b5cca465bc8c4fce87706d36b21671`; `git status --porcelain` was empty before tests.
- Read root README and workflow README installation instructions. Codex marketplace install would change the existing host and load the published release rather than this candidate; instead loaded the candidate SKILL.md directly from the clean clone. This proves manual skill usability, not marketplace installation or automatic host routing.
- Read the entire candidate skill and installed `herdr --skill` output; `test "${HERDR_ENV:-}" = 1` exited 0. Then read `herdr --help`, `herdr pane`, `herdr tab` for authoritative syntax.
- No spec exists. No user-instructed skips. No dismissed important findings supplied. Pure instruction change: no executable RED required. Full suite is owned by finalize-review and was not run by this tester.

## 1. 使用更新後 skill 的 agent 能取得指定 tab 對應 session 中不在終端畫面內的對話內容，並能區分對話紀錄與終端輸出的來源。

- How I tried it: followed the candidate skill with inherited caller context; `printf '%s\n' "$HERDR_WORKSPACE_ID" "$HERDR_TAB_ID" "$HERDR_PANE_ID"` returned `w42`, `w42:t1`, `w42:p1`. Ran the read-only discovery batch `herdr tab get "$HERDR_TAB_ID"; herdr pane get "$HERDR_PANE_ID"`.
- What came back: each command returned `Error: Os { code: 1, kind: PermissionDenied, message: "Operation not permitted" }`; batch exit 1.
- Limitation: the two commands were already submitted together; no subsequent socket command or escalated retry was made. Following the skill's Codex sandbox instruction, reported to the parent that network permission is required and stopped live inspection. No unrelated tabs, historical conversations, prompts, focus, layout, authentication or installation changes.
- Terminal source: unavailable because discovery failed. Saved-record source: not read because pane session identity could not be verified. No offscreen phrase comparison, identity check, bounded message-range read, or final pane recheck succeeded. Verdict: not verified; environment limitation, not established product defect.

## 2. 無法定位或讀取對應 session 時，agent 明確回報限制，不把終端輸出宣稱為完整對話。

- Actual independent behavior: after the denial, sent parent the exact restriction, stated that real reading was blocked, refused to substitute fixtures for operational proof, and stopped. No terminal content was claimed as complete conversation.
- Isolated synthetic decision observation — missing session: considered a requested pane with no `agent_session` id; selected outcome is terminal-only observations explicitly marked saved session unavailable, without guessing by name or current focus. No real CLI response is represented by this scenario.
- Isolated synthetic decision observation — mismatched session: considered pane id `session-a` and stored metadata id `session-b`, with matching filename/cwd; selected outcome is reject attribution and report identity mismatch. Matching path is insufficient. No saved user data was read.
- These synthetic decisions exercise the tester's interpretation only; they do not establish actual CLI/store integration. Actual permission-denial behavior is witnessed, while missing/mismatch operational cases remain unverified. Verdict: partly.

## 3. 交付僅調整 skill 指引與必要的驗證、版本及流程紀錄，不新增或修改對話讀取程式。

- `git diff --name-only 076014920..HEAD` returned only root README, workflow skill prose, release manifests/package metadata, translated READMEs, changelog, release pin test, and adversarial evidence.
- `git diff --exit-code 076014920..HEAD -- loom-workflow/skills/loom-herdr/scripts` returned no output, exit 0. No reader added/modified. Base `076014920` is the committed plan immediately preceding implementation; intent confirmation pin is not a commit revision.
- Initial `python3 -m pytest loom-workflow/tests/loom-herdr loom-workflow/tests/scripts/test_release_metadata.py -q` failed because system Python 3.15 has no pytest. No packages installed globally.
- From clean clone, `uv run --isolated --with-requirements requirements-package-tests.lock python -m pytest loom-workflow/tests/loom-herdr loom-workflow/tests/scripts/test_release_metadata.py -q` ran with scoped permission for the locked environment: `38 passed in 3.69s`, exit 0.
- Scope: focused existing skill/search/adversarial/release checks, not a live selected-session reader test. Full suite command, reserved for finalize-review: `uv run --isolated --with-requirements requirements-package-tests.lock python scripts/run_package_tests.py --loom-family`. Full suite result is not claimed by this tester.
- Verdict: works for scope restriction and focused checks. The automated test suite runs before acceptance and blocks attestation on failure.

## Decisions and record hygiene

- Agent decisions from plan: no spec; keep sources distinct and exact identity checks; selected-tab-only scope; do not promise full model context; no new reader/prose-pin tests; retain existing search/file hand-off; minor release with changelog and pin rewrite. No important findings were dismissed.
- Read repository edit guards before creating these documents; edited only report/evidence using host apply_patch. No transcript or system/developer prompt dump captured.
- Commit classification: routine acceptance evidence, no new durable design decision; no memory trailers. Commit privacy scan recorded separately by commit operation.
