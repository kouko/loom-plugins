# Second-vendor modes

Read the `second-vendor:` line of `docs/loom/KICKOFF-DEFAULTS.md`. When it is
absent, initialize it without a question as
`- second-vendor: suggest — default non-blocking visibility (<date>)`; for a
missing file, copy `KICKOFF-DEFAULTS.md` from
`${CLAUDE_PLUGIN_ROOT}/contract/templates/`, replacing its example selection so
the file has just one line for this key. `${CLAUDE_PLUGIN_ROOT}` is the plugin
root on Claude Code; on any other host, the directory three levels above this
reference's directory.

Read this file, then only the configured setting's file, both in full before
probing or invoking the resolver:

- `suggest`, after both Step 5 checks pass: [suggest](second-vendor-suggest.md)
- `ask`, with this file: [ask](second-vendor-ask.md)
- a fixed CLI, with this file: [fixed](second-vendor-fixed.md)

When listing decision points or composing ①, include only an unanswered `ask`
choice that meets its file's conditions; a fixed choice and `suggest` add no
selection question. Keep review authorization out of intent content except for
a skipped plan's [selection record](second-vendor-record.md), and the user's
verbatim request in the dispatch record.

## Second vendor

Antigravity CLI has no verified second-vendor runner yet, so an agy host
probes no vendor: `suggest` and a declined `ask` continue without a second
vendor. A fixed CLI or an accepted `ask` answer cannot run on Antigravity CLI,
so Closing Review follows the existing review failure behavior: it reports the
blocker and never silently drops the second vendor.

## Availability probe

An independent cross-model review counts only when the **selected model's
provider family** — `claude` (Anthropic), `codex` (OpenAI) or `gemini`
(Google) — differs from the current model's family. Neither a CLI name nor an
installed CLI establishes this: `agy` can run models from several families.

The eligible executors are `claude`, `codex`, and `agy`. Detect one locally
with `command -v <cli>`: **any non-empty output plus a `<cli> --version`
that exits 0 counts as present**, and nothing else does. In zsh the output may
be an alias or a function body; do not try to parse it. Never `which`: it
reports shell aliases and stale hashes. Do not install or authenticate CLIs.

Before recorded consent, do not run network-backed model discovery, a model
probe, or an outside review. If already authorized model evidence is
available, pass each candidate as `{executor, model, vendor}` in
`usable_vendors` after checking the model identifier's family; an installed
`agy` with no approved model evidence may be supplied as `{executor: "agy"}`.
`host_vendor` is the current **model** family, including when the host is
Antigravity CLI. Exclude same-family candidates even when they use a different
executable. If no model family is known, do not guess from CLI branding.

## Policy invocation

Probe only the eligible other-vendor CLIs, then pass one JSON object on stdin with
exactly these keys: `contract_version` (integer 1), `configured_mode`,
`host_vendor`, `usable_vendors`, `risk_evidence` (anchored risk evidence),
`response` (`pending` | `decline` | `accept`), `response_vendor` (only with
`accept`), `review_started` (whether Closing Review has started), and
`fixed_vendor` (only in fixed mode), to:

```
"${CLAUDE_PLUGIN_ROOT}/scripts/loom-python" --repair --script second_vendor_policy.py
```

Treat the JSON result as the decision: render its `notice_kind`,
`notice_vendor`, and `recommendation_reasons`; never reclassify risk or add a
reason it did not return. Its `notice_executor`/`notice_model` or
`effective_executor`/`effective_model` fields identify the actual candidate.
