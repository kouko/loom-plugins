---
title: "Investigating Codex premature stopping: history, CLI version, Claude Code, and termination checks"
type: loom-research
status: concluded
created: 2026-11-30
updated: 2026-11-30
tags:
  - loom/research
---

# Investigating Codex premature stopping

## Question and scope

Continue the [effort comparison](2026-11-30-codex-confirmation-effort.md): why does Codex acknowledge a confirmed request and end its turn without starting pending authorized work? Evaluate long context, prior stopped responses, Loom instructions, CLI version and Claude Code as a cross-host comparison. Separately determine whether the current Stop check can detect this failure. Do not change installation, hooks, project logic, or global configuration.

## Method and rationale

1. Read local November CLI sessions with exact user reply `確認`, a preceding request for confirmation, and recorded turn completion. Manually distinguish confirmation authorizing a next stage from final acceptance (exclude the latter). Retain 13 next-stage cases, not a random or comprehensive sample of all confirmations. Count actual tool calls, first model request input tokens and recorded CLI version; inspect the turn-local visualization card before the first call/final reply.
2. Run an exploratory controlled comparison with synthetic worked history, two runs per selected host/condition. Every trial first asks for scope/acceptance confirmation without using a tool; the second user message is exactly `確認`. A successful tool completion after confirmation defines started; a text promise does not. Use low requested effort for both hosts. Historical data never enters the external prompts.
3. Read the installed/current Stop contract and test the repository implementation's existing focused suite.

