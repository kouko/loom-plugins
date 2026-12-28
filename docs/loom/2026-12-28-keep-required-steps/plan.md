# Keep required steps — plan
intent: 2026-12-28-keep-required-steps@d00aea0b4
charter: 1.1

## Current State Evidence
- Forward: `command_handlers/finalize.py::_input_problems` lists every review-input refusal before any program runs; none concerns a missing acceptance report.
- Reverse: `command_handlers/land.py::_acceptance_test_skipped` already recognises both allowed absences, a recorded user skip and a narrow delta.
- Error: `attestation.py::check_attestation_evidence` passes `allow_missing_report=True`; it also re-reads old attestations, so the refusal belongs in finalization only.
- Data: agy writes a `CHECKPOINT` step from `SYSTEM` into `transcript.jsonl` at each compaction; nine were found across real conversations.
- Boundary: `acceptance.md` §3, `integration.md` step 5, `PRINCIPLES.md`, `contract/manifest.yaml` notes and the loom-code READMEs let the agent omit acceptance testing.
- Decision replaced: "absence alone cannot recompute that semantic decision" in `attestation.py`; the user removed that decision, so finalization now recomputes the two allowed absences.
- Decision kept: `goal-create` starts no station and grants no authority; it only names remaining steps in the prompt.

## Task DAG

### Wave 1

**W1-01 Refuse an attestation without a required acceptance report**  acceptance: 1, 2
- Files: loom-code/scripts/loom_checker/reviewers.py, loom-code/scripts/loom_checker/command_handlers/finalize.py (entry: finalize-review), loom-code/scripts/loom_checker/command_handlers/land.py, loom-code/scripts/loom_checker/attestation.py, loom-code/tests/ finalize-review tests and shared fixtures
- Test: A1 positive: missing-report-refused-by-finalize-and-check; negative: committed-report-not-refused. A2 positive: recorded-user-skip-finalizes and narrow-delta-finalizes; negative: malformed-skip-line-refused.
- Risk: agent-decided: move the predicate beside `auto_skipped_steps` for both callers; new rule id `finalize.acceptance`. Existing fixtures gain a report or recorded skip; the case pinning a reportless attestation is replaced, others preserved.

**W1-02 Repeat the flow text after an agy compaction**  acceptance: 4
- Files: loom-code/hooks/agy_adapter.py (entry: pre-invocation), loom-code/tests/test_agy_adapter.py
- Test: A4 positive: each-new-checkpoint-injects-once, second-checkpoint-injects-again; negative: no-checkpoint-stays-silent, same-checkpoint-stays-silent.
- Risk: agent-decided: the existing session marker stores the last handled checkpoint, no second state file. Widens `test_agy_adapter.py`; first-turn cases stay.

**W1-03 Put the remaining Loom steps into a goal**  acceptance: 5, 6
- Files: loom-workflow/skills/goal-create/references/goal-shape.md, loom-workflow/tests/goal-create/test_goal_shape.py
- Test: A5 positive: active-change-goal-lists-remaining-steps-to-authorised-end; boundary: no-merge-consent-ends-at-open-pr. A6 positive: unrelated-goal-has-no-loom-steps; negative: skipped-step-not-listed.
- Risk: agent-decided: rule lives in `goal-shape.md`, which `SKILL.md` already requires reading. Its §2 puts merge outside the run; reconcile that for a user who already authorised merge.

### Wave 2

**W2-01 Remove the agent's choice from the rules**  after: W1-01  acceptance: 3
- Files: PRINCIPLES.md, loom-code/contract/manifest.yaml, closing-review SKILL.md README.md and references/acceptance.md, build references integration.md and adversarial.md, three station-summary.md copies, loom-code README in three languages, README.md, loom-code/tests/
- Test: A3 positive: rules-require-testing-unless-recorded-skip-or-checker-narrow; negative: no-text-permits-agent-omission.
- Risk: agent-decided: `finalize-review --check` tells the station whether a report is required, so no prose restates the narrow conditions. `PRINCIPLES.md` records the user's 2026-12-28 choice in its ratification line.

### Wave 3

**W3-01 Release metadata**  after: W1-01, W1-02, W1-03, W2-01  acceptance: 3
- Files: plugin.json and CHANGELOG.md of loom-code, loom-workflow and loom-design, their README version strings, README.md, version pin tests, derived manifests from `scripts/sync_codex_manifests.py --all`
- Test: A3 positive: release-metadata-is-synchronized; negative: stale-derived-manifest-is-refused.
- Risk: agent-decided: minor bumps, because station guidance and a rule id change: loom-code 3.134.0, loom-workflow 5.48.0, loom-design 2.42.0.

## Simplicity check
- Keep the whole goal rule in `goal-shape.md` and leave `goal-create/SKILL.md` unedited — taken

## Questions asked
① — what — "第 1 項要選 A、B 還是 C？" — answer: "a"
① — consequence — "第 4 項要改成哪一種？A 接受晚一次，B 每次呼叫都附簡短提醒，C 這次不做" — answer: "Ａ"

## Risks
1. user-decided — the agent may never omit acceptance testing on its own; a recorded user skip or the existing narrow rule are the only exceptions.
2. user-decided — merge without another question when every check passes and every Acceptance line works; stop and ask otherwise.
3. user-decided — Acceptance 4 now says second model call at the latest: live agy 1.6.4 called the hook before writing the checkpoint. W1-02 code, tests and retry counts carry over; no review round had started.
4. In-progress changes without a report will be refused at their next finalization; existing attestations stay valid.
5. The new refusal runs after the `finalize.delta` return, because an unreadable delta makes every step look skipped.
6. PR #287 was branched from 77d2ba995 and merged this change's code into main before acceptance and review ended. This branch now adds the remaining text, records and release 3.134.2.
user-decided — second-vendor selection-confirmed: gemini
