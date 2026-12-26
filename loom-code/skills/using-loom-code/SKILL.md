---
name: using-loom-code
description: |
  Route general Loom implementation or engineering research requests to the right skill. Use when asked to use Loom without naming a skill.
user-invocable: true
---

# Using Loom Code

Select the skill matching the request and existing artifacts, then read and
follow its linked SKILL.md. A directly named skill goes straight to that skill.

| Request or current state | Load |
|---|---|
| Plan or start a change whose intent is absent or unconfirmed | By name: `loom-design:capture-intent`, or `loom-code:write-plan` when loom-design is not installed |
| Plan a change with a confirmed intent and no implementation plan yet | [write-plan](../write-plan/SKILL.md) |
| Implement a committed plan with a confirmed intent | [build](../build/SKILL.md) |
| Build completed, or functional changes invalidated review evidence | [closing-review](../closing-review/SKILL.md) |
| Open or reuse a PR awaiting merge for a branch, normally one with a matching review attestation | [ship](../ship/SKILL.md) |
| Alert, CI or regression failure, or dogfood incident outside an active unmerged change, arriving without a user's request to fix a bug | [maintain](../maintain/SKILL.md) |
| Run one review through a chosen outside tool for an owning Loom review skill | [external-review](../external-review/SKILL.md) |
| Explicitly consult engineering quality standards or request a read-only quality assessment of existing code | [engineering-quality](../engineering-quality/SKILL.md) |
| Resolve a factual evidence gap that could change an engineering decision, in an existing task or standalone discussion, including a small capability/version check, or consider preserving research from a merged change | [engineering-research](../engineering-research/SKILL.md) |
| Ask about cross-language comment and interface documentation standards, including temporary code | [coding-style](../coding-style/SKILL.md) |

For a change, the default is the full flow: skip a step only when the user tells
you to in plain words, then tell the user in one line which step is skipped and
continue.

The selected skill owns prerequisites, execution, and handoffs. Research is
optional, preserves the owning task and its authorization, and returns evidence
or uncertainty there; standalone research does not start a change. Routine
factual lookups without a consequential evidence gap need no research skill.
Quality consultation returns standards to the caller; standalone quality
assessment stays read-only. Neither replaces ordinary implementation or
closing-review.
Requests only for product design or workflow tools belong to their available
skills, not this implementation router.
