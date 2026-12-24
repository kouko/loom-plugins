# external-review

[Loom](https://github.com/kouko/loom-plugins/blob/main/README.md) / [loom-code](../../README.md) / external-review

Run one review through an outside coding-agent CLI while keeping the caller’s review criteria.

## When to use

Use this when a review owner needs an independently executed review through a supported CLI. For a user-facing request to get another opinion, `second-opinion` handles routing.

## What you get

One structured execution result with the requested executor, explicit model and effort, preflight outcome, review text or failure reason, and the strength of the observed execution evidence.

## How to use

Install the plugin as described in its [README](../../README.md), then ask
your coding agent to use the skill. For example:

```text
Use loom-code:external-review for this packet, executor and review root, keeping the owning review criteria.
```

## Boundaries

- A fixed CLI in the repository setting, a tool you name, or a suggestion you accept authorizes sending. Naming a tool for one artifact covers only that artifact. A suggestion alone sends nothing.
- Before sending, the agent tells you which tool and vendor receive what, the quota or money used, and possible reads outside the review folder, then continues without waiting.
- A host refusal is reported as incomplete and is never bypassed.
- Filesystem limits vary by executor. Startup and caches can write outside the review root.
- A completed process is not an accepted verdict. The owner validates the result. A failed run is retried once with the same tool, model and effort, then reported incomplete. An install, sign-in, wait, or another model or effort needs you first.

## Related skills

- [loom-workflow:second-opinion](https://github.com/kouko/loom-plugins/blob/main/loom-workflow/skills/second-opinion/README.md)
- [loom-code:closing-review](../closing-review/README.md)

Runtime instructions: [SKILL.md](SKILL.md).
