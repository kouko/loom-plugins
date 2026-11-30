# SessionStart integration evidence

## Scope and implementation

W2-01 implements the exact short wording selected by W1-01, immediately before the existing three human decision points in the shared SessionStart body. The added paragraph is:

> When the user requests execution or confirms pending work, continue with the next authorized action in the same turn. Acknowledging the request or describing future work is not completion.

There is no new hook, state, station, adapter, or change to Stop's implementation. The restriction to the next authorized action and the existing confirmation text remain intact. The separate behavioral comparison is the evidence for whether agents actually started; this integration check does not establish an improvement in model behavior.

## Test-first evidence

- RED: added `test_injects_authorized_same_turn_continuation_before_decision_points` to the existing `loom-code/tests/test_session_start_words.py` before touching the hook. Ran `python3 -m pytest loom-code/tests/test_session_start_words.py::test_injects_authorized_same_turn_continuation_before_decision_points -q`. It failed (exit 1, 1 failed): the decoded context contained the tested paragraph zero times instead of once.
- GREEN: inserted the exact paragraph into the shared hook body. Ran `python3 -m pytest loom-code/tests/test_session_start_words.py -q`: exit 0, 15 passed in 1.12s. The new test checks exact content, uniqueness, and position immediately before the existing decision-point paragraph; the unchanged tests cover the existing station order, canonical JSON shape, disabled mode, and word cap.

## Shared payload and platform paths

A local, disposable empty Git repository was used for the before/after comparison. The same absolute hook path was executed before and after the edit with `bash loom-code/hooks/session-start` (stdin empty, no repo defaults). A Python probe parsed both outputs and removed only the added paragraph and its two following newlines from the decoded after context. That result exactly equaled the decoded before context. Both contained only the canonical top-level `hookSpecificOutput` key with `hookEventName: SessionStart` and `additionalContext`. The raw JSON output word count by Python `str.split()` was 572 before and 600 after (+28 words), under the existing cap of 2639. Off mode still returned an empty additional context. Counts include the serialized output and depend on the emitted absolute path.

A disposable local Python probe additionally checked the registered paths and exercised the actual adapters with the repository's existing test helpers:

| Platform | Verification | Observed result |
|---|---|---|
| Claude Code | Parse `loom-code/hooks/hooks.json` and compare the registered SessionStart command to the shared script using the Claude plugin root. Execute the shared script directly. | Exact registered command points to the changed hook; direct output contains the paragraph once. |
| Codex | Parse `loom-code/hooks/hooks-codex.json` and compare the registered SessionStart command to the shared script using the Codex plugin root. Execute the shared script directly. | Exact registered command points to the changed hook; direct output contains the paragraph once. |
| Antigravity | Run `test_agy_adapter.py`'s `_run("pre-invocation", _invocation(0, [workspace], initial_steps=1), scratch)` and extract `_messages(out)`. | The one actual adapter message exactly matched the decoded shared context. Repeated invocation and off mode remained silent. |
| OpenCode | Invoke `test_opencode_loader.py`'s real Node loader via `_fire("loom-code", "context", {"sessionID":"root","system":[]}, workspace, env)` with isolated TMPDIR and cache. Also fire a child session. | The root system content exactly matched the decoded shared context; child received no text. |

The final focused integration command was:

```sh
python3 -m pytest loom-code/tests/test_session_start_words.py loom-code/tests/test_session_start_loom_code_only_entry.py loom-code/tests/test_agy_adapter.py::test_invocation_zero_injects_station_order loom-code/tests/test_agy_adapter.py::test_first_turn_injects loom-code/tests/test_agy_adapter.py::test_second_turn_silent loom-code/tests/test_agy_adapter.py::test_marker_prevents_repeat loom-code/tests/test_agy_adapter.py::test_mode_off_injects_nothing loom-code/tests/test_opencode_loader.py::test_session_and_skill_hooks_feed_text_back -q
```

Exit 0: 26 passed in 1.76s, local Python 3.12.11 / pytest 9.1.1.

These checks establish the common payload, the registered Claude/Codex command paths, and actual execution of the agy adapter and OpenCode loader against synthetic host events. The probes did not start live installed host sessions, install plugins, send private conversations, or verify model uptake in long real sessions. W1's native isolated behavioral comparison is separate; its all-pass baseline means improvement was not demonstrated. The full package suite and independent review are subsequent workflow checks.
