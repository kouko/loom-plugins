# Antigravity

The review root is only the CLI's starting directory for filesystem access.
Outside-root reads remain possible. Execution requests plan mode with the
terminal sandbox. For each probe and review, the script also attaches the
absolute review root with `--add-dir`. Setting the process working directory
alone does not attach that workspace in print mode.

Antigravity is a multi-provider CLI, so its CLI name does not establish
vendor independence. Candidates come from `agy models`.

For Antigravity, the model's provider family may be unknown until the
consented `agy models` result arrives. A bounded record may replace `family`
with `"allowed_families": ["anthropic", "google"]`, using only normalized
`anthropic`, `openai`, and `google` names. The owning review flow excludes the
incumbent's provider family when recording this set. After discovery, select
one listed model as described below and pass its concrete family with
`--family`. The executor rejects an empty set, an unknown family, or a
selected family outside the recorded set before starting the probe.

By default, choose among these Gemini series by review risk:

- High risk, such as security, data migration or hard-to-reverse decisions: Carbon.
- Ordinary: Neon.
- Small and low risk: Helium.

Take the exact name from the current `agy models` list. Its effort suffix must equal
`--effort` and stay within the authorized efforts. A listed model the user
explicitly named wins over this default. If no listed model matches, report
that instead of guessing.

Antigravity must list the selected slug and accept both flags, yielding
`accepted-explicit-settings`. It does not independently reveal effective
model or effort.
