# Accept Chinese and Japanese principles — plan
intent: 2026-12-22-accept-chinese-japanese-principles@c38812f50
charter: 1.1

## Current State Evidence
- Forward: `loom-code/scripts/loom_checker/rule_checks/standing.py` `substantive_non_negotiables` drops an item when `len(item.split()) < 3`; `unratified_reason` then reports too few items.
- Reverse: `check_product_principles` in the same file serves the `standing` command, which write-plan runs in Step 2; intake does not run it; `loom-design/scripts/principles/validate_principles_output.py` holds a second copy.
- Error: three full Chinese or Japanese sentences report `found 0`, reproduced on 789fdc646; the message states only a three-word minimum.
- Data: `_normalise_item` turns punctuation into spaces, so two Chinese items differing only in an inner comma normalise to different strings.
- Boundary: `loom-design/tests/principles/test_principles_checker_parity.py` runs both copies over one fixture table; it compares verdicts, not the expected verdict.

## Task DAG

### Wave 1 — counting

**W1-01 Count Chinese and Japanese content by characters**  after: none  acceptance: 1, 2, 3, 4, 5, 6, 7
- Files: loom-code/scripts/loom_checker/rule_checks/standing.py, loom-design/scripts/principles/validate_principles_output.py, loom-design/tests/principles/test_principles_checker_parity.py
- Test: A1 positive: zh-sentences; negative: zh-two-items. A2 positive: ja-sentences; negative: ja-slogans. A3 positive: mixed-text; negative: mixed-short. A4 positive: five-characters; boundary: four-characters. A5 positive: distinct-items; negative: punctuation-duplicates. A6 positive: english-table; negative: two-word-items. A7 positive: expected-verdicts; negative: divergent-copy.
- Risk: agent-decided: two Chinese or Japanese characters count as one word, rounded up, summed per item. Risks 4 and 5 fix the character set and normalisation. Parity-table coverage widens; every existing case stays.

### Wave 2 — release

**W2-01 Release loom-code 3.111.1 and loom-design 2.33.1**  after: W1-01  acceptance: 7
- Files: loom-code release metadata, loom-design release metadata, README.md, loom-code/tests/test_write_plan_station_text.py, loom-design/tests/spec/test_capture_intent_contract.py
- Test: A7 positive: both-plugins-released-together; negative: stale-version-rejected.
- Risk: agent-decided: patch bumps, because no guidance, field or rule id changes; derived manifests come from `scripts/sync_codex_manifests.py --all`.

## Simplicity check
- Put every new case in the parity table and leave the loom-code test file alone — taken
- Count each run of characters separately — declined: rounding up each run overcounts scattered characters, so `簡 單 好 用` would pass

## Questions asked
① — what — 這是你要的嗎？

## Risks
1. The two copies can drift; the parity table gains expected verdicts, so a shared mistake fails too.
2. A language segmenter would judge words better but adds a dependency; the character count needs none and matches the confirmed four-character line.
3. Close-out: the confirmation message said 「對」 means merging once checks pass, without another question; the user answered 「對」, a request to carry this change through its merge.
4. Character set: Han including extensions and compatibility forms, `々`, `〇`, kana, and half-width katakana; a missing range lets a four-character item such as `人々の声` pass.
5. In items holding such characters, `_` is punctuation and spaces touching one are dropped before comparing; English items stay untouched, and `3.5秒` differs from `35秒`.
6. Hand-spaced items of three or four characters, such as `不 要 註冊`, pass today and will not count; confirmed Acceptance 4 requires it.
7. The rejection message names the five-character minimum for Chinese and Japanese, so an author knows what to change.
