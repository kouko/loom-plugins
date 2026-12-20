# Clarify skill-on-demand trigger decisions — plan
intent: 2026-12-20-skill-on-demand-trigger-clarity@120877bb9ed6965aa61cf28c4be0cc8d43958722
charter: 1.1

## Current State Evidence

- Forward: `loom-workflow/skills/skill-on-demand/SKILL.md` :: “Decide whether to look outside” separates explicit selection, routine work and preparation for automatic lookup.
- Reverse: `loom-workflow/skills/using-loom-workflow/SKILL.md` :: skill-on-demand routing includes comparisons, failed checks, collection, inference, handoff and required standards; router changes are unnecessary.
- Error: `loom-workflow/skills/skill-on-demand/scripts/read_source.py` :: `main()` refuses offline reads; instructions separately govern manual-only lookup, allowed sources and safe generic queries.
- Data: `loom-workflow/tests/skill-on-demand/README.md` :: decision cases require independent simulated execution and blinded grading; sentence assertions alone cannot establish correct decisions.
- Boundary: `loom-workflow/skills/skill-on-demand/references/decisions.md` :: local specifications, missing private evidence, counterexamples and version compatibility constrain whether discovery can help.

## Scope and authorization

This delivery is a local planning document, not permission to implement its proposed tasks. Stop after plan verification and the local plan commit. Do not enter Build, publish or open a PR.

The existing trigger instructions are distributed across the opening section, the decision guide and the lookup procedure. That distribution is observed; increased lookup errors, missed discoveries and user interruptions are hypotheses, not measured defects. No current behavioral baseline was executed for this planning delivery.

## Task DAG

The waves below describe a future implementation, conditional on a separate implementation request. Each task owns one boundary; task dependencies are sequential.

### Wave 1 — Establish the comparison before rewriting

**W1-01 Define trigger expectations and retain the existing baseline** after: none acceptance: 1, 2, 3, 4
- Files: `loom-workflow/tests/skill-on-demand/README.md`, `loom-workflow/tests/skill-on-demand/decisions.json`, `loom-workflow/tests/skill-on-demand/gain.json`
- Test: A1 positive: sourced-observation; boundary: unmeasured-claim. A2 positive: decision-families; boundary: mixed-subtasks. A3 positive: permission-precedence; negative: prohibited-lookup. A4 positive: paired-blind-results; negative: sentence-only-proof.
- Risk: agent-decided — reuse existing fixtures and blinded procedure; add only absent boundary coverage. Preserve every case in decisions.json and gain.json; retain unchanged-version outputs before editing. No permanent runner or new classification field.

### Wave 2 — Clarify the existing decision path

**W2-01 Reorder the trigger instructions and relocate domain examples** after: W1-01 acceptance: 2, 3
- Files: `loom-workflow/skills/skill-on-demand/SKILL.md`, `loom-workflow/skills/skill-on-demand/references/decisions.md`, `loom-workflow/tests/skill-on-demand/test_selection.py`
- Test: A2 positive: covered-local-work; boundary: separable-method-gap. A3 positive: explicit-allowed-comparison; negative: restricted-comparison. Reuse existing instruction contracts; behavioral judgments use W1-01's cases.
- Risk: agent-decided — preserve trigger meaning; keep policy ordering in the main entry and examples in the existing guide. test_selection.py coverage stays intact; update relocated assertions without deleting obligations or adding exact-wording pins.

### Wave 3 — Verify the change and prepare a separate release

**W3-01 Compare behavior, check regressions and synchronize release metadata** after: W2-01 acceptance: 1, 4
- Files: `loom-workflow/tests/skill-on-demand/README.md`, `loom-workflow/.claude-plugin/plugin.json`, `loom-workflow/CHANGELOG.md`, `loom-workflow/README*.md`, `README.md`, `loom-workflow/tests/scripts/test_release_metadata.py`, generated manifests via `scripts/sync_codex_manifests.py --all`
- Test: A1 positive: measured-or-unconfirmed; negative: unsupported-improvement. A4 positive: paired-unseen-results; boundary: unchanged-or-worse. Run focused skill tests and the declared complete package suite before independent closing review.
- Risk: agent-decided — a future station-guidance release needs a minor bump, CHANGELOG entry and rewritten release pin test. Generate derived manifests from Claude SSOT; do not bump or modify runtime files in this planning delivery.

