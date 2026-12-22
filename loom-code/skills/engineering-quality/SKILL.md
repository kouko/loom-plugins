---
name: engineering-quality
description: |
  Supply engineering quality standards on explicit request, including named calls from planning, implementation, independent review and adversarial checks, or perform a read-only assessment of existing code when requested. Not an implementation procedure or a closing-review verdict.
user-invocable: true
---

# Engineering quality

Select the requested mode before reading project code. A named call requesting
standards is a consultation, not an assessment. If the request does not make
the mode clear, distinguish consultation from existing-code assessment before
continuing.

## Standards consultation

Use the caller's requested topics. If the caller names only its role, a planner
gets `code-design`; an implementer gets `baseline` and the applicable standards,
with `fixing` before any fix; an adversary gets `tests`. An independent reviewer requests the topics for its
assigned lenses: for code, `baseline`, `tests` and `code-design` as applicable;
for `docs`, `skill`, `spec` or `spec+adversarial` lenses, `docs` and its
`code-design` dependency.

The provider owns the topic-to-file mapping:

| Topic | Standard |
|---|---|
| `baseline` | [references/engineering-baseline.md](references/engineering-baseline.md) |
| `tests` | [references/tests-standard.md](references/tests-standard.md) |
| `code-design` | [references/code-design-standard.md](references/code-design-standard.md) |
| `docs` | [references/docs-standard.md](references/docs-standard.md) |
| `fixing` | [references/fixing-standard.md](references/fixing-standard.md) |

Read the selected references in full in the current caller's context, including
references needed to follow their rules (`baseline` depends on `tests`,
`code-design` and `docs`, and on `fixing` only before a fix; `docs` depends on
`code-design`; `fixing` depends on none). Preserve every rule and its conditions. If a
required reference or requested topic is unavailable, report what is missing and
that consultation is incomplete; do not claim standards were retrieved in full.
Otherwise supply the selected standards to the caller with their topics and
sources. Return to the caller's task without inspecting a project, modifying
files, initiating a survey, or scoring a change.

Each caller retrieves the standards independently. This skill supplies the
quality rules; the caller retains its planning, implementation, or review
procedure and authority.

## Existing-code assessment

Use this mode for an explicit request to assess an existing project. Determine
the requested scope and the applicable topics, then read their standards using
the mapping above. Report missing references before attempting an assessment;
do not claim a complete assessment when applicable standards are unavailable.

1. Read the current code and its public entry, callers and tests. Use available
   repository history to identify recurrent change, defects or costly hotspots;
   if history is unavailable, mark that evidence missing. Follow the requested
   scope and any relevant project rules. Notice where understanding one behavior
   requires repeatedly following callers across modules, tracking rules that live
   in multiple places, or learning a large interface. Treat these observations
   as exploration leads, not findings by themselves.
2. Check potential findings against actual behavior and the applicable standard.
   For each proposed finding, identify the concrete problem, present source and
   maintenance evidence, cite the standard, and compare the current path with
   the smallest viable alternative: what caller responsibilities, places edited
   together or test difficulties would it remove, retain or introduce? Explain
   how to verify the expected difference. Consider retaining the current shape
   when the evidence does not justify a change.
3. Return an advisory assessment: scope, substantiated findings with source
   anchors, alternatives and expected trade-offs, and evidence limitations.
   Order candidates by evidence strength and expected impact on maintenance or
   testing. Distinguish confirmed problems, evidence-backed opportunities worth
   exploring, and leads that still need verification; do not present the latter
   as established problems or claim that suggested improvements were measured.
   Do not invent findings or claim that the absence of findings proves overall
   quality.

Keep the project read-only; propose improvements without implementing them.
Do not modify project or installation files, transmit private project data to
external services, or generate a closing-review verdict or attestation. This
assessment does not replace independent closing review or acceptance testing.
