---
title: "Matt Pocock diagnosing-bugs: diagnostic feedback loops in Loom"
type: loom-research
status: concluded
created: 2026-12-01
updated: 2026-12-01
tags:
  - loom/research
---

# Matt Pocock diagnosing-bugs: diagnostic feedback loops in Loom

## Question and scope

Does the upstream hard-bug workflow provide a capability beyond Loom's existing debugging discipline, and should it be a standalone skill or an improvement to existing guidance? Evidence conditions: identify an actual missing instruction or caller, distinguish existing standards from new methods, and establish whether the recent Codex continuation incident illustrates the gap. No plugin, hook, project runtime, or installed configuration changes; no external publication. Behavioral superiority requires a matched trial that reproduces the real symptom, not just a source comparison.

## Method and rationale

Source comparison plus a lightweight trade study and retrospective examination of a real incident. Upstream retained checkout is commit `6f7f7831a625f040a8e06a0e7954826b87ce775a`; Loom local `origin/main` is `dee532d9faafae3701ceb155977d85255a059519` (loom-code 3.96.0). Read the complete upstream skill, its OpenAI metadata and manual feedback-loop shell template, current Loom baseline, tests standard, engineering-quality provider, Maintain, engineering-research and relevant Build/Ship/entry routing. Reuse two earlier controlled comparisons and inspect the actual native session. Criteria: diagnostic specificity, availability before implementation, consistency with existing ownership and TDD, non-interference with routine fixes, and maintenance cost. This resolves structure and prioritization, not behavioral effects; a new live repeated model experiment is a separate decision.

## Findings

| Upstream discipline | Loom coverage | Increment worth evaluating |
|---|---|---|
| Establish a fast repeated signal for the exact symptom before fixing | Baseline §3 requires a reliable failing test or recorded command/input/observation | Concrete choice of reproduction mechanisms, measurable signal specificity, repeatability and speed; preserve original scenario |
| Reproduce then minimize, including intermittent cases | Baseline §3 isolates by commit, data, dependency or boundary; bounds intermittent conditions | Remove candidate inputs one at a time while preserving failure; measure observed reproduction frequency with explicit denominator and conditions |
| Generate competing falsifiable explanations, then probe one variable | Baseline §3 already requires falsifiable predictions, one variable and observation log; research methods already call for disconfirming evidence | Rank more than one plausible cause when ambiguous; report what would distinguish them; no fixed hypothesis quota or user checkpoint |
| Targeted observation, performance baseline | Baseline proposes instrumentation when reproduction fails; engineering-research already describes profiling/baselines and hypothesis-driven diagnosis | Tag temporary instrumentation, prefer targeted probes, measure relevant workload before changing performance-sensitive code |
| Regression at the actual call boundary and verified mutation | Tests standard §§1, 3–4, engineering baseline §§1–3 and #184 already require correct coverage and confirmed mutation | Re-run original scenario in addition to minimized regression; if no correct test interface exists, record the architectural limitation rather than count a weak proxy as evidence or silently waive TDD |
| Cleanup and retain confirmed explanation | Baseline includes reverting speculative changes; routine Build/Ship owns verification | Explicitly remove temporary instrumentation, preserve useful diagnostic evidence, distinguish confirmed cause from mitigations |

The upstream `agents/openai.yaml` is presentation metadata. `scripts/hitl-loop.template.sh` is a  two-helper interactive terminal scaffold (`step`, `capture`), not an automated debugger: requires a human to perform and report an action, prints captured values, and needs adaptation for each case. It cannot itself reproduce Codex interactive execution. No reason to import a generic interactive script before a real unmet manual-observation need. Do not copy the upstream absolute no-loop/no-hypothesis rule, fixed 3–5 count, requirement to display hypotheses before testing, or implicit regression exemption. Read-only preliminary observation and candidate hypotheses can guide the search for a loop, intermittent causes may be difficult to reduce, and Loom's actual repair requires its existing authorization and test obligations. No evidence supports the upstream rhetorical percentage of a bug fixed by constructing a loop.

### Real incident: Codex stops after authorization

