Apply this guidance to `github-rules`, `open-pr` (including CI checks), `land`,
and `delivery` throughout Ship, before treating a connection failure as terminal
or rules as unconfirmed. A generic connection error alone proves neither DNS
failure nor invalid credentials. Authentication or repository-permission errors
require their own remedy, not an execution-permission retry. Keep an unexplained
failure unattributed; do not automatically retry it.

When available evidence identifies known sandbox network restrictions as the
cause, policy permits recovery, and the operation already has the required
authorization applicable to that operation (PR-opening or merge consent only
when that operation requires it), retry the same authorized Loom command once
through the host's permitted execution or approval mechanism. On Codex this can
be the shell tool's supported permission request; use the current host's actual
capability rather than assuming that mechanism exists everywhere. Request only
the execution permission needed for that command; retain all Loom checks and
human decision boundaries. This guidance grants no permissions or authorization.

Explicit platform denial, an unavailable permission mechanism, or a failed retry
ends recovery. Preserve the original and retry outputs, report the blocker and
unfinished or unconfirmed state, and stop automatic retries. Inspect partial
PR-opening state through the canonical Loom route before any further mutation:
use the read-only `delivery` observation in Ship's Handoff while the branch exists.
After a confirmed merge, follow Ship's applicable recovery procedure before
further mutation, without replaying `--accepted-by`. Never substitute raw Git push or GitHub CLI
PR-opening/merge commands, alter credentials, or bypass a denial. A successful
retry is evidence only for the result it actually reports.

