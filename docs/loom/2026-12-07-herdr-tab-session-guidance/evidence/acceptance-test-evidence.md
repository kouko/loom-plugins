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

## Re-run on 2026-12-07, at bf2e28dd

- Independent tester loaded the candidate skill from fresh clone `/tmp/herdr-acceptance-live-1207b`, created with `git clone --no-hardlinks . /tmp/herdr-acceptance-live-1207b`; `git rev-parse HEAD` returned `bf2e28ddcab227c4a4c2bb8f80c8d681c70cad5a`. Resolved profile: `{outcome:dispatch,task_class:ordinary,effective_profile:inherited,overrides:null,reason:unobservable-main-profile}`.
- Candidate skill loaded directly, not marketplace-installed. `test "${HERDR_ENV:-}" = 1` exited 0; read whole `herdr --skill`, then `herdr --help`, `herdr pane`, `herdr tab` before socket commands. Group help exits 2 while printing syntax. This rerun is a newly user-authorized second-tab test; every socket command used supported initial `require_escalated`, succeeded, and required no settings/authentication/install changes or denied-command retry.
- Target resolution commands: `herdr tab get w42:t2`, `herdr pane list --workspace w42`. Target resolved to `w42:p3`, agent `codex`, exact session `01a24edf-2070-7a81-a3c6-1e2c27f60a0a`, cwd matching the project. Other workspace-pane metadata was used only to resolve topology; no other conversation was read.
- Initial short-sample observation: `herdr pane read w42:p3 --source visible --lines 100` showed the first user/assistant exchange, also present in saved records at lines 15–19. Both were visible, so that observation alone was only partly verified. Startup AGENTS context at line 8 was excluded, never counted as ordinary dialogue or offscreen proof.
- After the user added a long test reply and requested another try, ran `herdr pane get w42:p3`, then `herdr pane read w42:p3 --source visible --lines 100`. The visible output contained the fifth test group through the reply ending, but did not contain the earlier harmless marker `青鳥測試－7429`. No scrolling or application-history collection was requested.
- Saved-record source: located the filename only with exact-id glob under `~/.codex/sessions/*/*/*/`; read `/Users/kouko/.codex/sessions/2026/12/07/rollout-2026-12-07T12-59-35-01a24edf-2070-7a81-a3c6-1e2c27f60a0a.jsonl` using Python JSON parsing. Metadata line 1 verified the exact session id, `originator=codex-tui`, and matching cwd before attribution. Selected only ordered `response_item` messages with role user/assistant, excluding the startup AGENTS entry and all system/developer/tool items. Ordinary range inspected: lines 15–73, seven messages. Latest long message was 2,694 characters; only bounded excerpts were returned to tester context, not a full transcript dump.
- Saved-record snapshot timestamp: `2026-12-07T05:16:42.281527+00:00`. The earlier part of assistant line 73 contained `青鳥測試－7429`, absent from the captured visible viewport. This is genuine ordinary conversation outside the visible screen recovered from verified saved records; it is not startup instructions or a synthetic fixture. No other conversation text is retained here.
- Final `herdr pane get w42:p3` confirmed unchanged pane agent, session and cwd. State changed from working at initial read to done at final check. The evidence establishes the snapshot comparison, not that all current model context or every latest turn was saved. No prompt, focus, scroll, layout, auth or installation mutation was issued.
- 1: re-tested — works; both terminal and stored sources were read independently, labelled and compared with verified identity. The offscreen marker was recovered only from the stored source.
- 2: carried over — partly; prior actual denial and synthetic missing/mismatch observations remain unchanged. No guidance change between tested commits affects this criterion; the successful run adds no operational missing/mismatch case.
- 3: carried over — works; `git diff --stat 28e5956b..bf2e28dd -- loom-workflow/skills/loom-herdr loom-workflow/tests/loom-herdr loom-workflow/tests/scripts/test_release_metadata.py` was empty. No functional/reader or focused-test change invalidates the earlier 38 passing checks. Full suite was not rerun by this tester and remains owned by finalize-review.
- Only report/evidence updated; prior denial evidence above remains historical. No private transcript dump entered the repository. Commit classification remains routine evidence, with no new durable decision and no memory trailers.
