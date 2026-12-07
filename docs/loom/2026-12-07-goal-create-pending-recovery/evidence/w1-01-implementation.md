# W1-01 implementation evidence

## Scope and defect sweep

Read the confirmed intent and W1-01 plan, installed implementer contract,
engineering-quality public entry and all four baseline dependencies.
Read every file in `loom-workflow/skills/goal-create/` and all existing
goal-create test modules before editing. Scoped git-memory recall returned
no matching commit memory; PR recall was unavailable (unauthenticated CLI).

Search: `rg -n 'pending|non-success|fail|成功しなかった|未成功|ProposeGoal'
loom-workflow/skills/goal-create loom-workflow/tests/goal-create/test_skill_md.py`.

The same defect appeared in four places: SKILL.md's Claude non-success
fallback and the English, Japanese and Traditional Chinese README summaries.
All four now separate pending content confirmation from definitive failure.
The two references define input and goal shape; neither routes pending
activation into recovery. The script validates prompt structure only.
The touched test module previously checked activation gate presence, with
no pending exclusion assertion. Other failure wording concerns Codex,
lint failures, or goal completion, and needs no change for this defect.

## Test-first and mutation observations

Command prefix: `/Users/kouko/.conda/envs/dbt-redshift/bin/python3 -m pytest`.

- Added one affirmative prose guard, expected condition from intent
  Acceptance 1, using the existing `prose_pin.affirms` helper and its required
  affirmative/negated synthetic examples. Net test lines: +13.
- RED, before production edits: `loom-workflow/tests/goal-create -q`
  exited 1: 1 failed, 21 passed in 0.24s. Only the new pending guard failed.
- GREEN after edits: same command exited 0: 22 passed in 0.17s.
- Landed negation mutant: applied `Keep` -> `Do not Keep` to the runtime
  exclusion sentence. `git diff` displayed the changed runtime sentence.
  `loom-workflow/tests/goal-create/test_skill_md.py -q` exited 1:
  1 failed, 5 passed in 0.16s; the pending guard rejected the negation.
- Landed old-contract mutant: removed the two new pending lines and restored
  `returns a non-success result` using successful apply_patch anchors.
  The runtime file became identical to its committed pre-fix source (empty
  git diff), distinct from the previously passing fixed source.
  Same module command exited 1: 1 failed, 5 passed in 0.17s.
- Restored fixed source: complete focused command exited 0:
  22 passed in 0.17s. `git diff --check` exited 0.

## Self-review and limits

Compared changed paragraphs with the base. No sentence or obligation was
lost: the complete manual condition and replacement reminder remain;
faithful proposal overflow still falls back manually. The only narrowed
condition is Claude's broad non-success wording. Pending reports remain
inactive, success remains host-confirmed, Codex recovery remains separate.
All names, numbers, links and reference paths are unchanged. Checked the
polarity of replacement authorization, exact-Outcome confirmation, native-only
execution and session boundaries; none reversed or disappeared.

This is a bounded prose contract check, not evidence of model behavior or
native backend behavior. Independent dogfood and acceptance remain with the
orchestrator. No real Goal calls, installed-cache writes, external model
execution, version bump or package suite were performed in W1-01.
