# closing-review

[Loom](https://github.com/kouko/loom-plugins/blob/main/README.md) / [loom-code](../../README.md) / closing-review

Independently review completed work and generate evidence tied to the content that was checked.

## When to use

Use this after Build finishes its required checks, or when functional changes or a trunk update have made earlier review evidence stale. After a trunk update that left the change itself as reviewed, it can keep the review and check only the combined content.

## What you get

Reviewer findings, an independent acceptance test report unless the change is exempt, and generated `docs/loom/<change-id>/attestation.json` when the retained verification steps pass. The attestation records which content and evidence were reviewed.

## How to use

Install the plugin as described in its [README](../../README.md), then ask
your coding agent to use the skill. For example:

```text
Use loom-code:closing-review for the completed change 2026-11-03-export-history.
Re-run closing review after the functional fixes changed the reviewed content.
```

## Boundaries

- Review depth comes from the checker; acceptance testing runs on every change unless you ask to skip it or the checker finds the change narrow enough to be exempt.
- Functional fixes return to Build. Review proceeds within a bounded episode and stops with a non-convergence report when that limit is reached.
- Finalization re-executes the adversarial programs, and the package suite when content changed since Build. When a review is kept after a trunk update, the independent agent runs the adversarial programs instead. Agents never hand-edit the attestation.
- An authorized skip of required verification is disclosed as verification absent; it is not reported as a passing review.
- A clear request naming an outside reviewer runs in the same active turn after disclosure. It grants no host execution approval; a host refusal is reported as incomplete and is never bypassed.

## Related skills

- [loom-code:build](../build/README.md)
- [loom-code:external-review](../external-review/README.md)
- [loom-code:ship](../ship/README.md)

Runtime instructions: [SKILL.md](SKILL.md).