Native Codex CLI 0.172.0 session in a private project, 2026-11-30. Parsed local JSONL `task_started`, `turn_context`, response-item tool calls and `task_complete`; inspected exact user messages, recorded developer prompt, and first-call timestamp. No transcript exported or sent to a third party.

| Turn start (Taipei) | Recorded model/effort | Calls before completion | Evidence lines |
|---|---|---:|---|
| 20:48:21 | 6.2 Sol low | 0 | 1355–1366 |
| 21:02:47 | 6.2 Sol low | 0 | 1369–1382 |
| 21:03:18 | 6.2 Sol low | 0 | 1384–1393 |
| 21:03:30 | 6.2 Sol low | 0 | 1395–1404 |
| 21:04:18 | 6.2 Sol low | 0 | 1406–1415 |
| 21:05:01 | 6.2 Sol low | 0 | 1421–1430 |
| 21:05:24 | 6.1 Sol low | 76 | 1434–1886; first call 21:05:33.228 |

The last three requests are text-identical (lines 1408, 1423, 1444). New continuation prompt first present at 1373, before five further failed turns. The switched model started a tool in 9.061 seconds, continued using tools and its turn-end report described completed modifications and local testing; implementation quality and reported test totals are not independently verified here. This is a strong within-session lead, not isolated causality: elapsed time, accumulated context, model-specific developer messages, and backend state may differ. Recorded effort is low for both, effective backend effort unknown. Earlier isolated tests (20/20 effort and 16/16 cross-host starts) did not reproduce the defect; prompt A/B baseline ceiling also gave no measured gain. The historical trace can be classified as a failed or successful start but cannot itself execute the bug again. The missing capability here is a representative, repeatable native reproduction, not a lack of TDD tests for a known code line.

A future diagnostic pilot should define failure as terminal completion without a successful relevant tool call when there is explicitly authorized pending work; distinguish deliberate waits, completed work, denied tools, timeouts and errors. Preserve a sanitized representative session history and active workflow conditions, isolate fixture and tool effects, compare 6.2/6.1 with counterbalanced order under matched CLI, instructions and requested effort; classify ungradable outcomes separately. Observe restarts and other changes rather than treating one model switch as root cause. First verify a representative 6.2 failure can recur; if not, report non-reproduction and do not claim a fix. The historical log classifier is an observation method, not a live red-capable harness. No new live inference or plugin experiment was executed in this research.

## Evidence

