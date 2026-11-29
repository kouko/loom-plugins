---
name: engineering-quality
description: Provide engineering quality standards when a caller requests them, or perform a read-only assessment of existing code when explicitly requested. Use for planning, implementation, independent review, or advisory engineering health checks; not to perform implementation or issue a closing-review verdict.
---

# Engineering quality (isolated prototype)

Select the requested mode before reading project code. A named call requesting
standards is a consultation, not an assessment. If the request does not make
the mode clear, distinguish consultation from existing-code assessment before
continuing.

## Standards consultation

Use the caller's requested topics (`tests`, `code-design`, `docs`). If the caller
names only its role, a planner gets `code-design`; an implementer or independent
reviewer gets all three. The provider owns the topic-to-file mapping:

| Topic | Standard |
|---|---|
| `tests` | [references/tests-standard.md](references/tests-standard.md) |
| `code-design` | [references/code-design-standard.md](references/code-design-standard.md) |
| `docs` | [references/docs-standard.md](references/docs-standard.md) |

Read the selected references in full in the current caller's context. Preserve
every rule and its conditions. If a reference or requested topic is unavailable,
report what is missing and stop; do not claim standards were retrieved. Supply
the selected standards to the caller with their topics and sources. Return to
the caller's task without inspecting a project, modifying files, initiating a
survey, or scoring a change.

Each caller retrieves the standards independently. This skill supplies the
quality rules; the caller retains its planning, implementation, or review
procedure and authority.

## Existing-code assessment

Use this mode for an explicit request to assess an existing project. Determine
the requested scope and the applicable topics, then read their standards using
the mapping above. Report missing references before attempting an assessment.

1. Read the current code and its public entry, callers and tests. Use available
   repository history to identify recurrent change, defects or costly hotspots;
   if history is unavailable, mark that evidence missing. Follow the requested
   scope and any relevant project rules.
2. Check potential findings against actual behavior and the applicable standard.
   For each proposed finding, identify the concrete problem, present source and
   maintenance evidence, cite the standard, and explain the smallest viable
   alternative and how it could be tested. Consider retaining the current shape
   when the evidence does not justify a change.
3. Return an advisory assessment: scope, substantiated findings with source
   anchors, alternatives and expected trade-offs, and evidence limitations.
   Distinguish observed results from suspected improvements. Do not invent
   findings or claim that the absence of findings proves overall quality.

Keep the project read-only; propose improvements without implementing them.
Do not modify project or installation files, transmit private project data to
external services, or generate a closing-review verdict or attestation. This
assessment does not replace independent closing review or acceptance testing.
