# Handle a refusal

When `finalize-review` refuses only over a reviewer confirmation, and the
functional content is unchanged, obtain a fresh confirmation from the round's
reviewers and re-run `finalize-review`; that is not a Build round. A
confirmation-only refusal is one of these five: the confirmation is missing;
it is malformed; its reviewer gave no verdict this round; its `reviewed_sha`
lacks HEAD's functional content; or its quote does not match its own run of
the probe.
When `finalize-review` fails for any other cause than these five,
return the fix to Build, which repeats its
end-of-Build mechanical checks, and the fixed content, a new functional-content
digest, must pass the next review round (§4) before `finalize-review` runs
again. No technical design re-look precedes that round unless the episode is
stuck. Earlier verdicts are never reused for the fixed content. When no round
remains, the fix would need a fourth distinct digest, which §4 forbids, so it
ends the episode as `NON_CONVERGENT`.
