---
name: classify-evaluation-runners-before-storing-evidence
description: Classify executable evaluation tools by ownership before storing evidence; a live experiment runner and an earned adversarial probe have different maintenance and execution lifecycles.
type: gotcha
sources:
  - resource: docs/loom/2026-12-03-conversation-guidance/plan.md
  - resource: loom-code/tests/test_adversarial_change_store_programs.py
  - resource: loom-code/scripts/loom_checker/probes.py
---

## Trigger

Writing a local, provider-backed behavior experiment for a skill.

## Correct path

Keep the CLI-dependent runner in the owning plugin's `tests/local/` and
its prose protocol and aggregate results in the change's evidence directory.
Check the repository's actual collector and probe classification before
choosing a path.

## Why

The change-store checks classify every committed executable there as a
probe program. Moving a live replay runner into `evidence/probes/` clears
the placement check but then imposes the adversarial concern and lifecycle
rules on a tool that was never an adversary's regression program. Adding an
artificial concern does not repair that ownership mistake.

## Limits

An actual earned adversarial probe still follows its designated store and
graduation rules. Production utilities follow their own module boundary;
`tests/local/` is for local test execution, not a general escape from checks.
