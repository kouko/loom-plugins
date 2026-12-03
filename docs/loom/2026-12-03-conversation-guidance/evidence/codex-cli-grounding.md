# Local Codex CLI surface grounding

Observed on 2026-12-03 with `codex-cli 0.173.0`. These are local executable
help observations, not claims about other CLI releases or backend behavior.

## Replay command

Source: `codex exec --help`, captured before branch-end review.

```text
Usage: codex exec [OPTIONS] [PROMPT]
-c, --config <key=value>
    Override a configuration value ... The value portion is parsed as TOML.
-m, --model <MODEL>
-s, --sandbox <SANDBOX_MODE>
    [possible values: read-only, workspace-write, danger-full-access]
-C, --cd <DIR>
--skip-git-repo-check
--ephemeral
--ignore-user-config
--ignore-rules
--json
-o, --output-last-message <FILE>
```

The prompt argument `-` reads stdin. The harness requests the OpenAI provider,
`gpt-6.1-sol` and `low` effort via these model/config arguments. The requested
settings do not establish the backend's actual effort. Tool-disabling settings
are supplemented by observed event checks; the settings alone are not proof
that a tool cannot run.

## Registered entry

Sources: `codex plugin marketplace add --help` and `codex plugin add --help`.
The former accepts a local marketplace path; the latter accepts a plugin
specifier. The isolated installation actually accepted a local marketplace
and `loom-workflow@loom`; acceptance evidence records the installed candidate.

The independent tester's initial command combined `--sandbox read-only` with
`--approve-for-me`. Eight local parser rejections returned exit 2 and empty
event streams before generation. Removing that incompatible option repairs
the test invocation; it does not alter the candidate or bypass hook trust.
Those rejected invocations remain recorded separately from model attempts.
