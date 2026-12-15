## 5. Finalize

Write reviewer output and the adversarial command declarations from Build's
hand-off to a temporary JSON input outside the repository:

```json
{
  "verdicts": [
    {"reviewer":"<id>","vendor":"<vendor>","model":"<model>","lens":"code","verdict":"PASS","findings":[]}
  ],
  "findings": [],
  "adversarial": [
    {"command":"python3 -m pytest <path>","artifact":"<path>"}
  ]
}
```

When Build's hand-off records that the adversary committed no program, the
`adversarial` list holds the no-program outcome and its reason, with no program beside it:

```json
  "adversarial": [
    {"no_program":"<why no program was worth committing>"}
  ]
```

`finalize-review` refuses a reason that is blank, is not on one line, has
surrounding whitespace or contains an HTML comment, and a no-program record
beside any program.

The `findings` input carries every unresolved adversarial finding that Build's
hand-off lists.

Copy each returned `probe_confirmations` entry into that probe's `adversarial` item as
`"confirmation": {"reviewer": "<id>", "reviewed_sha": "<sha>", "quote": "<lines>"}`.
Preserve its optional `source_to_test` or `native_run` mapping unchanged; obtain it from the
reviewer, never invent it. The text route requires `source_to_test` for reused Swift
outside the change's store, and uses other confirmations for unlisted runners
or unreadable results.


For a selected outside reviewer, copy its `dimension_scores` and `notes` into
the attributed verdict as well as the fields shown above; finalization compares
them with the raw YAML.
When native confirmations are present, also copy its complete
`probe_confirmations` list into the attributed verdict unchanged; the receipt
rejects native confirmation substitution or omission against raw YAML.

Then run:

```text
"<loom-code>/scripts/loom-python" --repair finalize-review <change-id> --input <temporary-json>
```

When the required reviewer verdicts and probe evidence are available and §4
permits finalization, run `finalize-review` in this turn. A progress update
alone does not complete this step.

The checker reuses Build's passing `package-tests` run when functional content
and the suite command are unchanged,
runs the package suite again when functional content or the command changed, and runs each adversarial program once;
native-xcresult declarations instead ingest already completed results.
Only after all executions and verdicts pass does it atomically generate the
attestation bound to the functional-content digest. When `finalize-review`
generates a valid attestation, commit the generated file with any remaining
publication metadata in this turn; publication validates that single
attestation directly. Once a valid attestation is committed, call
`loom-code:ship` in this turn unless a stated stop condition applies. A
progress report alone does not complete the hand-off.

When a step that `finalize-review` needs (reviewers, adversarial, package-tests)
was skipped by the user's plain-words instruction, skip `finalize-review` and leave the change unattested: tell the
user in one line that the PR will show `verification absent`, and hand the
change to Ship.
