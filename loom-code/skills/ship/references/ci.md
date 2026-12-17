## 4. Observe CI

For a standalone CI lookup on the selected branch, use the read-only `delivery`
procedure in the entry with `--goal published` once. Report the required-check
state for the matching Ready PR and HEAD, or report CI as unconfirmed if
that evidence is unavailable or unstable. Stop there. Observation alone never
authorizes opening a PR, retrying, repairing or merging.

## During PR opening

Limit continuous polling to the active PR-opening process.
The PR-opening command reports the PR URL, inspects required CI immediately,
and checks again every 10 seconds while any required check remains pending.
It stops when all required checks pass, a required check fails or is cancelled,
or GitHub reports that user action is required. Optional checks do not keep the
command alive. Unchanged pending snapshots produce no per-poll repetition;
stderr emits a flushed elapsed-wait notice at the first polling opportunity
after each 60-second interval of unchanged waiting.

If checks remain pending after 360 polling intervals (60 minutes), stop and
report that a reliable terminal result could not be obtained. Treat an empty
required-check snapshot, including GitHub CLI's explicit no-checks response,
as registration delay. Check every 10 seconds for up to 60 seconds; if checks
are still absent on the final observation, report that no required checks are
registered and finish successfully. For other observation errors, follow the
applicable recovery procedure before stopping; errors without a justified recovery
remain blockers.

Do not create a scheduler, daemon, persistent polling record, or restart
recovery mechanism.
Stopping the task or Desktop app stops observation.

CI is the external trust boundary. When required CI fails, the same active task
identifies the failed required checks and each available failure log; the
PR-opening command's failure does not end the task. Missing required
diagnostics or permission, a safely unattributed failure, a persistent external
failure established from available evidence, or a required change to
requirements, visible behaviour, or guarantees is reported as a concrete
blocker. An unattributed failure must not be rerun automatically.

Keep a functional or test repair in the original change. When an existing test
already exposes the root cause, use it; otherwise add the smallest permanent
regression case. Run it to observe RED. Before assigning or making the fix,
follow `loom-code:build` for defect search and recording. Apply the minimum
fix under Build's test-first discipline, covering every instance of the
defect's class the search finds, including the flagged one. Rerun the test
to observe GREEN. Every committed-file change, including code, tests, and
version files, invalidates the attestation
and resumes the same bounded Review episode at its next functional digest
without resetting the episode or adding another retry budget, then returns to
Ship. A PR title, body, or other PR data not committed to the
repository may be fixed in place and reuse the matching attestation.
