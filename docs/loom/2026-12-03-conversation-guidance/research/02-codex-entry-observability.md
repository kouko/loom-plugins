---
title: "Observing registered Codex conversation guidance without extra generations"
type: loom-research
status: concluded
created: 2026-12-03
updated: 2026-12-03
tags:
  - loom/research
change: 2026-12-03-conversation-guidance
---

# Observing registered Codex conversation guidance

## Question and scope

Can candidate 5.27.0's common guidance be observed at an actual registered
Codex prose entry without additional model generations, manual rule injection,
hook-trust bypass or global installation changes? Distinguish installation,
native trust, outgoing context and real-provider behavior. The environment is
Codex CLI 0.173.0 with an isolated home and a clean candidate copy.

## Method and rationale

Use local help/config inspection, normal native hook review and the smallest
controlled transport observation. JSON reply events alone do not expose all
context. The stopping condition is an attributable host-context receipt or a
documented remaining gap; no extra LLM attempt is permitted by this inquiry.
Use applicable official documentation directly rather than broad discovery.

## Findings

- Normal installation exposed the candidate skill catalog. Eight real-provider
  attempts gave seven replies and one timeout, all before native hook trust.
  They cannot establish the new guidance's effect.
- The native review interface showed one installed UserPromptSubmit hook,
  zero active, and one requiring review. The orchestrator compared the installed
  hook and card with source, read the hook, and trusted that single candidate
  through the normal interface. It then showed one active hook. Only the
  isolated home's native trust state changed.
- Native `debug prompt-input` returned seven context records and the skill
  catalog but no card, before and after trust. Whether that diagnostic executes
  UserPromptSubmit was not established; absence there is not proof of failure.
- The independent tester's localhost-only fake Responses endpoint received one
  actual registered-host request after trust. Public card-heading, core-policy
  and catalog checks were true. The endpoint returned HTTP 400, no model ran,
  and no request body or headers were stored. This establishes context receipt
  under instrumented transport, not real-provider output or reference reading.

## Evidence

- [Local CLI help/version grounding](../evidence/codex-cli-grounding.md) and
  [independent acceptance evidence](../evidence/acceptance-test-evidence.md)
  retain commands, conditions and minimized results. The clean candidate was
  aa200bbc2; its runtime skill, hook, card and manifest content remains unchanged.
- Project source: the [Codex manifest](../../../../loom-workflow/.codex-plugin/plugin.json)
  selects the [hook definition](../../../../loom-workflow/hooks/hooks-codex.json).
  The [hook implementation](../../../../loom-workflow/hooks/visualization-card)
  takes the Codex branch, reads its bundled full card and emits canonical
  UserPromptSubmit additional context. Source inspection supports that path;
  the local capture supplies execution evidence.
- The official [hook documentation](https://learn.chatgpt.com/docs/hooks#plugin-bundled-hooks)
  documents manifest-relative paths, PLUGIN_ROOT and native review/trust.
  [Trust policy](https://learn.chatgpt.com/docs/hooks#review-and-trust-hooks)
  explains why unreviewed definitions are skipped. These are current documented
  contracts, not reconstruction of the earlier executions.
- Official [custom-provider configuration](https://learn.chatgpt.com/docs/config-file/config-advanced#custom-model-providers)
  grounds the local transport instrumentation. The tester used a unique provider,
  loopback-only endpoint and dummy environment authentication, not real credentials.

## Decision impact

Keep actual registration and context availability distinct from response quality.
Normal trust is a setup requirement, not evidence that installation failed.
The host receipt supports the selected existing-hook approach; it does not
justify claiming that the seven earlier replies used the card. No parallel
runtime or new plugin entry is needed to explain the observed behavior.

## Limitations and open questions

Post-trust real-provider response behavior, automatic full-guide reading and
the timed-out decision scenario remain unverified within the exhausted
40-attempt allowance. Any additional real-provider run requires separate
authorization. A changed CLI, candidate content, trust state or transport needs
applicability checks; this local receipt is not a cross-host guarantee.
