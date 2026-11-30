# Independent boundary verification — SessionStart continuation guidance

Reviewed base `7f55eb4265a1bce6dcf9e7e6e325fce457f48c34`, functional HEAD `a5d020713ef85dc0aff605507c1ca30f32300cc6`. Read the confirmed intent, plan, cumulative diff and the installed 3.95.0 engineering-quality tests standard and skill/gate recipe. Intent, plan, evidence and docs have no separate recipe; review their stated scope and limitations. Verification is limited to the shared prompt, its delivery and legitimate workflow boundaries, not external systems or model behavior guarantees.

| Point | Local check | Observation |
|---|---|---|
| 1. Shared prompt omitted | Execute the existing exact-output regression in a disposable copy with the paragraph omitted. Confirm the unique edit anchor, changed file, and restoration. | Pristine exit 0; omitted paragraph fails explicitly with count zero (exit 1); restored copy passes (exit 0). Existing case catches this regression. |
| 2. Placement and canonical output | Run the complete existing SessionStart test file, including position before human decision points and canonical JSON key. | 15 passed. |
| 3. Disabled mode and size | Same existing file includes empty output with mode disabled and the 2639-word raw output cap. | Both pass. |
| 4. Existing human boundaries | Compare source against base: only the selected paragraph is appended before unchanged confirmation text. Read the wording under routine completion pressure. | The wording is limited to pending work and the next authorized action; acknowledgment does not count as execution. It does not grant extra authorization or remove existing confirmation points. |
| 5. Existing host paths | Execute code-only entry, Antigravity adapter and OpenCode loader focused suites. Compare host registrations/adapter and contract against base. | 61 passed, no changed registration or adapter/contract. No installed live host restart claimed. |
| 6. Stop and station boundaries | Compare existing publishing Stop handler and all three existing skill trees to base. | No changes. |
| 7. Release consistency | Run derived manifest synchronization in check mode; inspect cumulative release diff and evidence limits. | Check exits 0. Behavior evidence describes ceiling and null effect; no root-cause claim. |

Attempts: **7**. Product defects earning a new program: **0**. New programs: **0**. Existing program reused: **1**, with only the required concern comment. No unresolved product finding.

Commands actually executed:

```sh
python3 -m pytest loom-code/tests/test_session_start_words.py
python3 -m pytest loom-code/tests/test_session_start_loom_code_only_entry.py loom-code/tests/test_agy_adapter.py loom-code/tests/test_opencode_loader.py -q
python3 scripts/sync_codex_manifests.py --all --check
```

The first command ran 15 tests, the second 61, both exit 0; manifest check exit 0. For point 1, used a temporary directory, copied the actual committed test and required hook/manifest, ran the named test using `python3 -m pytest <copied-test> -k injects_authorized_same_turn_continuation_before_decision_points -q`, omitted the unique paragraph plus trailing two newlines, confirmed a nonempty difference, and reran the same test. Restored the original bytes and reran. The selection was only for the temporary mutation and not the full designated program.

## Designated program

- Reused: `loom-code/tests/test_session_start_words.py`.
- Command: `uv run --offline --isolated --with-requirements requirements-package-tests.lock python -m pytest loom-code/tests/test_session_start_words.py`.
- The portable locked command's initial invocation in this agent's sandbox could not create a lock in the existing uv cache (exit 2); the complete file was independently run with local Python 3.12.11/pytest 9.1.1, exit 0, and must be rerun through the locked command by Build/finalization. No dependency installation or cache mutation attempted.
