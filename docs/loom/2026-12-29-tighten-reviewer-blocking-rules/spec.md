# Tighten reviewer blocking rules and supply locked test prefix — spec
intent: 2026-12-29-tighten-reviewer-blocking-rules@2bddc854a21b0597817926d2f6dbb69c68703d5b
pre-build-review: not-required — clarifies internal reviewer scoring prose, malformed-response handling, packet test-command prefix, and structural verdict check; no user-facing interface or irreversible data

## Requirements
REQ-1 — Remove opaque-finding and architecture-violation contradictions
  WHEN `loom-code/skills/closing-review/references/lenses.md` handles a finding lacking an anchor or fix, it shall route it to the existing `malformed-response` same-reviewer retry policy (`convergence.md:38-47`) instead of flipping the verdict to `NEEDS_REVISION`; and at the architecture-conformance rule it shall retain `"at least \`important\`"` while removing `", so the round sends it back"`. → Acceptance #1
REQ-2 — Consequence-based severity, root-cause dedup, and initial-diff scope
  WHEN `lenses.md` defines severity and scope, it shall split `fatal` vs `important` executor-instruction defects by consequence (preserving the checker/CI-dependent fact clause), instruct each reviewer to consolidate same-root-cause findings closed by one fix while retaining the highest severity, and limit blocking on initial diff-based reviews to defects introduced, worsened, exposed, or relied upon by the delta or covered by Acceptance (checking `reviewed_sha` before calling a defect pre-existing, while preserving `plan` and fix-round semantics). → Acceptance #2
REQ-3 — Non-nit backing finding for NEEDS_REVISION
  WHEN `loom-code/scripts/loom_checker/reviewers.py` and `loom-code/agents/reviewer.md` validate a review, they shall reject any `NEEDS_REVISION` dimension score that lacks a non-`nit` finding in that dimension and any overall `NEEDS_REVISION` verdict that lacks a non-`nit` finding in `findings`, while continuing to allow `PASS_WITH_NOTES` with no findings. → Acceptance #3
REQ-4 — Locked test prefix in reviewer dispatch packet
  WHEN a repository declares a locked test environment prefix, `loom-code/skills/closing-review/references/reviewer-dispatch.md` shall instruct the orchestrator to include that prefix in the reviewer packet for running changed test files only (never the full suite), note that read-only/sandboxed reviewers unable to execute score `PASS_WITH_NOTES` without downgrading established blockers, and preserve the extraction phrases required by `controlled_role_dogfood.py`. → Acceptance #4

## Design decision
- user-decided: Keep existing `>= 1 fatal` / `>= 2 important` = `NEEDS_REVISION` thresholds and existing `reviewer-count` policy (default 2 with existing exceptions).
- user-decided: Adopt the reshaped minimal end state (including requiring non-`nit` backing findings and scoping `reviewed_sha` base comparison to initial diff-based reviews only).
- user-decided: Split `dispatch_profile.py` `complex`-before-`mechanical` precedence into a separate follow-up change.
- agent-decided: Bump `loom-code` minor (`3.135.0` -> `3.136.0`) per `AGENTS.md` because review station guidance and verdict validation change.

## Alternatives considered
- Loosening `>= 1 fatal` / `>= 2 important` thresholds or reducing reviewer count: declined to preserve defect-prevention guarantees.
- Adding a cross-station `notes -> Ship Follow-ups` handoff pipeline or a checker mandatory-blocker allowlist: declined in complexity critique as speculative new workflow / drifting rule table.
- Bundling `dispatch_profile.py` precedence into this change: deferred to a separate change to keep scope focused on reviewer policy.

## Current state evidence
- Forward: `loom-code/skills/closing-review/references/lenses.md:32-34` states opaque findings flip the verdict to `NEEDS_REVISION`, contradicting `reviewers.py:127-137` which already rejects them as malformed.
- Reverse: `loom-code/skills/closing-review/references/lenses.md:75` states `"at least \`important\`, so the round sends it back"`, contradicting line 29 (one `important` is `PASS_WITH_NOTES`).
- Error: `loom-code/scripts/loom_checker/reviewers.py:138-149` and `loom-code/agents/reviewer.md:93-98` allow `NEEDS_REVISION` scores and verdicts with zero findings.
- Data: `loom-code/skills/closing-review/references/reviewer-dispatch.md:11-16` omits the repository's locked test environment prefix for changed test files.
- Boundary: `loom-code/agents/reviewer.md:49-53` defines `reviewed_sha` as a draft path for the `plan` lens, and lines 125-137 define narrower fix-round scope.

## UI flows
N/A
