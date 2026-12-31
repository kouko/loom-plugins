## 4. Observe CI

For a standalone CI lookup on the selected branch, use the read-only `delivery`
procedure in the entry with `--goal published` once. Report the required-check
state for the matching Ready PR and HEAD, or report CI as unconfirmed if
that evidence is unavailable or unstable. Stop there. Observation alone never
authorizes opening a PR, retrying, repairing or merging.

## During PR opening

Limit continuous polling to the active PR-opening process.
The PR-opening command watches required checks itself; do not run a polling
loop of your own. It ends when all required checks pass, when one fails, is
cancelled or needs user action, or after 60 minutes of pending checks, which
is not a reliable result. "No required checks registered" is a successful
finish. For other observation errors, follow the applicable recovery procedure
before stopping; errors without a justified recovery remain blockers.

Do not create a scheduler, daemon, persistent polling record, or restart
recovery mechanism.
Stopping the task or Desktop app stops observation.

CI is the external trust boundary. When required CI fails, the same active task
identifies the failed required checks and each available failure log; the
PR-opening command's failure does not end the task. Missing required
diagnostics or permission, a safely unattributed failure, a persistent external
failure established from available evidence, or a fix that changes guarantees or
needs the user's answer under the `fixing` standard is reported as a concrete
blocker. An unattributed failure must not be rerun automatically.

Keep a functional or test repair in the original change. When an existing test
already exposes the root cause, use it; otherwise add the smallest permanent
regression case. Run it to observe RED. Before assigning or making the fix,
follow `loom-code:build` for defect search and recording. Apply the minimum
fix under Build's test-first discipline, covering every instance of the
defect's class the search finds, including the flagged one. Rerun the test
to observe GREEN. Every committed-file change, including code, tests, and
version files, except a trunk update whose review closing-review's trunk-sync
procedure keeps, invalidates the attestation
and resumes the same bounded Review episode at its next functional digest
without resetting the episode or adding another retry budget, then returns to
Ship. A PR title, body, or other PR data not committed to the
repository may be fixed in place and reuse the matching attestation.
