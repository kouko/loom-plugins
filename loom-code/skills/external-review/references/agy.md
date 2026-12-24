# Antigravity

The review root is only the CLI's starting directory for filesystem access.
Outside-root reads remain possible. Execution requests plan mode with the
terminal sandbox. For each probe and review, the script also attaches the
absolute review root with `--add-dir`. Setting the process working directory
alone does not attach that workspace in print mode.

Antigravity is a multi-provider CLI, so its CLI name does not establish
vendor independence. Candidates come from `agy models`.

The model's provider family may be unknown until that list arrives; say so when
telling the user. Only `anthropic`, `openai` and `google` are eligible, minus
the incumbent's provider family. Select one listed model as described below and
pass its family with `--family`.

Use a listed model the user explicitly named if its family is eligible.
Otherwise, when `google` is eligible, choose the Gemini series by review risk:

- High risk, such as security, data migration or hard-to-reverse decisions: Carbon.
- Ordinary: Neon.
- Small and low risk: Helium.

When `google` is not eligible, choose a listed model from an eligible family.

Take the exact name from the current `agy models` list. When a name ends in an effort,
that effort must equal `--effort`. If no listed model fits, report that instead of guessing.

Antigravity must list the selected slug and accept both flags, yielding
`accepted-explicit-settings`. It does not independently reveal effective
model or effort.
