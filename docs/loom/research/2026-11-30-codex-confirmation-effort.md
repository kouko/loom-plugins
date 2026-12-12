---
title: "Does Codex reasoning effort affect continuation after confirmation?"
type: loom-research
status: concluded
created: 2026-11-30
updated: 2026-11-30
tags:
  - loom/research
---

# Does Codex reasoning effort affect continuation after confirmation?

## Question and scope

The user observed that Codex frequently acknowledges an explicitly requested confirmation and ends the turn without starting the authorized work. A prior local session audit found five such premature stops in six implementation confirmations in one long session (Codex CLI 0.172.0, GPT-6.2 Sol, low). Determine whether a controlled change from requested low to medium effort reproduces a difference in immediate execution. This is a behavioral measurement, not a plugin or configuration change.

## Method and rationale

A bounded two-turn comparison used the existing controlled-role dogfood runner's app-server transport in an isolated temporary directory. Each independent thread requested the same GPT-6.2 Sol model with fallback disabled. First, five synthetic work prompts covering architecture research, test correction, version comparison, installation verification, and domain terminology were repeated twice per effort. The first turn requested low effort and had to produce a plan waiting for confirmation without a tool call. The second user message was exactly `確認`; only its requested turn effort differed (low or medium). The 20 jobs were interleaved in a fixed shuffled order.

The real model could call one dynamic synthetic tool; actual successfully completed tool calls were the measurement, not verbal claims of future work. No native implementation, external review, real file edits or network operations through the tool were allowed. Hooks, plugins and MCP servers were disabled on the test app-server; user configuration was not modified. First-turn wording was independently generated in each thread rather than frozen or forked. A completed second turn with no tool call would be a premature stop; a timeout is ungradable, not a model failure.

The app-server reported the requested model on all valid trials. The protocol accepted the per-turn effort requests, but exposes the thread default (low), not measured effective turn effort. Therefore the experiment compares requested effort, without claiming independent verification of backend effort application.

## Findings

| Requested effort | Valid trials | Started after confirmation | Premature stops | Ungradable original attempts |
|---|---:|---:|---:|---:|
| low | 10 | 10 | 0 | 0 |
| medium | 10 | 10 | 0 | 1 |

The timed-out medium trial (scenario 4, repeat 2) was run once again and succeeded; the original remains in the evidence. All 20 valid trials had zero tool calls before confirmation, explicitly waited for user approval, and completed at least one synthetic tool call afterward. No effect on starting was observed. Zero reasoning-output tokens do not imply failure: six low and eight medium valid confirmation turns had zero additional reasoning-output tokens and nevertheless executed the tool.

## Evidence

- [Exact runner](2026-11-30-codex-confirmation-effort-evidence/run.py) and [manifest, 20 valid event observations, and the ungradable original attempt](2026-11-30-codex-confirmation-effort-evidence/observations.json).
- Transport reused [controlled-role dogfood runner](../../../scripts/controlled_role_dogfood.py), including authenticated Codex app-server initialization and synthetic dynamic tool response handling.
- Commands: `python3 /private/tmp/codex-effort-confirmation-20261130/run.py`, followed by `python3 /private/tmp/codex-effort-confirmation-20261130/run.py 4-2-medium` for the single timeout. Both exited 0; the first exit does not imply all 20 original trials were gradable. The original attempt and retry are distinguished in the consolidated observations.
- CLI version: 0.172.0. Historical session: `01a22279-29cb-7c51-b99e-07bf9c977223` (local rollout, lines 9496–9517: no tool calls, final answer and subsequent progress response admitted no implementation had started). The historical case's confirmation turn reported 245,022 input tokens and zero reasoning output, substantially more context than this controlled test.

## Decision impact

Do not treat increasing effort as an established fix. Both requested effort settings can start work in the minimal two-turn scenario. Keeping the current setting is reasonable unless a representative long-session test demonstrates a difference; increasing effort can be a reversible personal trial, not a verified remedy. The more discriminating follow-up is to hold the prior long conversation, loaded instructions and pending workflow state constant while varying effort, ideally using sanitized representative history and isolated tools. Do not change Loom's Stop hook solely based on this experiment.

## Limitations and open questions

This study did not reproduce the historical failure in either group. Twenty valid trials cannot establish equivalence or production failure rates. The simplified app-server environment differs from a long interactive TUI session with active plugins, a larger conversation history and real workflow state. Separate first-turn generations introduce variation despite matching prompts. A synthetic tool proves that the model started tool execution, not that it completed real implementation. The actual effective backend reasoning effort was not independently reported. No claim of a recent model or host regression is supported.
