## 5. Finalize

Write reviewer output and the adversarial command declarations from Build's
hand-off to a temporary JSON input outside the repository. The planned input is
the same file before any verdict exists.

```json
{
  "verdicts": [
    {"reviewer":"<id>","vendor":"<vendor>","model":"<model>",
     "lens":"<lens>","verdict":"<verdict>",
     "reviewed_sha":"<sha>","review_target_sha":"<sha>",
     "dimension_scores":{"<dimension>":"<score>"},
     "findings":[]}
  ],
  "findings": [],
  "adversarial": [
    {"command":"python3 -m pytest <path>","artifact":"<path>"}
  ]
}
```

`reviewer`, `vendor` and `model` say who reviewed. On Claude Code, put the agent id
that the host returned for each reviewer in `reviewer`, beside its name, such as
`code-reviewer (a1b2c3)`: two reviews with the same content are told apart by it.
The planned input holds the name alone. Use this same value for that reviewer in
`unfixed` and `confirmation`. Copy every other field from
that reviewer's original output, whose format `../../../agents/reviewer.md`
defines; never fill one in yourself. A selected outside reviewer's row also
carries what [`external-dispatch.md`](external-dispatch.md) adds.

When Build's hand-off records a no-program outcome, the
`adversarial` list holds it and its reason, with nothing beside it:

```json
  "adversarial": [
    {"no_program":"<what was found and why no case was kept>"}
  ]
```

The top-level `findings` input carries every unresolved adversarial finding that
Build's hand-off lists; `finalize-review` records these without judging them, so
any fatal or important one must already be fixed in Build.

For the final input, first complete the committed report as the end of §3's
procedure says. For each reviewer whose important finding stays unfixed, add the
top-level `"unfixed": {"<reviewer>": "<reason>"}`, the reason copied word for
word from that report.

Copy each returned `probe_confirmations` entry into that probe's `adversarial` item as
`"confirmation": {"reviewer": "<id>", "reviewed_sha": "<sha>", "quote": "<lines>"}`.
Preserve its optional `source_to_test` or `native_run` mapping unchanged; obtain it from the
reviewer, never invent it.

Then run:

```text
"<loom-code>/scripts/loom-python" --repair finalize-review <change-id> --input <temporary-json>
```

When the required reviewer verdicts and probe evidence are available and §4
permits finalization, run `finalize-review` in this turn. A progress update
alone does not complete this step.

`finalize-review` reads which model ran each review from this session's logs,
whatever `vendor` and `model` say. When a report is committed, it refuses until
that report carries exactly the `Reviewer model:` lines it prints, and `open-pr`
checks the report again. Copy these model
lines unchanged to the place the [report template](acceptance-test-report.md)
gives, remove any others, commit the report and run it again.
In the same edit, when any line says something other than "confirmed Claude",
write the template's extra-review sentence above the lines, in the user's
language; when every line says it, remove that sentence.
A commit of only the report keeps every verdict and its `review_target_sha`
valid. A line that does not say "confirmed Claude" is only a label: it changes no
reviewer count, starts no review and is never a reason to ask the user.
When the user then asks for the extra review, dispatch one fresh reviewer on the
same functional content, add its verdict to the input and rerun `finalize-review`.
This uses no review round.

The checker reuses Build's passing `package-tests` run when functional content
and the suite command are unchanged,
runs the package suite again when functional content or the command changed, and runs each `adversarial` item once.
Only after all executions and verdicts pass does it atomically generate the
attestation bound to the functional-content digest. When `finalize-review`
generates a valid attestation, commit the generated file with any remaining
publication metadata in this turn; publication validates that single
attestation directly. Once a valid attestation is committed, call
`loom-code:ship` in this turn unless a stated stop condition applies. A
progress report alone does not complete the hand-off.
