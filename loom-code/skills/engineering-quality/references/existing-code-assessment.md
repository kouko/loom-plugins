# Existing-code assessment

Use this mode for an explicit request to assess an existing project. Determine
the requested scope and the applicable topics, then read their standards using
the mapping in [SKILL.md](../SKILL.md). Report missing references before attempting an assessment;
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
