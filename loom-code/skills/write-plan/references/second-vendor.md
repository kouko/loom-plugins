# Second-vendor modes

Read the `second-vendor:` line of `docs/loom/KICKOFF-DEFAULTS.md`. If absent,
add it without asking:
`- second-vendor: suggest — default non-blocking visibility (<date>)`; for a
missing file, copy `KICKOFF-DEFAULTS.md` from
`${CLAUDE_PLUGIN_ROOT}/contract/templates/` and replace its example selection,
leaving one line for this key. `${CLAUDE_PLUGIN_ROOT}` is the plugin root on
Claude Code; on any other host, three levels above this file's directory.

Read this file, then only the configured setting's file, both in full before
probing or invoking the policy:

- `suggest`, after both Step 5 checks pass: [suggest](second-vendor-suggest.md)
- `ask`, with this file: [ask](second-vendor-ask.md)
- a fixed CLI, with this file: [fixed](second-vendor-fixed.md)

Among decision points, include only an unanswered `ask` choice that meets its
file's conditions; a fixed CLI and `suggest` never add a selection question.
Keep review authorization out of the intent except for a skipped plan's
[selection record](second-vendor-record.md).

## Second vendor

Antigravity CLI has no verified second-vendor runner yet, so an agy host
probes no vendor: `suggest` and a declined `ask` continue without a second
vendor. A fixed CLI or an accepted `ask` answer cannot run on Antigravity CLI,
so Closing Review follows the existing review failure behavior: it reports the
blocker and never silently drops the second vendor.

## Availability probe

A review is independent only when the **selected model's provider family** —
`claude` (Anthropic), `codex` (OpenAI) or `gemini` (Google) — differs from the
current model's. Exclude same-family candidates under any executable. Never
infer a family from a CLI's name or presence: `agy` runs models from several.

Without the user's choice, run no network-backed model discovery, model probe or
outside review. Locally probe only the other-vendor CLIs among `claude`, `codex`
and `agy`. One is present only when `command -v <cli>` prints anything **and**
`<cli> --version` exits 0. Do not parse the output: in zsh it may be an alias or
function body. Never use `which`: it reports aliases and stale hashes. Do not
install or authenticate CLIs.

## Policy invocation

Pass one JSON object on stdin with exactly these keys:

- `contract_version`: integer 1
- `configured_mode`
- `host_vendor`: the current **model** family, on Antigravity CLI too
- `usable_vendors`: `{executor, model, vendor}` per candidate with already
  authorized model evidence, its model identifier's family checked; an installed
  `agy` without it may be `{executor: "agy"}`
- `risk_evidence`: grounded `{signal, anchors}` items
- `response`: `pending` | `decline` | `accept`
- `response_vendor`: only with `accept`
- `review_started`: whether Closing Review has started
- `fixed_vendor`: only in fixed mode

```
"${CLAUDE_PLUGIN_ROOT}/scripts/loom-python" --repair --script second_vendor_policy.py
```

The JSON result is the decision: render its `notice_kind`, `notice_vendor`,
`notice_executor`/`notice_model` (the actual candidate) and
`recommendation_reasons`. Never reclassify risk or add a reason.
