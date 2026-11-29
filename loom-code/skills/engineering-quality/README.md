# Engineering quality

[Loom](https://github.com/kouko/loom-plugins/blob/main/README.md) / [loom-code](../../README.md) / engineering-quality

One source of engineering quality standards for planning, implementation,
independent review and adversarial checks, also available for a standalone
read-only assessment of an existing project.

## How to use

Ask your coding agent to use the skill. For example:

```text
Use loom-code:engineering-quality to assess the maintainability of this module.
```

An assessment reports evidence-backed candidate problems, smaller alternatives
and test ideas, with code, history, test evidence and limitations. It does not
modify the project or substitute for formal closing review or acceptance testing.

Callers in the development flow consult this skill by name for their applicable
topics: engineering baseline (`baseline`), test quality (`tests`), code design
(`code-design`) and documentation (`docs`). Consultations supply standards to
the current task without starting a project assessment. Each caller reads its
own standards; planning, implementation and independent review remain separate.
Missing standards are reported as incomplete, not as a successful retrieval.

Runtime instructions: [SKILL.md](SKILL.md).
