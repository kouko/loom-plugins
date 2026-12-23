# Keep the open-pr identity re-check in one place — plan
intent: 2026-12-23-publish-identity-check@4c9c87b74
charter: 1.1

## Current State Evidence
- Forward: `loom-code/scripts/loom_checker/command_handlers/publish.py` `cmd_publish` calls `_cmd_publish_trusted`, which re-compares HEAD six times, origin seven times and the remote branch five times.
- Reverse: `loom-code/scripts/loom_checker.py` maps `open-pr` to `cmd_publish`; `command_handlers/land.py` imports `_publish_origin_state`, so its signature stays.
- Error: a mismatch prints a `_publish_block` message naming its phase and returns 1; a failed `ls-remote` prints its own message through `_external_or_block`.
- Data: check order differs by phase: HEAD, origin before push; remote, HEAD, origin after push; origin, remote, HEAD, origin before creation; HEAD, origin, remote after each PR write.
- Boundary: `loom-code/tests/test_loom_publish.py` covers all three changes after create and ready, but only HEAD and remote after update.

## Task DAG

### Wave 1 — refactor

**W1-01 Define each open-pr identity re-check once**  acceptance: 1, 2, 3, 4, 5
- Files: loom-code/scripts/loom_checker/command_handlers/publish.py, loom-code/tests/test_loom_publish.py
- Test: A1 positive: one_definition; negative: inline_copy. A2 positive: same_calls; negative: same_refusals. A3 positive: pushurl_after_update; negative: check_removed. A4 positive: publish_tests; boundary: expectations_unedited. A5 positive: fewer_lines; boundary: total_count.
- Risk: agent-decided — three closures in `_cmd_publish_trusted`; `or` keeps order. `test_loom_publish.py` preserved, widened by one table row plus its fake-call flag. A1 and A5: diff and line count, no new tests.

### Wave 2 — release

**W2-01 Release loom-code patch version**  after: W1-01  acceptance: 6
- Files: loom-code/**/plugin.json, loom-code/package.json, loom-code/README*.md, loom-code/CHANGELOG.md, README.md, loom-code/tests/test_write_plan_station_text.py
- Test: A6 positive: complete_suite; boundary: version_sync.
- Risk: agent-decided — patch, because no guidance, field or rule changes. If another release lands first, renumber after syncing trunk.

## Simplicity check
- Three closures (HEAD, origin, remote) joined with `or`, instead of one helper taking a phase and a list of check names — taken

## Questions asked
① — what — 這是你要的嗎？

## Risks
1. user-decided — do not overlap `simplify-adversarial-testing`; only release files may meet it (2026-12-23).
2. The `HEAD` and origin comparisons in `observe_delivery` stay, as the intent puts them out of scope; Acceptance 1 covers the function that opens the PR.
3. The re-checks guard remote writes, so a reordered or dropped check is a safety loss even when tests pass; compare the external command sequence before and after.
4. RED for Acceptance 3: remove the origin check after a PR update, watch the new row fail, then restore it.
