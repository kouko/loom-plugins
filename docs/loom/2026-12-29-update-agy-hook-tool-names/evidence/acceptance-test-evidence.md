# Align Antigravity CLI 1.6.4 hook specs and Stop delivery check — acceptance test evidence

Tried on 2026-12-29, in a clean copy of the project at 8a95361b1.

## Setup check
```sh
git worktree add --detach /tmp/agy-acc-test 8a95361b1
```
Output: `HEAD is now at 8a95361b1 chore(release): bump loom-workflow to 5.48.2 and loom-code to 3.135.0`

## Focused automated tests executed in clean worktree
```sh
cd /tmp/agy-acc-test
bash loom-workflow/tests/test-agy-validate-skill-folder.sh
bash loom-workflow/tests/test-adversarial-agy-skill-folder.sh
uv run --isolated --with-requirements requirements-package-tests.lock pytest loom-code/tests/test_agy_adapter.py loom-code/tests/test_adversarial_agy_adapter.py loom-code/tests/test_adversarial_agy_anchor_turns.py loom-code/tests/test_hooks_json.py -q
```
Output:
- `test-agy-validate-skill-folder.sh`: `Summary: 17 PASS / 0 FAIL`
- `test-adversarial-agy-skill-folder.sh`: `Summary: 8 PASS / 0 FAIL`
- `pytest`: `158 passed in 16.03s`

Full package suite command (deferred to `finalize-review`):
`uv run --isolated --with-requirements requirements-package-tests.lock python scripts/run_package_tests.py --loom-family -q`

## 1. `loom-workflow/hooks.json` matcher
- How I tried it: Read `/tmp/agy-acc-test/loom-workflow/hooks.json` and ran `test-agy-validate-skill-folder.sh`.
- What came back: `"matcher": "write_file|edit_file"` only; legacy tool names absent.
- Evidence: `PASS — hooks.json registers the adapter only on agy 1.6.4 write_file|edit_file (PreToolUse)`.

## 2. `loom-workflow/scripts/agy-validate-skill-folder.sh` with `write_file`/`edit_file` + `toolCall.args.Path`
- How I tried it: Ran `test-agy-validate-skill-folder.sh` (17/17 PASS) and `test-adversarial-agy-skill-folder.sh` (8/8 PASS).
- What came back: Nested skill path writes returned `{"decision":"deny",...}`; flat and non-skill writes returned `{"decision":"allow"}`.
- Evidence: `PASS — nested-skill-subfolder-write-denied`, `PASS — flat-skill-file-write-allowed`, `PASS — test_skillfolder_edit_file_nested_denies`.

## 3. `loom-code/hooks/agy_adapter.py pre-invocation` with `read_file` + `args.Path` and `systemMessage`
- How I tried it: Ran `test_agy_adapter.py`, `test_adversarial_agy_adapter.py`, and `test_adversarial_agy_anchor_turns.py`.
- What came back: All 158 pytest tests passed, verifying `{"systemMessage": {"systemMessage": "..."}}`, no `ephemeralMessage`, and no duplicate injection within the same turn.
- Evidence: `158 passed in 16.03s`.

## 4. Legacy `agy 1.2.2` names rejected
- How I tried it: Ran `test-agy-validate-skill-folder.sh` and pytest suites above.
- What came back: `write_to_file`, `replace_file_content`, `multi_replace_file_content`, `TargetFile`, `AbsolutePath`, `FilePath`, `file_path`, `path`, and `view_file` no longer match or trigger either hook.
- Evidence: `PASS — legacy args.TargetFile allowed`, `PASS — legacy args.AbsolutePath allowed`, `PASS — legacy tool write_to_file not matched`, plus 158 passed pytest cases.

## 5. `loom-code/hooks.json` `Stop` hook and `agy_adapter.py stop`
- How I tried it: Read `/tmp/agy-acc-test/loom-code/hooks.json`, directly invoked `agy_adapter.py stop` on 5 early-exit boundary payloads (`continuationActive: true`, subagent `rootConversationId != conversationId`, `fullyIdle: false`, `USER_CANCELED`, `ERROR`), and ran `test_agy_adapter.py` + `test_hooks_json.py`.
- What came back: All 5 direct invocations returned `rc=0 stdout={}` with no invalid top-level keys; all 158 pytest tests passed (including `continue` / `reason` translation).
- Evidence: `Stop` block in `loom-code/hooks.json`, direct invocation outputs `{}` for all 5 early exits, `158 passed in 16.03s`.

## 6. `session-start` and `delivery.md` guidance
- How I tried it: Grepped `opencode|antigravity|termination|unverified` in `/tmp/agy-acc-test/loom-code/hooks/session-start` and `/tmp/agy-acc-test/loom-code/skills/ship/references/delivery.md`.
- What came back:
  - `session-start:103`: `OpenCode termination enforcement is unverified.` (Antigravity removed)
  - `delivery.md:28`: `OpenCode does not have verified termination enforcement;` (Antigravity removed)
- Evidence: Direct grep output above.