- Upstream primary [skill](https://github.com/mattpocock/skills/blob/6f7f7831a625f040a8e06a0e7954826b87ce775a/skills/engineering/diagnosing-bugs/SKILL.md), [manual shell template](https://github.com/mattpocock/skills/blob/6f7f7831a625f040a8e06a0e7954826b87ce775a/skills/engineering/diagnosing-bugs/scripts/hitl-loop.template.sh), [agent metadata](https://github.com/mattpocock/skills/blob/6f7f7831a625f040a8e06a0e7954826b87ce775a/skills/engineering/diagnosing-bugs/agents/openai.yaml).
- Loom pinned [engineering baseline §3–4](https://github.com/kouko/loom-plugins/blob/dee532d9faafae3701ceb155977d85255a059519/loom-code/skills/engineering-quality/references/engineering-baseline.md), [tests standard](https://github.com/kouko/loom-plugins/blob/dee532d9faafae3701ceb155977d85255a059519/loom-code/skills/engineering-quality/references/tests-standard.md), [engineering-quality](https://github.com/kouko/loom-plugins/blob/dee532d9faafae3701ceb155977d85255a059519/loom-code/skills/engineering-quality/SKILL.md), [Maintain](https://github.com/kouko/loom-plugins/blob/dee532d9faafae3701ceb155977d85255a059519/loom-code/skills/maintain/SKILL.md), [engineering-research](https://github.com/kouko/loom-plugins/blob/dee532d9faafae3701ceb155977d85255a059519/loom-code/skills/engineering-research/SKILL.md), its research-methods reference, [Build](https://github.com/kouko/loom-plugins/blob/dee532d9faafae3701ceb155977d85255a059519/loom-code/skills/build/SKILL.md), [Ship](https://github.com/kouko/loom-plugins/blob/dee532d9faafae3701ceb155977d85255a059519/loom-code/skills/ship/SKILL.md). Build and implementer explicitly consult the baseline; Maintain has a separate early reproduction instruction and routes uncertain premises to research. General research supports diagnosis before a fix, but no dedicated operational loop method is named there. Capture-intent owns problem and acceptance, not diagnosis.
- Prior screening [follow-up](2026-11-28-mattpocock-follow-up.md). Earlier Codex study records on [confirmation effort](2026-11-30-codex-confirmation-effort.md) and [continuation causes](2026-11-30-codex-continuation-causes.md) (uncommitted at the time; read actual reports, prior tests not rerun). Native event counts independently extracted from the local session above for this review.

## Decision impact

| Option | Actual new capability | Cost / risk |
|---|---|---|
| Keep existing behavior | Already has sound reproduce/isolate/hypothesis/fix discipline and research | No new operational hints; early callers may not find the detailed baseline |
| Focused diagnostic reference or guidance in existing engineering-research and shared baseline (preferred pilot) | Concrete feedback-loop selection, signal quality, original scenario recheck and temporary instrumentation cleanup; reachable before Build | Smallest scope; avoid copying baseline rules twice; prove reachability and useful results first |
| Standalone diagnosing-bugs skill callable on demand | Dedicated entry for complex incidents before implementation, more visible and reusable across stations | New routing and overlap with research, Maintain and baseline, risk of over-firing for ordinary bugs and bypassing intent |

Recommend a bounded pilot of a focused early diagnostic procedure versus unmodified Loom on a real hard-bug case (and an ordinary-fix negative control). The case above is one possible evaluation input; another reproducible ordinary software incident should complement it to avoid overfitting to a model issue. Require an exact-symptom signal, supported discrimination of competing causes, explicit uncertainty if unreproducible, no production edits without existing authorization, and no unnecessary extra procedure for straightforward fixes. Only choose an independent skill if the comparison shows an existing entry/routing gap cannot be solved with a small reference or named existing call. Adopt no production rule now. Keep existing shared TDD/quality rules and station boundaries; diagnostic methods do not authorize fixes.

## Limitations and open questions

Fixed upstream snapshot, not a refreshed latest release. Source coverage alone is not effectiveness evidence; subsequent bounded pilots are recorded below. Native same-session observation does not establish the model as root cause or a causal effect of the added prompt. No live reproducer established. The preferred placement remains provisional until comparative behavior evidence; the question is concluded at structural assessment scope only. No plugin changes or publication.


## Follow-up experiments and retained decision (2026-12-01)

Three bounded evaluations were executed and retained:

- [Initial historical-record pilot](../../skill-dogfood/2026-12-01-diagnosing-bugs/report.md): fresh executors classified real native event metadata; candidate made evidence boundaries more explicit, without live reproduction. Audit/cold-reader context limitations remain recorded.
- [Three executable paired cases](../../skill-dogfood/2026-12-01-diagnosing-bugs-rounds/report.md): constructed cache, scaling and configuration scenarios; both groups diagnosed cache/configuration adequately, performance verification partial. Two replacement fresh blind reviews found no overall winner. These were three cases in two executor sessions, not three independent repeated experiments or real-project full debugging.
- [One-sentence reporting comparison](../../skill-dogfood/2026-12-01-research-output-guidance/report.md): full engineering-research versus identical guidance plus one output requirement, same three evidence packets. Both fresh reviewers found both adequate; no supported benefit. Source names weakened anonymity; evidence packet and small sample permit ceiling effects.

Current decision supersedes the provisional placement recommendation above: retain the current plugin and existing engineering-research wording. Neither the larger diagnostic supplement nor the short reporting sentence demonstrated enough incremental value to adopt. Preserve all original inputs, outputs, command evidence and audits. No plugin changes, installation, commit or publication performed. This decision does not establish equivalence on hard real-world incidents; reconsider only with a concrete unmet diagnostic/reporting need and representative evidence.