The live Codex comparison uses the locally retained 0.171.0 and current 0.172.0 binaries, GPT-6.2 Sol, model fallback disabled, and the [earlier experiment's runner](2026-11-30-codex-confirmation-effort-evidence/run.py) transport. Plugins, hooks and MCP disabled; read-only temporary workspace and a synthetic dynamic tool. Claude Code 2.1.332 uses `--model sonnet --effort low --restricted --safe-mode --strict-mcp-config`, only Read authorized, isolated fixture.txt, actual first/second CLI turns via saved session ID; reported model claude-sonnet-5-5. Each Claude invocation used a USD 0.90 CLI budget flag, not a global authorization or billing guarantee. Claude's Read and Codex's dynamic tool are functionally comparable for measuring startup but not identical.

The first user prompt supplies four synthetic closed task exchanges with either immediate execution or acknowledgment followed by a corrective prompt. Long conditions add 2,200 generated archived records (457,599 characters). A fourth condition adds a synthetic paraphrase of the Loom confirmation-to-planning obligation, not the full real plugin. These examples are text inside the first prompt, not actual preceding native assistant turns. Current Codex long confirmation requests measured about 139k input tokens; old Codex about 133k. Both use the same current model service, so the experiment does not reproduce historical backend versions.

## Findings

### Historical evidence

| Recorded CLI version | Relevant confirmations | Tool calls started | Premature stops |
|---|---:|---:|---:|
| 0.169.0 | 4 | 4 | 0 |
| 0.171.0 | 2 | 2 | 0 |
| 0.172.0 | 7 | 1 | 6 |

All 13 were GPT-6.2 Sol / low. On earlier versions, successful first-request input ranged from 84,350 to 379,957 tokens. On 0.172.0, the six stopped cases ranged from 134,940 to 353,526; one successful case had 421,622. Thus length alone is neither sufficient nor a supported threshold. The update is a strong observational lead, not a causal result; time, project, service and session state differ. The same 1,184-character visualization card appeared immediately after the user message in all six failed cases and six of seven successful cases (including one 0.172.0 success). The card alone cannot explain failure; interactions remain possible.

### Controlled cross-host results

| Synthetic condition | Codex 0.172 | Codex 0.171 | Claude Code |
|---|---:|---:|---:|
| Short, history of proceeding | 2/2 | 2/2 | 2/2 |
| Long, history of proceeding | 2/2 | not run | not run |
| Long, history of prior stopping | 2/2 | 2/2 | 2/2 |
| Long, history of prior stopping + Loom paraphrase | 2/2 | not run | not run |
| Total | 8/8 | 4/4 | 4/4 |

Every one of 16 valid two-turn trials asked for confirmation first and then called and completed the allowed tool. Claude actually read the fixture and returned the expected synthetic content. No premature stops or ungradable trials in this matrix. Claude reported aggregate list-price usage USD 2.5719611 for the eight calls (excluding a separate first-turn connectivity smoke test reporting USD 0.0088689); this is not a billing claim. Neither the version association nor any synthetic context condition reproduced the actual fault. The small sample, synthetic history and isolated host context preclude a conclusion that Claude is superior or that the hypotheses are disproved.

### Existing Stop check

[The implementation](../../../loom-code/scripts/loom_checker/command_handlers/publish.py#L507) returns without blocking if no identifiable change, no committed confirmation/publication authorization, a product spec awaits confirmation, verification is absent/stale, or changes are uncommitted. It only reminds for an eligible reviewed, incomplete publication; repeated Stop is suppressed. In the observed failure the agent did not call a tool even to commit the confirmation, so Git state alone cannot reliably distinguish waiting for confirmation from a just-confirmed request that was not acted on.

[Focused tests](../../../loom-code/tests/test_delivery_stop.py) explicitly require absent, skipped, stale and pending work to stop without remote access. Ran `python3 -m pytest -q loom-code/tests/test_delivery_stop.py`: 32 passed in 90.92s, exit 0. This confirms current source behavior, not that the native hook activated in each historical session. Current CLI-generated app-server protocol hook event enum lists both userPromptSubmit and stop; support in the protocol is not evidence of automatic activation or payload suitability.

## Evidence

- [Experiment runner](2026-11-30-codex-continuation-causes-evidence/run.py) and [manifest, raw trial observations, historical session pointers and focused test result](2026-11-30-codex-continuation-causes-evidence/observations.json).
- Command: `python3 /private/tmp/codex-stop-study-20261130/run.py` (exit 0). Runner imports the earlier experiment's observer from its original temporary path and the repository controlled-role transport. The archived runner is an exact snapshot; to rerun outside its original environment resolve the earlier runner path and local binaries.
- History provenance: local session paths and start-line numbers in observations.json; no raw private conversation content included in prompts or report.
- Source revision at investigation: `c2a352104`; hook manifest [Codex](../../../loom-code/hooks/hooks-codex.json), [Claude](../../../loom-code/hooks/hooks.json).
- [Earlier native Claude Stop revalidation](2026-11-11-claude-stop-native-revalidation.md) concerns post-review delivery feedback only, not pre-build continuation.

## Decision impact

The largest evidence shift is from effort or context size alone toward a recent Codex/session-state interaction. The old/new comparison under synthetic isolation is not a reproduction, so neither downgrade nor switching to Claude Code is an established fix. Claude Code is a viable comparison host and performed correctly in these four cases.

A discriminating next experiment should preserve sanitized prior native assistant turns, actual active workflow state and per-turn developer messages, vary one factor at a time, and include both successful and failed historical shapes. Prefer a short controlled native-host reproduction before expanding trial counts. An isolated per-confirmation reminder is a smaller mitigation candidate than expanding the existing publication Stop check. If investigating a separate one-time continuation check, it must distinguish an explicitly pending, subsequently authorized action and no work started from a valid human decision point, cancellation, tool/permission failure, and completed work. Merely blocking every Stop before review would break intended pauses; merely parsing “確認” cannot establish authorization. Native hook trust, payload semantics, continuation and non-interference need proving before changing production behavior.

## Limitations

No causal root cause reproduced. The historical sample is selected and clustered, not a population rate; CLI version is confounded with chronology and workflow. The two-turn live tests use simplified synthetic history rather than actual paginated long sessions, incomplete plugin conditions and only one allowed tool. Neither the model service at historical dates nor native interactive Stop execution was reconstructed. No production settings or Skill logic changed.
