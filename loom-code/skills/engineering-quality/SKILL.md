---
name: engineering-quality
description: |
  Supply engineering quality standards on explicit request, including named calls from planning, implementation, independent review and adversarial checks, or perform a read-only assessment of existing code when requested. Not an implementation procedure or a closing-review verdict.
user-invocable: true
---

# Engineering quality

Select the requested mode before reading project code; if the request does not
make it clear, settle it before continuing. A named call requesting standards is
a consultation, not an assessment.

## Standards consultation

Use the caller's requested topics. If the caller names only its role, a planner
gets `code-design`; an implementer gets `baseline` and the applicable standards,
with `fixing` before any fix; an adversary gets `tests`. An independent reviewer requests the topics for its
assigned lenses: for code, `baseline`, `tests` and `code-design` as applicable;
for `docs`, `skill`, `spec` or `spec+adversarial` lenses, `docs`, plus the
`skill` topic when a skill's files are judged.

| Topic | Standard |
|---|---|
| `baseline` | [references/engineering-baseline.md](references/engineering-baseline.md); in the cases its §1 names, also [references/backfill-rules.md](references/backfill-rules.md) |
| `tests` | [references/tests-standard.md](references/tests-standard.md) |
| `code-design` | [references/code-design-standard.md](references/code-design-standard.md) |
| `docs` | [references/docs-standard.md](references/docs-standard.md) |
| `skill` | [references/skill-standard.md](references/skill-standard.md) |
| `fixing` | [references/fixing-standard.md](references/fixing-standard.md) |

Read the selected references in full in the caller's context, including
the topics they depend on. `baseline` depends on `tests` and `code-design`, and
on `docs` when the work writes docs, a SKILL.md, an agent contract, a reference
or rule text; `docs` depends on `code-design`. `baseline` and `docs` also depend
on `skill` when the work writes, changes or judges a SKILL.md or a file in a
skill's folder that the agent is sent to read; work on other docs does not read
it. Preserve every rule and its conditions.

If a required reference or requested topic is unavailable, report what is
missing and that consultation is incomplete, and stop; do not claim standards
were retrieved in full. Otherwise supply the selected standards with their topics
and sources, then return to the caller's task under its procedure and authority,
without inspecting a project, modifying files, initiating a survey, or scoring a
change. Each caller retrieves standards independently.

## Existing-code assessment

Only for an explicit request to assess an existing project, read
[references/existing-code-assessment.md](references/existing-code-assessment.md)
in full and follow it; if it is unavailable, report that and stop. Keep the
project read-only.
