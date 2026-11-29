# Engineering quality prototype — plan
intent: 2026-11-29-engineering-quality-prototype@233442fc
charter: 1.1

## Current State Evidence
- Forward: `loom-code/references/engineering-baseline.md` §5 and `loom-code/skills/closing-review/references/lenses.md` code/docs rows load the shared standards.
- Reverse: `loom-code/skills/write-plan/SKILL.md` Task size and `loom-code/agents/implementer.md` baseline bind planning and implementation to those standards.
- Error: `docs/loom/research/2026-11-29-engineering-quality-skill-invocation-pilot.md` actual spawned-child probe records failed ephemeral dispatch and successful persisted retry.
- Data: `loom-code/references/tests-standard.md`, `code-design-standard.md`, `docs-standard.md` are the authoritative quality rules.
- Boundary: `docs/loom/research/2026-11-28-mattpocock-architecture-pilot.md` primary application case separates advisory survey findings from production modification.

## Task DAG

**W1-01 Build the isolated named capability** after: none acceptance: 1,5
- Files: `docs/loom/2026-11-29-engineering-quality-prototype/evidence/prototype/engineering-quality/SKILL.md` (entry), `docs/loom/2026-11-29-engineering-quality-prototype/evidence/prototype/engineering-quality/references/tests-standard.md`, `docs/loom/2026-11-29-engineering-quality-prototype/evidence/prototype/engineering-quality/references/code-design-standard.md`, `docs/loom/2026-11-29-engineering-quality-prototype/evidence/prototype/engineering-quality/references/docs-standard.md`, `docs/loom/2026-11-29-engineering-quality-prototype/evidence/probes/test_prototype_contract.py`
- Test: A1 positive: three-identical-rules; boundary: changed-obligation. A5 positive: isolated-prototype; negative: production-delta.
- Risk: agent-decided — copy standards solely into the noninstalled prototype; byte parity and scope checks prevent drift; preserve every existing production reader.

**W2-01 Validate named role retrieval and missing-provider behavior** after: W1-01 acceptance: 2,3
- Files: `docs/loom/2026-11-29-engineering-quality-prototype/evidence/host-pilot.md`
- Test: A2 positive: role-consult; negative: private-path-or-survey. A3 positive: observed-reader-events; negative: missing-provider; boundary: unavailable-host.
- Risk: agent-decided — reuse synthetic fixture, actual standards in local-only test contexts; distinguish blocked authentication and child execution from passing retrieval.

**W2-02 Compare advisory assessment with ordinary review** after: W1-01 acceptance: 4,5
- Files: `docs/loom/2026-11-29-engineering-quality-prototype/evidence/application-comparison.md`
- Test: A4 positive: known-case-and-heldout; negative: unsupported-finding. A5 positive: read-only-case; boundary: external-data-limit.
- Risk: agent-decided — compare equal-scope source evidence, use local read-only projects with authorized contexts; no external project transmission or proposal implementation.

## Simplicity check
- Single mechanical parity/scope probe; actual named-call evidence belongs only to W2-01, no duplicate parser or prose pin — taken

## Questions asked
① — what — 確認這個範圍即可開始。

## Risks
1. user-decided — confirmed prototype and evidence scope, not production integration or plugin installation.
2. agent-decided — no permanent runtime adapter, gate, or duplicate standard; the candidate remains isolated until actual evidence justifies migration.
3. agent-decided — no fabricated host pass when credentials are unavailable; evidence explicitly bounds readiness.
