# Handle a refusal

While the functional content, committed programs included, is unchanged, a
refusal whose only causes are among these two needs no Build round and no new
review round:

- **The reviewer confirmation:** it is missing; it is malformed; its reviewer
  gave no verdict this round; its `reviewed_sha` lacks HEAD's functional content;
  or its quote does not match its own run of the probe. In each case, obtain a
  fresh confirmation from the round's reviewers and re-run `finalize-review`.
- **The command typed in the adversarial input:** its form is not accepted, or it
  could not start because of a typing mistake. Correct it to the command in
  Build's hand-off or, if that is itself wrong, to the form the probe-evidence
  rules of the `loom-code:build` skill give, and re-run `finalize-review`. It must
  run the same committed program, not a narrower or different one. If it needs a
  reviewer confirmation, obtain a fresh one.

When `finalize-review` fails for any other cause, such as a program that ran and
failed or a package-suite failure, return the fix to Build, which repeats its
end-of-Build mechanical checks, and the fixed content, a new functional-content
digest, must pass the next review round (§4) before `finalize-review` runs
again. No technical design re-look precedes that round unless the episode is
stuck. Earlier verdicts are never reused for the fixed content. When no round
remains, the fix would need a fourth distinct digest, which §4 forbids, so it
ends the episode as `NON_CONVERGENT`.
