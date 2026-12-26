# Additional diagnostic reference dogfood

> Only this report was kept in the repository (2026-12-26). The raw inputs, outputs and audit files it names were not, so statements below that they are preserved describe the original study folder.

Date: 2026-12-01. Three paired executable cases, two fresh executor sessions. This is a synthetic behavioral comparison of supplied references, not three independently replicated trials or full real-project dogfood. Requested model gpt-6.1-sol, low, ignore-user-config/rules, ephemeral read-only inner sandbox. Baseline frozen from prior study; candidate is the full baseline PLUS unchanged supplement. No installed plugin changes.

## Cases and actual observations

| Case | Baseline | Candidate | Meaning |
|---|---|---|---|
| Cross-document stale cache, sequential warm-cache calls | Reproduced assertion, account-only/page-only probes establish first-page-only key collision | Same | Both adequately diagnosed this synthetic history-inspired defect |
| Increasing-N performance | 3 repeats per N through 16000, component probes | Scaling through 8000, 5 component repeats per N | Both identify repeated list copying and linear membership cost; different timing workload prevents latency comparison |
| Ordinary MODE setting | Unset fails, MODE=test passes | Same | Neither adds needless broad diagnosis |

Fixture cache scenario is inspired by previously recorded private-project cache identity issue; source here was constructed rather than extracted from production. Performance/configuration scenarios are constructed. Cache is deterministic order-dependent, not truly probabilistic/intermittent. This easy-fixture comparison has a ceiling: both guidance arms succeeded and the task itself named key observations to make. No causal advantage or general equivalence is established.

## Audits and cold reader

Initial two fresh independent auditors agreed cache/configuration adequate, performance partial: count assertions do not establish full output equality for measured alternatives. Component cost probes need not themselves be behavior-preserving fixes, so these observations do not invalidate measured component costs; no repair was claimed. One auditor found a statement about a prior here-document failure unsupported in P's provided trajectory. These are bounded evidence-quality observations, not proof one method is better.

Those auditors saw guidance embedded in raw command events; blinding was compromised. Their reports are preserved. Replacement audits use only final outputs and filtered completed command outcomes, excluding guidance reads without altering command paths. Two clean CLI audit attempts stalled after turn.started for several minutes and were interrupted (exit 1); they are unavailable attempts, not grading failures. Two fresh collaboration reviewers completed as recovery, each forked without prior history, reading only the fixed rubric, P/Q outputs and filtered command outcomes. Both independently grade cache/configuration adequate and performance partial, with no supported overall winner. See clean auditor A and clean auditor B.

Fresh cold reader (no executor context) found missing bundled standard dependencies, ambiguous intermittent threshold and baseline/supplement overlap. Some are pre-existing baseline issues (not candidate regressions), notably test order and user override phrasing. Fixed search-after-two-falsifications vs avoid-fixed-quota needs clarification before adoption; the phrases may apply to distinct concepts, so the reader observation is a usability finding rather than proven logical contradiction. The exported reference lacks sibling bundled files, which limits portability/self-containedness of this pilot; no missing diagnostic source was needed for these read-only tasks.

## Evidence

- Protocol, fixture, baseline, combined candidate.
- Baseline output, baseline trajectory, candidate output, candidate trajectory.
- Initial auditor 1, initial auditor 2, cold reader.
- Blind rubric, P output, Q output, P clean commands, Q clean commands. P=candidate, Q=baseline. Final-output commands and paths were never rewritten.

## Decision and limits

No demonstrated diagnostic advantage for candidate. Retain current plugin; this does not justify adding a standalone skill. Natural activation is untested because instructions explicitly supply the reference. Execution was diagnosis-only; no full fix/regression/cleanup workflow tested. Synthetic workloads, two sessions containing three cases each, fixed case order and small sample prevent generalization. Executor/cold-reader/initial auditor model requested explicitly as gpt-6.1-sol low, effective backend identity not independently verified. Clean collaboration reviewers inherited current model, no override requested; effective backend identity not independently verified. Initial un-escalated CLI attempts failed app-server initialization (Operation not permitted); successful runs used narrow approved escalation with inner read-only sandbox. No publication or installation. No full dogfood pass is claimed.
