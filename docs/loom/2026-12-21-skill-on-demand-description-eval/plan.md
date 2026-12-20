# Evaluate skill-on-demand descriptions — plan
intent: 2026-12-21-skill-on-demand-description-eval@57cfb284
charter: 1.1

## Current State Evidence

- Forward: `loom-workflow/skills/skill-on-demand/SKILL.md` :: frontmatter description names external skill selection and specific capability gaps; wording concerns remain unmeasured.
- Reverse: `loom-workflow/skills/using-loom-workflow/SKILL.md` :: its matching row already routes external skill selection; hold it constant to isolate the leaf description.
- Error: `loom-workflow/tests/skill-on-demand/README.md` :: “Apply skill-on-demand” forces invocation, so existing execution cases cannot measure description selection.
- Data: `tests/test_loom_skill_description_catalog.py` :: rendered descriptions and a frozen historical routing corpus protect catalog accounting, not this leaf's semantic selection accuracy.
- Boundary: `docs/skill-dogfood/2026-09-13-compress-loom-skill-descriptions/cases.md` :: routing procedure uses one fresh context per request; preserve that independence and existing historical corpus.

## Task DAG

### Wave 1 — Freeze the controlled experiment

**W1-01 Prepare independent cases and description-only input catalogs** after: none acceptance: 1, 2, 3
- Files: `docs/loom/2026-12-21-skill-on-demand-description-eval/evidence/`
- Test: A1 positive: frozen-inputs; negative: forced-target. A2 positive: boundary-families; negative: load-network-confusion. A3 positive: sealed-holdout; negative: post-result-oracle-edit. Validate protocol, labels and catalog snapshots before observing responses.
- Risk: agent-decided — reuse historical fresh-context procedure and current catalog; never change frozen historical cases. Store non-executable experimental inputs/evidence only; no permanent evaluator. Keep holdout contents from the wording optimizer until final evaluation.

### Wave 2 — Run and conditionally adopt

**W2-01 Compare, iterate once if justified, and retain only demonstrated improvements** after: W1-01 acceptance: 1, 2, 3, 4
- Files: `docs/loom/2026-12-21-skill-on-demand-description-eval/evidence/`, `loom-workflow/skills/skill-on-demand/SKILL.md` (description only), `tests/test_loom_skill_description_catalog.py`, conditional workflow release metadata and READMEs
- Test: A1 positive: paired-raw-results; negative: missing-arm. A2 positive: false-positive-and-miss-counts; negative: aggregate-only. A3 positive: untouched-final-cases; boundary: regressions. A4 positive: strict-gain-with-preserved-boundaries; boundary: tie-retains-baseline.
- Risk: agent-decided — preserve all existing catalog/reader/execution coverage. Change the description budget pin and release packet only if adoption earns a production edit; unchanged wording yields an evidence-only change. No main-body, router, source or permission edits.

## Simplicity check

- none found

## Questions asked

① — what — 以上範圍確認嗎？

## Risks

1. user-decided — “開始吧” confirms the stated experiment and conditional edits. After checks, automatic non-forced push and a Ready PR are authorized; merge remains a later decision. No outside model provider is authorized.
2. agent-decided — bounded pilot: twelve development requests and eight sealed final requests, one fresh native context per request and description arm. Same catalog/request order per pair; no shared multi-case runner or body access.
3. agent-decided — loading is distinct from network permission. Explicit offline comparisons may still need this skill; ordinary missing private facts or access alone do not establish a professional-method gap. Freeze allowed selections before responses.
4. agent-decided — start with current 196-character description and the proposed 190-character candidate. Permit at most one additional wording revision for a concrete development error. Do not edit candidates using final-case results.
5. agent-decided — require strict development gains without lost correct cases, repeated confirmation of discordant development cases, and final-case preservation before adoption. A tie, ambiguous evidence or new boundary regression retains baseline; report raw counts and denominators.
6. agent-decided — use the same native model with inherited settings and randomized neutral arm labels; no other-provider execution. Supplied-catalog selection remains a simulation because installed host metadata cannot be replaced inside these agents.
7. agent-decided — no candidate may require body changes or new capabilities. If adopted, use patch release metadata synchronization for wording-only changes; include CHANGELOG, README versions and release pin test. Evidence-only results change no plugin version.
8. agent-decided — no statistical or real-host auto-loading claim from this bounded pilot. Model nondeterminism, inherited system context and catalog scope remain limits; only the target description varies between paired inputs.
