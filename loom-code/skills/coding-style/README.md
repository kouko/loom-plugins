# Cross-language coding style and comment doctrine

[Loom](https://github.com/kouko/loom-plugins/blob/main/README.md) / [loom-code](../../README.md) / coding-style

Cross-language comment and interface documentation standards for Python,
TypeScript, Shell and Swift — including temporary and throwaway code. SQL
rules reserved for dbt integration are marked `待 dbt 整合後補足` and are
not enforced here.

## How to use

Ask your coding agent to use the skill. For example:

```text
Use loom-code:coding-style to review the comments in this module.
```

The skill mandates doc comments on public interface items, function-internal
comments that explain only *why* or non-obvious intent, inline comments at
important flow nodes, and forbids change-narration comments and comments that
restate what code does. Formatting is delegated to each language's existing
formatter (Black, Prettier, shfmt, swift-format); this skill restates no
indentation rules.

Temporary or throwaway code follows the same doctrine.

Runtime instructions: [SKILL.md](SKILL.md).

## Language references

| Language | Docstring / comment convention | Formatter |
|---|---|---|
| [Python](references/python.md) | module/class/function docstrings, inline `*why*` comments | Black |
| [TypeScript](references/typescript.md) | TSDoc/JSDoc on exports, inline `*why*` comments | Prettier |
| [Shell](references/shell.md) | function doc comments, inline `#` comments | shfmt |
| [Swift](references/swift.md) | `///` doc comments, inline `//` comments | swift-format |

Each reference restates no formatting rules; the formatter named above owns
layout.

## Boundaries

coding-style owns comment style and interface documentation. engineering-quality
(loom-code:engineering-quality) owns naming, abstraction and the Rule of
Three. dbt-model-style (loom-workflow) stays separate; any SQL rule mentioned
here is deferred (`待 dbt 整合後補足`) and not enforced.
