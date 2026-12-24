# Gap record

Two agents measured the gaps at 68f4dcdb3. Each rule was broken in a disposable
clone and the related tests were run. A gap exists when they stay green.
No gap was serious, so no protection was added.

| # | Gap as recorded | Exists | How it was checked | What happens when it breaks | Decision |
|---|---|---|---|---|---|
| 1 | The validator's `directkeys` check is unprotected | Yes, for the best match | `_evidence_failure` in `loom_checker/attestation.py`: the refusal of an `evidence` field on a direct run was replaced by a pass; 327 tests stayed green | An attestation edited by hand can carry a stray field. The command, digest, result and reviewer checks still apply. `finalize-review` never writes the field for a direct run | Left open: small |
| 2 | Deleting tests must keep the adversarial step | Yes | `is_narrow_delta` in `loom_checker/reviewers.py` no longer passed on `deleted`; the same 327 tests stayed green | Deleting only non-program files under `tests/` (data, Markdown) would skip the spec, plan, acceptance-test and adversarial steps. Deleted test programs are still caught, two reviewers are still required and the package tests still run | Left open: small |
| 3 | Negation and code-block rules of `check_contract_citations.py` | Yes | Each rule removed; 51 tests stayed green | Text that denies a path for other hosts, or gives it only in a code block, passes | Two test inputs repaired: they named no location, so another rule rejected them first |
| 4 | The version test looks for 3.7.2 only | Yes | A stale version was placed in several files | The search finds no current drift. Other tests catch it in the manifests and READMEs; nothing catches a stale number in the prose of a skill | Test deleted; the prose case is left open: small |
| 5 | The charter test passes when the command crashes | No | The renderer was made to crash on non-ASCII text; 11 of 19 tests failed | Nothing: #260 had already removed that test | None needed |
| 6 | The indented-diagram test passes when indented blocks are ignored | Yes | The validator was made to ignore indented fences; 85 tests stayed green | A broken indented diagram beside a valid one is skipped by a tool that only tests use | Test input repaired: a valid second diagram keeps "no diagram found" from satisfying it |
| 7 | The reply reminder's output is compared with commit 80dbc465 | Partly | Several output changes were tried with and without the test | Three changes were caught by this test alone, all small: another order of JSON keys; an unknown extra key inside `hookSpecificOutput`; the full card instead of the short one when the hook's input cannot be parsed and the other diagram plugin is active. How Claude Code treats an extra key was not tested. The test is skipped when the commit is absent | Test and its helpers deleted |
| 8 | The named-pipe publish test has no time limit | Yes | `is_file()` was changed to `exists()` in `command_handlers/publish.py`; the run hung | The run stalls instead of naming the failing test | 60-second limit added |
| 9 | "One-way doors are asked at decision point 1 when no spec will be written" is unprotected | Partly | The clause was removed from each place | The instructions agents follow (`confirm-intent.md`, `capture-intent/SKILL.md`) are protected. The summaries in `manifest.yaml`, `AGENTS.md` and `hooks/session-start`, and two supporting references, are not | Left open: small |

## Repairs checked with the rule broken

| Broken rule | Before the repair | After the repair |
|---|---|---|
| Negation rule removed | all pass | `test_pluginrootlint_negated_marker_flags` fails |
| Code-block rule removed | all pass | `test_pluginrootlint_marker_only_in_code_fence_flags` fails |
| Indented fences ignored | all pass | `test_validate_mermaid_indented_bad_fence_fails` fails |
| Named pipe accepted as a file | the run hangs | `test_probe_publish_refuses_a_body_that_is_not_a_regular_file` fails after 60 seconds |

With the rules intact, all repaired tests pass.

## Limits

- The record first said that only the key order was caught by the deleted
  comparison alone. The adversarial check found the other two changes; row 7
  and the plan were corrected. A truncated card, a wrong event name and a
  short card that is never chosen are still caught by other tests.
- The repaired negation and code-block cases use one negation word and one
  fence style. Removing only the other words, or the `~~~` style, stays green.
- No text in the repository or its history contains `directkeys`. The check
  measured for gap 1 is the only one found that fits the description.
- Test lines against main, from `git diff --numstat`: `loom-code` +4/-16,
  `loom-workflow` +3/-37, 46 fewer in total. No test file was added.
- The indented-diagram test is skipped where the Mermaid package is not
  installed. It was run here in clones that have it.
