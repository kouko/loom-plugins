# Make complex task evidence take precedence over mechanical in dispatch_profile — plan
intent: 2026-12-30-dispatch-profile-complex-precedence@4d7604daaef904fed73abbcd2784bd68d1c01637
charter: 1.1

## Current State Evidence
- Forward: `loom-code/scripts/dispatch_profile.py:80-83` checks `MECHANICAL_FIELDS` before `COMPLEX_FIELDS`, letting mechanical flags downgrade tasks carrying high-risk evidence.
- Reverse: `loom-code/skills/closing-review/references/dispatch-profile.md:16-28` documents `mechanical` first, then `Otherwise` for `complex`; `build` and `write-plan` copies match byte-for-byte.
- Error: `InputError` validation at `dispatch_profile.py:74-79` rejects unknown keys and non-booleans before precedence checks run.
- Data: `COMPLEX_FIELDS` and `MECHANICAL_FIELDS` tuples stay unchanged; only their evaluation order flips.
- Boundary: `loom-code/tests/test_dispatch_profile_contract.py:103-119` parses list intros by their last backticked code span (`complex`, `mechanical`).

## Task DAG
Wave 0 updates the resolver, three byte-identical reference copies, and resolver tests; Wave 1 bumps `loom-code` release metadata.

**W0-01 Reverse complex/mechanical precedence in dispatch_profile.py and reference copies**  after: none  acceptance: 1, 2, 3
- Files: `loom-code/scripts/dispatch_profile.py`, `loom-code/skills/build/references/dispatch-profile.md`, `loom-code/skills/closing-review/references/dispatch-profile.md`, `loom-code/skills/write-plan/references/dispatch-profile.md`, `loom-code/tests/test_dispatch_profile_resolver.py`
- Test: A1 positive: `mixed-complex-overrides-mechanical`; boundary: `all-tiers-complex-route`. A2 positive: `pure-mechanical-unchanged`; negative: `invalid-evidence-errors`. A3 positive: `three-copies-identical`; boundary: `contract-list-spans-preserved`.
- Risk: Preserves `test_mechanical_route_computes_each_model_tier` name, byte-identical three copies, and last code-span list parsing (`test_dispatch_profile_contract.py`).

**W1-01 Bump loom-code release metadata to 3.139.0**  after: W0-01  acceptance: 3
- Files: `loom-code/.claude-plugin/plugin.json`, `loom-code/CHANGELOG.md`, `loom-code/README.md`, `loom-code/README.ja.md`, `loom-code/README.zh-TW.md`, `README.md`, `loom-code/tests/test_write_plan_station_text.py`
- Test: A3 positive: `release-metadata-synced`; negative: `stale-version-rejected`.
- Risk: Agent-decided minor bump (`3.138.0` -> `3.139.0`) for dispatch-profile guidance update, synced via `scripts/sync_codex_manifests.py --all`.

## Simplicity check
- none found

## Questions asked
① — what — 這樣符合你的意思、可以開始嗎？

## Risks
1. Applying `complex` precedence to all five fields routes even deterministic `changed_consumed_interface` changes to a higher model tier (trade-off disclosed to user).
2. All three `dispatch-profile.md` copies must remain byte-identical and preserve the last code span in each list intro for `test_dispatch_profile_contract.py`.
3. user-decided — second-vendor selection-confirmed: openai
