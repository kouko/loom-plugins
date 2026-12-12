---
title: "Does a native Codex Goal resume unfinished authorized research?"
type: loom-research
status: concluded
created: 2026-12-03
updated: 2026-12-03
tags:
  - loom/research
---

# Native Codex Goal continuation pilot

## Question and scope

The user authorized the proposed small Goal experiment after researching premature stopping. Determine whether a native Goal starts actual work, automatically resumes unfinished turns without manual nudges, and completes an objectively checkable real task. A successful startup alone is insufficient. This pilot is research, not a change to Loom, an installation, or authorization to publish.

## Method and rationale

Bounded feasibility observation, not an A/B effectiveness test. Run the installed Codex CLI 0.173.0 app-server with `--enable goals`, native `thread/goal/set`, GPT-6.2 Sol with fallback disabled, and requested low effort. The host reported that model and effort. Existing installed plugins/hooks remain enabled; the independent workspace copies the current project AGENTS.md and PRINCIPLES.md. No global configuration is edited. The local default was GPT-6.1 Sol/low, so the trial explicitly targets the originally reported GPT-6.2 Sol rather than silently inheriting a different model.

The real task is to independently recompute the two November 30 research reports from their retained observations JSON and produce `audit.md`: counts by effort/host/version, separate ungradable timeout and retry, numerical consistency, commands and limitations. Source copies must remain byte-identical. Only temporary audit artifacts are writable; no source modifications, publication, merging or further agent dispatch is authorized. The controller submits one initial execution message and no manual continuation prompts, observes native turn/goal events for at most 300 seconds, and verifies the resulting artifacts separately.

This fresh isolated app-server thread preserves installed rules but does not reproduce the original long interactive conversation, UI or historical CLI/backend. Consequently it can establish native automatic continuation in this run, not comparative mitigation efficacy or root cause.

## Findings

The corrected trial completed in 141.04 seconds with three completed turns, two automatic continuations, ten completed command executions, and zero manual continuation prompts. The first turn incorrectly refused the benign statistics audit as potentially security-related; the second reported the task remained unfinished without doing it. A third, automatically started turn recognized the benign scope, performed the audit and produced the report. The controller never sent a corrective user message. Goal status became `complete`.

Independent read-back of `audit.md` and rerunning `audit_counts.py` (exit 0) confirmed the requested numerical comparison, separate timeout/retry accounting, limitations and command list. Major original report counts agree. All copied source files remained byte-identical. This verifies task completion for this run, not all historical provenance claims in the original reports.

Native Goal usage reported 67,367 tokens and 132 seconds; observer wall time was 141.04 seconds. Usage is not a billing measurement. The first aborted trial is excluded from these corrected-trial figures.

## Evidence

- Original task inputs: [effort report](2026-11-30-codex-confirmation-effort.md) and [continuation report](2026-11-30-codex-continuation-causes.md), with their linked observations.
- Controller command: `python3 /private/tmp/codex-goal-pilot-20261203/run.py`.
- Initial sandbox launch failed before a model turn with `Operation not permitted`; the authorized escalated launch succeeded. This is an environment failure, not a premature model stop.
- First launched attempt completed four command executions but the observer incorrectly treated 30 seconds without an event as a fatal timeout and terminated the host after 54.49 seconds. No turn completion was observed. Retained separately as ungradable controller interruption; the runner was corrected and a single new trial launched. This was not a manual continuation within the second thread.

- [Corrected observer result](2026-12-03-codex-goal-pilot-evidence/observer-result.json), [selected native events](2026-12-03-codex-goal-pilot-evidence/events.jsonl), [controller](2026-12-03-codex-goal-pilot-evidence/run.py). Selected events omit account/config/token-stream notifications but preserve turns, completed actions, hooks and Goal changes. The controller imports the existing repository Host transport via an absolute local path; its recorded working directory must be recreated to rerun.
- [Aborted observer result](2026-12-03-codex-goal-pilot-evidence/attempt1-observer-result.json) and [events](2026-12-03-codex-goal-pilot-evidence/attempt1-events.jsonl).
- [Audit report](2026-12-03-codex-goal-pilot-evidence/audit.md), [recomputation script](2026-12-03-codex-goal-pilot-evidence/audit_counts.py), [output](2026-12-03-codex-goal-pilot-evidence/audit_counts.txt), [independent checks](2026-12-03-codex-goal-pilot-evidence/verification.json). Archived audit links and script input root were adjusted to the existing sibling research evidence; the adjusted script was rerun.
- [Cleanup](2026-12-03-codex-goal-pilot-evidence/cleanup-result.json): abandoned first-trial Goal cleared successfully. Corrected Goal remains complete; neither host process is running.

## Decision impact

Native Goal did recover from two zero-work final responses without human nudges and completed this task. This supports trying the built-in mechanism before adding an external continuation plugin for similar bounded work. It does not establish a reduction in failure rate against a matched baseline or solve incorrect refusal behavior. Keep current workflows and avoid adding Tryhard/Ralph solely on this evidence. A representative long-session failure remains the missing comparison; do not increase sample counts merely to manufacture confidence.

## Limitations and open questions

No matched no-Goal baseline, no long-history reproduction and only one corrected trial. CLI and installed plugin versions differ from the November 30 experiments. Model-reported completion must be checked against output, and observed Goal continuation does not establish correctness or reliability. The protocol's reported effort does not independently measure backend effort application.
