# closing-review

[Loom](https://github.com/kouko/loom-plugins/blob/main/README.md) / [loom-code](../../README.md) / closing-review

Independently review completed work and generate evidence tied to the content that was checked.

## When to use

Use this after Build finishes its required checks, or when functional changes have made earlier review evidence stale. The review uses the whole branch change, not just the last fix.

## What you get

Reviewer findings, an independent acceptance test report when needed, and generated `docs/loom/<change-id>/attestation.json` when the retained verification steps pass. The attestation records which content and evidence were reviewed.

## How to use

Install the plugin as described in its [README](../../README.md), then ask
your coding agent to use the skill. For example:

```text
Use loom-code:closing-review for the completed change 2026-11-03-export-history.
Re-run closing review after the functional fixes changed the reviewed content.
```

## Boundaries

- Review depth comes from the checker; acceptance testing is required when an acceptance condition cannot be settled mechanically, and when a request to finish the change through its merge still needs its report.
- Functional fixes return to Build. Review proceeds within a bounded episode and stops with a non-convergence report when that limit is reached.
- During finalization the checker reuses Build's passing package suite run when content is unchanged, re-runs it otherwise, and re-executes the adversarial programs. Agents never hand-edit the attestation.
- An authorized skip of required verification is disclosed as verification absent; it is not reported as a passing review.
- A clear request naming an outside reviewer continues in the same active turn after disclosure, through execution and verdict validation. A host refusal is reported as incomplete and is never bypassed.
- User authorization does not grant host execution approval; any required host request carries the original request, target, receiving vendor and minimized packet scope. Requiring a second user answer fails uninterrupted execution.

## Related skills

- [loom-code:build](../build/README.md)
- [loom-code:external-review](../external-review/README.md)
- [loom-code:ship](../ship/README.md)

Runtime instructions: [SKILL.md](SKILL.md).
