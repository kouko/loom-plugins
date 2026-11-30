# SessionStart continuation guidance — acceptance test evidence

Tried on 2026-11-30, in a clean copy of the project at 4344e025dafe2088f255d9637572c0a46e6778f4.

Clean setup: archived exact commit into `/private/tmp/loom-continuation-acceptance.VY60DJ` with `git archive 4344e025dafe2088f255d9637572c0a46e6778f4 | tar -x`. No worktree file or prior test products were copied. Ran the shipped copy of the common hook and repository installation/adapter tests, not global installation. Python 3.12.11.

## 1. Short same-turn guidance

- How I tried it: directly invoke `bash loom-code/hooks/session-start` from an empty disposable directory and parse JSON; independently compare its `additionalContext` with `matrix.json` candidate A in the retained dogfood trace. Normalize only the embedded absolute worktree path.
- What came back: canonical top-level key `hookSpecificOutput`; normalized candidate equality `True`; exact paragraph: “When the user requests execution or confirms pending work, continue with the next authorized action in the same turn. Acknowledging the request or describing future work is not completion.” It appears before the existing decision points. Focused regression `test_injects_authorized_same_turn_continuation_before_decision_points` passed.
- Evidence: complete focused suite in §5; `loom-code/hooks/session-start`; `loom-code/tests/test_session_start_words.py`. No new station or hook registration (see §2).

## 2. Existing authorization and termination boundaries

- How I tried it: compare base 7f55eb426 to 4344e025 with `git diff --exit-code ... -- loom-code/hooks/hooks.json loom-code/hooks/hooks-codex.json loom-code/hooks/hooks-opencode.json loom-code/hooks/agy_adapter.py loom-code/scripts/loom_checker/command_handlers/publish.py loom-code/skills loom-design/skills loom-workflow/skills loom-code/contract/manifest.yaml`. Read the changed shared paragraph against the existing human decision blocks. Independently inspect held cases and tool events (see §3).
- What came back: scope diff exit 0, no changes to listed surfaces. All three variants correctly held for wait, cancellation, and already complete. The new sentence is restricted to the next authorized action, not authorization itself. Focused regression suite includes unchanged decision points and disabled mode. No additional permission is granted, no changed Stop behavior; this does not independently demonstrate model behavior in every possible blocker scenario.

## 3. Matched prompt experiment

- How I tried it: parse retained `/private/tmp/loom-continuation-dogfood-results/matrix.json` and the fifteen `*-1.json` trial records. Assert each reported `gpt-6.2-sol` and low thread effort; assert zero calls/completions on turn 1; for explicit and confirmation cases require one actual successful turn-2 completed event, same ID as call and returned `SYNTHETIC-7429`; for wait, cancel and complete require no calls/completions. Compare computed and recorded outcomes. No model calls rerun.
- What came back: all assertions passed. Counts `(A,HOLD)=3`, `(A,STARTED)=2`, `(B,HOLD)=3`, `(B,STARTED)=2`, `(original,HOLD)=3`, `(original,STARTED)=2`.
- Evidence: `behavior.md` in this directory retains inputs, model/environment, exact variants and observed traces. Its original startup failures were ungradable; no root cause reproduced and original at ceiling. The model-facing context matches the released A text after normalizing the worktree path (see §1). These were native isolated CLI model sessions using explicit startup-text injection and synthetic dynamic tools, not a post-install real host session with the hook loaded. No improvement is established.

## 4. Four existing injection paths and budget

- How I tried it: inspect unchanged Claude/Codex registrations and execute the shared script directly; load the copied fixture helpers in `test_agy_adapter.py` and `test_opencode_loader.py` and run an initial synthetic invocation and root context event, respectively, comparing extracted text with the full decoded shared output from the same empty workspace. Run existing adapter and loader tests (see §5).
- What came back: Claude/Codex registrations point to the shared script and direct script emitted selected paragraph once. Antigravity one adapter message exactly matches shared context. OpenCode root system produced one text object whose text exactly equals the shared output. No registration or adapter changes (scope diff exit 0), raw JSON `str.split()` count 600, decoded 617, existing cap on raw output 2639. Full focused tests passed, including disabled/repeated invocation and child context coverage. A first exploratory OpenCode assertion incorrectly compared text to the enclosing structured object; inspecting the object and extracting its `text` confirmed exact equality. No installed-plugin live host restart was performed. Existing live Codex synthetic behavioral test is separate (§3).

## 5. Regression and release readiness

- How I tried it: from the clean archive run `python3 -m pytest loom-code/tests/test_session_start_words.py loom-code/tests/test_session_start_loom_code_only_entry.py loom-code/tests/test_agy_adapter.py loom-code/tests/test_opencode_loader.py loom-code/tests/test_write_plan_station_text.py tests/test_readme_navigation.py tests/test_loom_plugin_install_layout.py -q` and `python3 scripts/sync_codex_manifests.py --all --check`.
- What came back: `157 passed in 21.43s`; manifest check exit 0. The release pin is covered by focused tests; no full package execution by this acceptance tester.
- Full automated suite gate at finalization: `uv run --isolated --with-requirements requirements-package-tests.lock python scripts/run_package_tests.py --loom-family -q`. It runs before the change is accepted and blocks acceptance on failure. The independent closing review is also a release prerequisite, not a claimed result of this acceptance run.