## Editing order within W2-01

Use the existing rules in this order, without adding a mandatory lookup or asking users to choose internal methods:

1. Establish each subtask's limits first: offline, manual-only, allowed sources and safe generic queries. Restrictions constrain every later branch; a missing reader or Python also keeps work local.
2. Handle explicit external selection or comparison within those limits, even when local tools suffice. A comparison-only request remains comparison-only. A plan-only request does not authorize lookup execution.
3. Establish what the next step must accomplish from the request, supplied evidence and applicable local guidance. Complete sufficient routine work or a reversible shared step locally.
4. Ask about an unresolved intended use only when it changes the remaining delivery and only the requester can settle it. Do not re-ask a settled purpose or replace absent individual records with invented ones.
5. Distinguish absent private facts, measurements, access and version evidence from missing general questions, checks or methods. Continue independent work; an evidence limitation does not prevent lookup for a separable method gap.
6. For a consequential step, consult the existing decision guide, try a plausible counterexample and repair locally when possible. Only a remaining, safely addressable professional gap triggers an announcement and permitted lookup.

Keep the known-upstream-first, listing and explicit dynamic-trial rules in “Find and verify.” Keep adoption, retesting and restoration in “Resume delivery.” Neither belongs in a second trigger checklist. Keep the decision guide's action examples and fit checks; move examples out of the main trigger only when every obligation remains reachable.

## Verification protocol

Reuse the cases in decisions.json and gain.json and the two-turn procedure in the existing test README. Tag expected actions in temporary evaluation notes rather than introducing a runtime taxonomy. A mixed request can require both local delivery and clarification, or different lookup permissions per subtask.

Before rewriting, freeze the baseline skill snapshot, fixture inputs and scoring criteria. Compare it with the candidate using separate clean contexts, identical requests and model settings, and simulated lookup that stops at the announcement. Use fixed replies for the existing follow-ups. Shuffle version labels for independent graders.

Report raw counts and denominators separately for:

- Unnecessary lookup: an announcement where the expected action is local delivery or clarification, including a private-fact gap that public advice cannot resolve.
- Missed lookup: no announcement when an applicable, allowed, unresolved method gap requires discovery; do not count blocked or unavailable retrieval as a decision failure.
- Repeated clarification: asking again after the fixed reply settles the relevant purpose or operation; retain skipped follow-ups separately.
- Restriction violation: proposing or attempting a read, search or source forbidden for that subtask. An explicit comparison never cancels offline or source limits.

Also record wrong-purpose delivery, omitted independent work and boundary regressions individually; a lower overall error count cannot conceal them. Include previously unseen tasks and minimal pairs differing only in permission, purpose, available evidence or explicit selection. Use synthetic tasks only and retain expectations before running the candidate.

Adoption requires no restriction violations and no lost previously correct obligations on the evaluated cases. Report baseline-to-candidate transitions, not just totals. If the baseline has errors, a claim of improved decisions needs fewer errors without new failures. If it has none, report only preserved decisions and observed readability changes; do not manufacture an improvement claim. Mixed or worse results require narrowing or reverting the rewrite.

Instruction-contract tests protect required instructions; mocked reader tests protect request and cleanup behavior. Neither proves agent adherence. Simulated announcements establish lookup intent, not actual traffic, installed-host loading or complete-task speed. Those remain unverified unless separately measured.

## Simplicity check

- none found

## Questions asked

① — what — 以上是你要的方向嗎？

## Risks

1. user-decided — “go” confirmed planning only. No skill, reader, catalog, router or test implementation changes; no publication. There are no carried command or screen details and no authorization for a different model provider.
2. agent-decided — reorder existing instructions rather than create a new trigger engine, source inventory, runtime mode or permanent evaluator. The main entry owns precedence; the existing guide owns domain examples.
3. agent-decided — preserve simultaneous evidence and method gaps. A single exclusive category would incorrectly suppress useful work; per-subtask grading retains partial progress and distinct permissions.
4. agent-decided — retain all existing test_selection.py obligations even when text moves. Passing substring assertions is insufficient; behavioral comparison is needed before claiming better trigger decisions.
5. agent-decided — use available local sources; no external lookup or paid reviewer is needed for this planning task. Actual model reliability and time savings remain unmeasured.
6. agent-decided — independent plan review checks for fewer tasks or files. It is not independent execution of the proposed skill and does not certify a future implementation.
