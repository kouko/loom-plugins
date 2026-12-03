# Authorized next-action continuation — plan
intent: 2026-12-03-whats-next-authorized-continuation@6fe8d788
charter: 1.1

## Current State Evidence
- Forward: `loom-workflow/skills/whats-next/SKILL.md` — description routes explicit advice and changed direction.
- Reverse: `loom-workflow/skills/using-loom-workflow/SKILL.md` — next-action route points to whats-next.
- Error: `loom-workflow/skills/whats-next/SKILL.md` — Continue within authority preserves human decisions but generic advice can precede another Go.
- Data: `loom-workflow/tests/whats-next/trigger_queries.json` — existing corpus distinguishes description selection from host activation.
- Boundary: `loom-workflow/tests/whats-next/behavior_cases.json` — existing cases retain ordinary-answer comparisons and stopping.

## Task DAG
### Wave 1
**W1-01 Improve contextual selection and authorized continuation** after: none acceptance: 1,2,3,4,5,6
- Files: loom-workflow/skills/whats-next/SKILL.md (entry), loom-workflow/skills/using-loom-workflow/SKILL.md, loom-workflow/tests/whats-next, tests/test_loom_skill_description_catalog.py, docs/loom/2026-12-03-whats-next-authorized-continuation/evidence
- Test: A1 positive: resume; boundary: advice-only. A2 positive: stalled; negative: ordinary. A3 positive: permission; negative: scope. A4 positive: done; negative: cancelled. A5 positive: recovery; negative: ceremony. A6 positive: paired; boundary: ungradable.
- Risk: agent-decided — preserve test_contract.py and root catalog coverage; admit the measured description length without changing the frozen aggregate budget. Extend selection and operation cases without a runtime mechanism.
### Wave 2
**W2-01 Synchronize release documentation and metadata** after: W1-01 acceptance: 1,2,3,4,5,6
- Files: loom-workflow/.claude-plugin/plugin.json, loom-workflow/CHANGELOG.md, loom-workflow/README.md, loom-workflow/README.ja.md, loom-workflow/README.zh-TW.md, README.md, loom-workflow/tests/scripts/test_release_metadata.py, generated manifests
- Test: A1 positive: release; negative: stale. A2 positive: release; negative: stale. A3 positive: release; negative: stale. A4 positive: release; negative: stale. A5 positive: release; negative: stale. A6 positive: release; negative: stale.
- Risk: agent-decided — minor release for station guidance; synchronize generated manifests with existing script, not manual edits.

## Simplicity check
- none found

## Questions asked
① — what — 這個範圍符合你的意思嗎？

## Risks
1. agent-decided — engineering guidance only; no independent state machine, scheduler or forced Stop hook. Description selection is separate from native activation and actual action evidence.
2. user-decided — improve contextual description and resume authorized work; preserve existing human checkpoints, cancellation, completed goals and advice-only requests.
3. agent-decided — sanitize historical patterns into public fixtures; never commit private raw transcripts or assume a subsequent Go was redundant.
4. agent-decided — behavioral comparisons are bounded observations, not universal model guarantees; preserve baseline ceiling, failures and ungradable results.
