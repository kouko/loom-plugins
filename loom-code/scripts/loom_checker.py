#!/usr/bin/env python3
"""The loom checker -- the single deterministic layer of the loom flow.

Every rule here RECOMPUTES its fact from the repository (the intent file,
the manifest, the git diff, or the generated attestation). No rule
trusts an agent's claim about itself; concept-model §7 is explicit that
this layer stops missed steps, not a goal-directed agent.

Sub-commands (the CLI contract other stations depend on):

    loom_checker.py --list-rules
    loom_checker.py --help
    loom_checker.py intent <path> [--commit-msg <file>]
    loom_checker.py intents [<change-id>] [--remote <name>] [--metadata]
    loom_checker.py intake <station> <change-id> [--json]
    loom_checker.py push --hook
    loom_checker.py push --install-git-hooks
    loom_checker.py push --remove-git-hooks
    loom_checker.py open-pr --intent <absolute-path> --title <text> --body-file <absolute-path>
    loom_checker.py open-pr --confirm-authorized --title <text> --body-file <absolute-path>
    loom_checker.py delivery [--goal local|published|merged] [--intent <path>] [--json]
    loom_checker.py land --accepted-by <name> [--keep-worktree] [--close-out]
    loom_checker.py land --cleanup <branch>
    loom_checker.py land --sweep [--confirm <token>]
    loom_checker.py sync-trunk
    loom_checker.py github-rules [--print-setup]
    loom_checker.py pr-floor --body-file <f> --base <sha> --head <sha> [--branch <name>]
    loom_checker.py reviewer-count <change-id> [--json]
    loom_checker.py package-tests <change-id>
    loom_checker.py finalize-review <change-id> --input <review-input.json> [--check]
    loom_checker.py finalize-review <change-id> --after-sync (--check | --input <check.json>)
    loom_checker.py standing <path-to-intent>
    loom_checker.py contract --require <major.minor> [--json]
    loom_checker.py charter [--manifest <path>]
    loom_checker.py plan <path-to-plan.md> [--json]

With the launcher, the checker is selected automatically; omit loom_checker.py:
    "<loom-code>/scripts/loom-python" --repair plan "<path-to-plan.md>"
    "<loom-code>/scripts/loom-python" --ready intake <station> <change-id>
Replace <loom-code> with the installed plugin directory and <path-to-plan.md>
with your plan file path.
Plan takes a file path; intake takes a station and a change-id.
Plan, intake, contract and reviewer-count accept an optional final --json selector;
text remains default. Delivery retains its separate JSON interface.
Detailed help: finalize-review --help, package-tests --help, open-pr --help, delivery --help
              plan --help, intake --help, reviewer-count --help
              intent --help, intents --help, push --help, land --help
              sync-trunk --help, github-rules --help, pr-floor --help
              standing --help, contract --help, charter --help
Every listed sub-command supports <command> --help or <command> -h.
Only exact command-plus-help forms are help.
No validation runs for --help or -h alone.

Exit codes depend on the command: 0 may include advisory or unsynced results;
1 means a failed check or incomplete operation; 2 means usage/internal error
or a hook refusal. See each command's help for its completion limits.
The push hook allows on unexpected exceptions; other commands exit 2.

Schemas are not restated here: the required frontmatter fields, sections,
station names, interface-surface defaults and artifact paths are read
from `loom-code/contract/manifest.yaml`, which is the versioned contract
package this checker ships with.
"""
from __future__ import annotations

import io
import sys

from loom_checker.command_handlers.charter import cmd_charter
from loom_checker.command_handlers.contract import cmd_contract
from loom_checker.command_handlers.finalize import cmd_finalize_review
from loom_checker.command_handlers.github_rules import cmd_github_rules
from loom_checker.command_handlers.intake import cmd_intake
from loom_checker.command_handlers.intent import cmd_intent
from loom_checker.command_handlers.intents import cmd_intents
from loom_checker.command_handlers.land import cmd_land
from loom_checker.command_handlers.package_tests import cmd_package_tests
from loom_checker.command_handlers.plan import cmd_plan
from loom_checker.command_handlers.publish import cmd_publish
from loom_checker.command_handlers.publish import cmd_delivery
from loom_checker.command_handlers.pr_floor import cmd_pr_floor
from loom_checker.command_handlers.push import cmd_push
from loom_checker.command_handlers.reviewer_count import cmd_reviewer_count
from loom_checker.command_handlers.standing import cmd_standing
from loom_checker.command_handlers.sync import cmd_sync_trunk
from loom_checker.helpers import UsageError
from loom_checker.preparation_output import new_result, error_result, write_result
from loom_checker.cli_advice import suggested_next, write_suggestion
from loom_checker.rules import list_rules


USAGE = __doc__.split("Sub-commands (the CLI contract other stations depend on):", 1)[1]


PREPARATION_JSON_HELP = """Optional JSON: append --json as the final argument only. Exact --help/-h
remains text; help combined with --json is checked as an ordinary invocation.
Duplicate selectors are usage errors. Earlier --json tokens without a final
selector retain their existing operand meaning; ./--json names a literal file.

JSON stdout is one object plus newline; checker stderr is empty. Fields:
schema_version: 1; command: plan|intake; status: passed|blocked|error;
diagnostics: ordered [{rule_id, message}]; notices: ordered strings;
error: null or {kind: usage|internal, message}. Empty arrays are [], not null.
suggested_next: optional advisory string for blocked/error, null for passed.
Ignore missing, blank or non-string advice; it grants no execution authority.
Text refusal/error results append Suggested next step: on stderr.
Exit 0 means passed, 1 blocked, 2 error. Blocked includes rule diagnostics;
error has empty diagnostics. Notices may precede a blocker or internal error
and never imply success. Status covers only this invocation's checks, not
workflow completion or authority. Do not depend on key order or message prose.
Launcher/startup failures, termination and broken pipes are outside this
in-process result guarantee. Read the actual process result; do not retry
automatically. Advice does not change result classification or exits.
"""


READONLY_JSON_HELP = """Optional JSON: append --json as the final argument only. Exact --help/-h
remains text; mixed help and final --json is a usage error. Duplicate selectors
are usage errors before domain work. Without a final selector, earlier tokens
retain their existing operand meaning.
JSON stdout is one object plus newline; checker stderr is empty. Fields:
schema_version: 1; command: contract|reviewer-count; status: passed|blocked|error;
diagnostics: ordered [{rule_id, message}]; notices: ordered strings;
error: null or {kind: usage|internal, message}; data: the command object above.
suggested_next: advisory string for blocked/error, null for passed. Advice is
optional for consumers; ignore missing, blank or non-string advice. It changes
neither the result nor authorization and must not trigger automatic execution.
Text refusal/error results append Suggested next step: on stderr.
Exit 0 means passed with empty diagnostics and null error; Exit 1 means blocked
with rule diagnostics and null error; Exit 2 means error with empty diagnostics.
Empty arrays are []. Use keys and types, not key order or message prose.
Missing repositories and dirty trees are usage errors. Neither mode writes,
installs runtime, dispatches reviewers, requests authorization or retries.
Correct inputs or repository conditions before deliberately rerunning.
The guarantee begins in the loaded checker: launcher/import failures, unavailable
runtime (--ready exit 86), termination and broken pipes remain outside it.
Inspect process exit and parseability before consuming JSON. Successful text is unchanged
without --json; these observations do not grant authority or prove completion.
"""


COMMAND_HELP = {
    "intent": """intent — check one intent's implemented rules
Usage: intent <path> [--commit-msg <file>]
Supply readable relative-to-working-directory or absolute paths. Repository
context is resolved from the intent; the bundled manifest defines its schema.
--commit-msg supplies design-reasoning evidence; it does not create a commit.
Checks cover schema, map existence, product identifiers, design reasoning and
applicable touched-interface/kind rules. Advisory stdout may precede a blocker;
success may have empty stdout.
Conditional interface recomputation needs a resolvable branch base; run on a
change branch rather than trunk and resolve missing trunk metadata as directed.
Exit 0 means these checks passed, Exit 1 reports
BLOCK diagnostics on stderr, Exit 2 means arguments, files or internal failure.
Reads only; it neither creates nor confirms intent or authorizes delivery.
Correct the reported source artifact or path through its owning workflow and retry.
""",
    "intents": """intents — inspect locally derived intent delivery states
Usage: intents [<change-id>] [--remote <name>] [--metadata]
Run in the repository. The remote defaults to origin and must be a safe literal.
Identifiers contain letters, digits, dots, underscores and hyphens; a selected
ID needs its canonical intent file. --metadata requires one ID.
Without an ID, lists active/indeterminate confirmed intents and may print nothing.
With an ID, reports its state. Tab-separated rows start with ID and state;
named active rows add detail, and indeterminate rows add detail plus refresh
advice. Delivered --metadata rows append available commit/pr/committed_at
key=value fields (pr may be absent; dates are committer, not merge dates).
Other rows may contain only two fields; there is no fixed three-column shape.
Exit 0 is a local-ref observation, not live freshness proof. Indeterminate gives
exit 1 and refresh advice; Exit 2 means invocation or internal error on stderr.
Reads local Git only, never fetches. Refresh the selected remote-default ref
explicitly when needed, then retry; this does not perform delivery.
""",
    "push": """push — provide host-hook feedback or install native branch protection
Usage: push --hook
       push --install-git-hooks
       push --remove-git-hooks
Only --hook reads PreToolUse JSON from stdin; invalid ordinary calls do not.
The shared host hook refuses git commit, merge and push on main/master, and
pushes targeting those branches, with exit 2. It follows recognized cd, git -C,
branch switches and compound commands. A merge exception allows --ff-only
(optionally --no-edit and --no-autostash) with one unambiguous corresponding remote trunk,
for example git merge --ff-only origin/main on main. The configured fetch
mapping must be the standard heads/* to remote/* mapping or the exact matching
trunk mapping; custom mappings, feature sources, tags, revision expressions,
extra sources and other merge options are refused. Unknown Git global context
overrides also refuse the exception. Nonempty branch.<trunk>.mergeoptions are
refused. With merge.autostash enabled and tracked/index changes present, add
--no-autostash; clean or untracked-only work needs no extra flag.
The hook only permits the command; Git
rejects divergence or obstructing local work without a forced update.
For synchronization only, assignments and redirections invalidate the exception.
Only recognized cd may precede synchronization. Run fetch and merge in separate
tool calls so validation sees fetched refs, including newly followed tags.
Other prior commands invalidate the exception; no shell side effects are emulated.
Repository-local loom.protectMain=false retains the explicit opt-out.
This opt-out affects the host hook, not the separate native hooks below.
Malformed/missing payload also exits 2. Push reminders may emit a host
JSON systemMessage on stdout and a diagnostic on stderr; reminder failures and
unexpected top-level hook exceptions allow exit 0. It opens no PR.

Native modes are explicit repository configuration operations. They read and
refuse a core.hooksPath override or unreadable setting without changing it.
Install validates local and live origin default metadata; it may create the
Git hooks directory and writes three owned hooks: pre-commit, pre-merge-commit,
pre-push. The shared Git common directory's hooks affect all worktrees.
Remove deletes only those owned files. Foreign/edited hooks and
symlinked locations are refused; preserve them and arrange hook-owner integration.
Native success prints installed/removed on stdout, exit 0. Caught failures
print loom: diagnostics on stderr, exit 2, without BLOCK. Inspect origin and
repair default metadata as directed before retry. Native hooks protect main,
master and the origin default branch, but are ordinary Git safeguards, not a
security boundary or proof of remote branch protection. Help grants no consent.
Shell wrappers, scripts and aliases remain outside the host parser.
Native hooks do not intercept fast-forward merges or
reset/rebase; Git options that skip hooks can bypass applicable native checks.
""",
    "land": """land — merge an accepted PR or clean up merged changes
Usage: land --accepted-by <name> [--keep-worktree] [--close-out]
       land --cleanup <branch>
       land --sweep [--confirm <token>]
Choose exactly one form; --confirm applies only to sweep, --keep-worktree and
--close-out only to the accepted form. Run in the repository
with trusted git/gh, eligible change branch/PR and live evidence/checks. A real
maintainer acceptance must already exist; the name or help supplies no consent.
The accepted name must match the committed intent originator or automatic
PR-opening authorizer; matching a name does not establish actual consent.
Exactly one open PR against the default branch must match HEAD, and its live
body must satisfy the nine-heading validator. Land polls all registered checks,
including non-required checks, with at most 360 pending 10-second waits; network
calls and other stages add elapsed time. Failed/cancelled/action-required checks
refuse the merge. Absent/stale local verification is disclosed after merge,
not a gate that prevents it; no registered checks is not proof of testing.
--close-out, for a close-out request, also refuses before the PR lookup unless
verification is valid, the spec's UI flows section is empty, one `N/A` line or
numbered flows that each have a recorded status,
and the attestation records at least one Acceptance status, all works, or, with no
report, the acceptance test was skipped by a recorded instruction or the
narrow-change rule. It reads facts committed at HEAD, never the report's Markdown.
In a numbered section, which runs to the end of the spec, every unindented line
is a list item starting with its own `UI-<n>` or a `###` heading without an arrow.
Everything else is indented under the numbered flow it belongs to.
Just before the merge it also refuses when the working intent differs from
HEAD's beyond line endings or is missing; commit the change to it first.
See open-pr --help for the body heading order and content requirements.
The accepted form may squash merge remotely, verify, sync trunk, then delete
the change worktree and local/remote branch. With --keep-worktree the accepted
form keeps the worktree and local/remote branch and prints the later
land --cleanup <branch> command; land deletes neither branch, but a hosting
setting that deletes head branches on merge can still remove the remote one.
The keep form records the keep, so a later sweep shows that change on a kept
line it never removes; land --cleanup <branch> removes a kept change and its
record. If the record cannot be written, land exits 1 after the merge and
prints git config branch.<branch>.loomKept <date> to write it.
Cleanup targets a named merged change. Sweep computes candidates and a confirmation token; even without a
token it fetches/prunes refs. A matching revalidated token enables deletion.
When worktree preservation was requested, pass --keep-worktree to the accepted
form and do not run cleanup.
Exit 0 can follow successful merge/cleanup even when best-effort trunk sync
was skipped or failed and stdout says "trunk not updated". Read the trunk
result; preserve work before independently resolving local trunk conditions.
Named cleanup never syncs trunk. Sweep listing also returns exit 0. Exit 1 reports
refusal or failed stage with BLOCK stderr, Exit 2 reports usage/internal errors.
Removable sweep listings add Suggested next step: on stderr; review the list
and obtain approval before deliberately using its token. Listing is not consent.
Progress/results appear on stdout. Merge can succeed before verification or
cleanup fails: inspect remote merge and preserved work before corrective action;
use cleanup for an already merged change instead of blindly repeating a merge,
except that a change landed with --keep-worktree stays until the maintainer
wants it removed.
Dirty work and divergent local trunk are preserved/refused, not force-discarded.
If cleanup removes the invoking worktree, follow the printed next: cd command
to leave the removed working directory; with --keep-worktree none is printed.
""",
    "sync-trunk": """sync-trunk — bring a clean change branch onto fetched trunk
Usage: sync-trunk
Run on a clean attached change branch, not trunk, with trusted Git and resolvable
trunk metadata. Preserve and commit work before resolving a dirty-tree refusal.
Fetches origin, then may rebase safe unpublished commits or merge trunk. Refuses
preflight conflicts/collisions; abort/rollback is attempted after mutation failure,
not guaranteed. Results appear on stdout; WARN/BLOCK diagnostics on stderr.
Exit 0 includes fetch WARN with no sync, already-current and completed sync.
Fetch WARN advice explicitly retains the unsynced state despite exit 0.
Exit 1 means BLOCK review.sync; Exit 2 means arguments/internal error. Read the
warning before assuming synchronization. Resolve origin/network or conflicts
through normal Build and retry. Changed content needs full tests/probes again,
unless the branch already carries a review record: closing-review's trunk-sync
procedure then says whether that record can be kept. Rebased commit identities
require updating pinned references before review.
""",
    "github-rules": """github-rules — inspect GitHub trunk protection as advisory information
Usage: github-rules [--print-setup]
Run in the repository with origin metadata and authenticated gh read access.
Uses network reads to report present, absent or unconfirmed rules on stdout.
The normal human report keeps Suggested next step: advice on stdout; confirmed
protection needs no filler. --print-setup retains its separate existing output.
It first requires the PR-floor workflow template on trunk; "template not on"
instructions can return before inspecting any rules. Setup text may also appear
without --print-setup when missing rules are found.
Exit 0 includes unavailable/unconfirmed protection; it does not prove protection
or verification. Exit 2 means invalid arguments or unexpected internal failure
on stderr. Restore origin, authentication/network and read access, then rerun.
--print-setup prints a setup command when prerequisites permit, without executing
it. It never changes GitHub rules. Running printed setup is a separate mutation
requiring its own authorization; help grants none.
""",
    "pr-floor": """pr-floor — validate a PR body and disclose verification in CI
Usage: pr-floor --body-file <file> --base <sha> --head <sha> [--branch <name>]
Supply unique paired flags, a readable body file (relative to the working
directory or absolute), required base/head Git evidence and optional branch.
Run in the repository. Emits CI error/notice annotations on stdout. Body
structure failures also report BLOCK ci.pr-floor on stderr, exit 1. Exit 0
means the body passed; recomputed verification may still be stale or absent.
Absent/stale verification adds advisory stderr without changing the body-floor
result, stdout annotations or the existing step-summary write.
Exit 2 means invocation, unreadable file or internal failure. Correct named
headings or Git context; never fabricate stronger verification status.
Can append a verification line to GITHUB_STEP_SUMMARY when set, so it is not
strictly read-only. It runs no PR-controlled commands, tests or reviews and
does not authorize opening a PR or merging.
See open-pr --help for the body heading order and content requirements.
""",
    "standing": """standing — check applicable standing-document policy for one intent
Usage: standing <path-to-intent>
Supply one readable relative-to-working-directory or absolute intent path;
repository context is resolved from that file. Checks existence of PRINCIPLES.md,
DESIGN.md and root ARCHITECTURE.md; reads PRINCIPLES.md content for product
intents and KICKOFF-DEFAULTS.md standing/second-vendor policy records. Principles
and design discovery checks root first, then docs/loom; architecture is root-only.
Warnings on stderr can coexist with passing checks and empty stdout. Exit 0
means implemented policy checks passed, not semantic certification of documents.
An emitted warning without a refusal adds nonblocking Suggested next step:
guidance; existing waivers suppress warnings, never required policy refusals.
Exit 1 reports BLOCK diagnostics for second-vendor/product-principles policy;
Exit 2 means missing file, invalid arguments or internal failure. Correct the
authentic policy/document record through its owning workflow, then rerun.
Read-only; does not ratify documents or perform review.
""",
    "contract": """contract — check compatibility with the bundled contract manifest
Usage: contract --require <major.minor> [--json]
Supply a numeric major.minor requirement. Reads the manifest in effect; a
matching major and sufficiently high minor pass. Exit 0 prints current and
required versions on stdout; Exit 1 reports BLOCK contract.requires on stderr;
Exit 2 means malformed/missing arguments or internal failure. Follow the
diagnostic: an older major requirement needs the consuming plugin's
requires-contract updated to a supported major; update loom-code when a newer
major/minor is required. Do not lower a requirement just to pass. Then retry.
Read-only: this does not check plugin release version, provision
runtime, run station prerequisites or authorize a later operation.
JSON data: {contract_version: string|null, required_version: string|null,
compatible: boolean|null}. Passed/blocked provide the stripped manifest version,
the final supplied requirement (last --require wins), and true/false respectively.
Errors set all data values to null. Existing numeric matching is unchanged.
""",
    "charter": """charter — render and validate artifact charter rows
Usage: charter [--manifest <path>]
Defaults to the contract manifest in effect. An override is a readable YAML
path, relative to the working directory or absolute. Repeated --manifest uses
the last path. No repository mutation occurs.
Prints a Markdown table on stdout in manifest artifact order, including an
empty table for missing/empty artifacts. Exit 0 means implemented row checks
passed; Exit 1 reports BLOCK contract.charter-complete on stderr. A table can
coexist with failure and is not an approval. Exit 2 means file, arguments or
internal failure. Correct the reported manifest charter fields and retry.
""",
    "plan": """plan — check the implemented field caps on one named file
Usage: plan <path-to-plan.md> [--json]
Supply a readable file path, relative to the working directory or absolute;
this command does not resolve a change-id or select a canonical plan.

The check applies field caps only when the file has a charter: frontmatter
key. Charter 1.1 or later also requires a valid Simplicity check record.
A file without that key, including an empty file, may pass. Passing does not
approve the plan, prove its requirements are complete or verify the change.

Text results: exit 0 has no success payload on stdout; the implemented checks on
the named file passed. Exit 1 reports BLOCK plan.field-caps on stderr;
correct the reported field and rerun. Exit 2 means a missing/unreadable file,
invalid invocation or internal failure; correct the path, access or invocation
from the diagnostic. No artifact is rewritten and no later station runs.
Planning guidance: <loom-code>/skills/write-plan/SKILL.md.
""",
    "intake": """intake — check the selected station's current prerequisites
Usage: intake <write-spec|write-plan> <change-id> [--json]
Run inside the selected repository. Supply a change-id, not a file path;
accepted identifiers contain only letters, digits, dots, underscores and
hyphens. Canonical artifacts are resolved through the bundled contract.

Text results: exit 0 means the applicable prerequisites passed for this snapshot;
it does not perform the station, authorize opening a PR or verify the change.
Conditional interface-surfaces (...) information may appear on stdout for
engineering intents or applicable needs-design=yes write-plan intake.
That information is advisory and may precede a later BLOCK; it is not a
success result. Other intake paths have no stdout payload.

Exit 1 reports BLOCK <rule>: <reason> on stderr. Supply or correct authentic
required artifacts through their owning workflow, then rerun. Exit 2 means
invalid station/change-id/arguments or an internal failure; correct the
invocation or repository/environment from the diagnostic. These checks are
read-only and synchronous; no previous pass waives the next check.
Station and prerequisite guidance: <loom-code>/skills/write-plan/SKILL.md.
The intent needs a real confirmed date and active delivery state. A closed or
delivered intent requires a new intent; indeterminate delivery needs refreshed
remote-default evidence. Conditional interface recomputation needs a resolvable
branch base on a change branch rather than trunk.
""",
    "reviewer-count": """reviewer-count — compute the required independent reviewer floor
Usage: reviewer-count <change-id> [--json]
Run inside the selected repository with a clean tree and committed functional
content. Supply one nonblank change-id operand. Preserve work and finish and
commit the change before requesting the floor; do not discard files to pass.

Results: exit 0 prints the integer floor and newline on stdout. Obtain that
many independent reviewers; the number is not a verdict or proof of review,
acceptance, finalization or completed verification. The policy conservatively
requires two when it cannot classify the complete committed delta.
Exit 2 means missing/extra operands, a dirty tree or an internal failure;
use the diagnostic to correct the invocation or repository condition, then
rerun. This read-only command neither dispatches reviewers nor writes evidence.
Review guidance: <loom-code>/skills/closing-review/SKILL.md.
JSON data: {change_id: string|null, reviewer_floor: integer|null}. Passed
provides the unchanged operand and floor; errors set both values to null.
There is no blocked result for this command. Two can also follow ordinary
policy or outside-review selection; it does not prove complete classification.
""",
    "package-tests": """package-tests — run the declared package suite and record a passing run
Usage: package-tests <change-id>
<change-id> identifies the change; it is not a file path. Run inside the
selected repository with a clean tree: commit functional content first.
The checker itself runs the repository's declared package command (the
KICKOFF-DEFAULTS.md package-tests line or the build markers), the same way
finalize-review runs it, with progress on stderr. The run is stopped after the
KICKOFF-DEFAULTS.md test-timeout seconds (default 600).
A pass with HEAD and the working tree unchanged writes one record under the
Git common directory, loom/suite-runs/<content digest>.json, bound to the
functional content and the exact command and sealed with a local key
(loom/suite-run.key, created on first use). A rerun for the same content
replaces it. finalize-review may reuse a record only while the content and
command still match; a self-reported result or an edited record never counts.
Results: exit 0 means the suite passed and the record path is printed on
stdout. Exit 1 reports BLOCK with the reason: no executable package command,
an invalid test-timeout, a failing suite (with its output tail), a time limit or a HEAD or tree that moved during the
run; no record is written. Exit 2 means a dirty tree, missing change-id or
internal failure. Fix the reported cause and rerun; this grants no review,
PR-opening or merge authority.
""",
    "finalize-review": """finalize-review — verify committed content and generate an attestation
Usage: finalize-review <change-id> --input <review-input.json> [--check]
       finalize-review <change-id> --after-sync (--check | --input <check.json>)
<change-id> identifies the change; it is not a file path. --input names a
readable JSON file (relative to the working directory or absolute). Keep this
temporary input outside the repository so the checkout stays clean.

--check validates the input before reviewers are dispatched and reports every
problem found as its own BLOCK line, exit 1. Verdict rows then name planned
reviewers: reviewer, vendor and lens, with any verdict ignored. It applies the
same rules as finalization except those on returned verdicts, and prints a NOTICE
for a command that will need a reviewer confirmation. It runs no package
suite, adversarial program, native acquisition or reviewer and writes no
attestation or record; pytest may collect test names, without running tests,
to see which programs the suite holds and whether a file holds a test. Exit 0
means the input is valid, not that anything passed: it is not review evidence.

--after-sync keeps the committed review of a change after the trunk was merged
into it. With --check it recomputes whether the reviewed content is unchanged:
exit 0 prints the reviewed, trunk and head commits and the paths the trunk
brought in; exit 1 gives every reason as BLOCK finalize.trunk-sync. That form
runs no suite and writes nothing. With --input, the JSON file is one object, the
answer of the independent agent that checked the combined content:
{"agent": "<id>", "vendor": "<vendor>", "model": "<model>",
 "checked_commit": "<commit with HEAD's functional content>", "verdict": "PASS",
 "summary": "<what was compared>",
 "findings": [{"severity": "nit", "anchor": "<where>", "text": "<what>", "fix": "<how>"}],
 "acceptance": [{"acceptance": 1, "status": "works"},
                {"acceptance": "UI-1", "status": "unaffected"}]}
Acceptance must list exactly the lines the original review recorded. It then
runs the package suite, or reuses a matching package-tests run, and adds only
the trunk_sync key to the record. Any refusal leaves the record unchanged; a
suite failure or a finding above nit goes to Build and a complete closing review.
After another trunk update, run it again.

Run inside the selected repository after committing functional content, intent,
plan, required acceptance report and adversarial programs. Resolve the trunk
used for the branch diff. Review the current HEAD's content; the diff base is
the comparison starting point, not the reviewed target. Compute the required
reviewer count with reviewer-count <change-id>; use distinct real reviewers
independent of the writer. Preserve each original verdict and its findings;
never invent identities, passing judgments, probe evidence or authorization.

Illustrative JSON shape only — replace placeholders with authentic output;
this is not ready-to-submit review evidence:
{
  "verdicts": [{
    "reviewer": "<actual reviewer id>", "vendor": "<actual vendor>",
    "model": "<actual model>", "lens": "<actual review lens>",
    "verdict": "<original verdict>", "reviewed_sha": "<original diff base>",
    "review_target_sha": "<commit whose content was reviewed>",
    "dimension_scores": {"<dimension>": "<original score>"}, "findings": []
  }],
  "findings": [],
  "adversarial": [{"command": "<artifact-bound execution command>",
                   "artifact": "<committed repository-relative program path>"}]
}
Repeat verdict rows for the required reviewers. Empty findings arrays are
appropriate only when the source has none; top-level findings carry every
unresolved adversarial finding from Build. Finalization accepts only PASS or
PASS_WITH_NOTES verdicts; a failing judgment requires the normal fix/review
route, not relabelling. Copy every field of each reviewer's original output,
notes included; <loom-code>/agents/reviewer.md defines the format. The
review_target_sha is not the diff base: it must be HEAD or an ancestor of it
with the same functional content. For a selected outside reviewer, also retain
its complete external_review runner result; the raw review output must match the
attributed verdict. Do not manufacture a receipt.

An important finding in a passing verdict is fixed through Build, or its reason
for not being fixed is written in the committed acceptance test report and
repeated in the optional top-level "unfixed": {"<reviewer id>": "<reason>"}.
The text must match the report's raw text apart from whitespace. A reviewer
without an important finding must not be named there. Two or more from one
reviewer, counted across all its rows, must be fixed. --check ignores this field.
Finalization reads which model ran each review from this session's logs and
refuses until a committed acceptance test report carries exactly the resulting
Reviewer model: lines above its first level-two heading, and no other such
line anywhere; copy the printed lines.
On Claude Code, write each reviewer as its name and the agent id that the host
returned, such as "code-reviewer (a1b2c3)", and use that value in "unfixed" and
"confirmation" too: two reviews with the same content are told apart by it.
A reviewer id must not hold a URL, a user@host address, a key or a named
user's home folder.

Use the actual committed probe and supported runner command from Build's
handoff. Where required, copy the reviewer's probe confirmation as
"confirmation": {"reviewer": "<id>", "reviewed_sha": "<reviewed commit>",
                 "quote": "<whole output lines naming this probe>"}.
Supply every program this change stored or graduated into the suite; a new
suite test with a `concern:` line counts as one, so supply it with its command.
A Python file in which pytest finds no test is not demanded if it is a
conftest.py or only imports, defines and assigns (an __init__.py included);
it keeps its `concern:` line and counts toward the cap.
loom/failed-programs/<content digest>.json under the Git common directory lists
programs that ran and did not pass; while the functional content is unchanged,
each must be supplied again, with a corrected command if that was the fault, or
fixed through Build. Another program cannot replace it.
If the adversary actually recorded no program, replace the adversarial list
with [{"no_program": "<observed reason>"}]; never mix it with program rows.
The reason must be nonblank, single-line, trimmed and contain no HTML comment.
This observed outcome is not a bypass. Follow existing explicit skip
instructions: when reviewers, adversarial or package-tests were skipped by
instruction, skip finalization and disclose absent verification. The checker
still recomputes any automatic narrow-change simplification.
Each test command is stopped after the KICKOFF-DEFAULTS.md test-timeout seconds
(default 600); an invalid value blocks before any test starts.
Complete outside-review receipt and probe rules: <loom-code>/skills/closing-review/SKILL.md.

Results: exit 0 announces the generated attestation; exit 1 reports a BLOCK
rule and reason; exit 2 reports invocation/internal errors. Correct malformed
JSON or missing inputs using the diagnostic; obtain missing authentic evidence
through the normal review workflow. A passed stage is not overall success.
Stderr progress is advisory and can also contain errors: while running, keep
observing the same process; inspect its final exit and generated evidence.
Finalization executes the package suite and declared adversarial commands and
atomically writes the generated attestation. It grants no PR-opening authority.
Commit that generated attestation before opening the PR.
""",
    "open-pr": """open-pr — open or reuse a Ready PR awaiting merge for an authorized branch and observe required CI
Usage: open-pr --intent <absolute-intent-path> --title <text> --body-file <absolute-body-path>
Legacy: open-pr --confirm-authorized --title <text> --body-file <absolute-body-path>

open-pr may perform a remote write (push and create/update a Ready PR).
--intent must name this change's canonical, committed, confirmed intent with
an existing valid automatic PR-opening authorization that remains unrevoked.
The legacy --confirm-authorized argument records an actual explicit user
PR-opening decision; it is not a way to supply missing consent. If neither
authorization exists, stop and obtain that decision. Help grants no authority.
Observation grants neither PR-opening nor merge authorization.

--title is checked here only for nonblank text; title policy remains workflow guidance.
--body-file must be an absolute path to a readable UTF-8 Markdown file.
Prepare the body from the confirmed intent, current diff, review and actual
verification evidence. Include each of these nine headings exactly once,
in this order, with no other level-two headings. Each needs substantive visible
content: at least eight alphanumeric characters, beyond a single ASCII token
or template placeholder (Follow-ups may say None):
## Context
## Intended outcome
## Scope
## Decisions
## Implementation
## Behaviour change
## Verification
## Risks and rollback
## Follow-ups

Under Verification include Verification status: <computed status>.
The checker reports valid, absent or stale (<reason>); if refused, copy the
reported corrected Verification status: line into the body without inventing
a stronger status. Disclose actual instructed skips and missing evidence.
When recorded, include Adversarial outcome: no program — <recorded reason>
and each reviewer's Reviewer model: line; a refusal prints the exact lines.
A committed acceptance test report must still carry the same model lines.
Detailed body, skipped-step and risk requirements: <loom-code>/skills/ship/SKILL.md.
The checker requires a safe symbolic branch, one literal supported GitHub origin
without redirect overrides, known nondiverged remote ancestry and unchanged
HEAD/origin identity between operations. The PR base is the server default
branch. Correct named conditions, preserving work. Use trusted git/gh and
committed selected content; an existing attestation must be committed.
A temporary body snapshot is removed on return. The nonforce push can set
upstream tracking; remote operations are not rolled back on later failure.

Results: exit 0 means the PR is open and awaiting merge, with its required-check observation;
exit 1 means blocked or unconfirmed; exit 2 means invocation or authorization
errors, or internal failures. Read the diagnostic to determine the next action;
the exit code alone is not a reason to retry.
Verification output or a PR URL alone is not completion. Stderr progress is
advisory and can also contain errors; while CI is pending keep observing the
same process. Inspect the final exit and evidence. Exit 0 with
"No required checks registered" means no checks registered, not tests passed.
An observation failure may follow a successful remote write. Before considering
another open-pr run, run delivery --goal published --json to observe existing
state and follow its diagnostic; do not blindly repeat a write or switch routes.
""",
    "delivery": """delivery — observe the selected delivery goal without writes
Usage: delivery [--goal local|published|merged] [--intent <path>] [--json]
Run inside the selected repository on its identified feature branch.
--goal defaults to published. local checks that attributable paths are committed;
it does not check finalization, attestation or verification. published checks the
matching Ready PR and required CI; merged checks merged delivery evidence.
--intent optionally identifies the change's canonical committed intent (a
relative or absolute path); it does not create or grant authorization.
Local observation does not claim an open PR. Observation never authorizes
opening a PR or merging, and does not perform either action.

--json emits the existing object on stdout:
state: observed delivery condition; reason: why it was classified that way;
next: suggested next action, subject to existing authorization;
evidence: observations supporting the result; complete: whether the goal is met.
suggested_next: optional advisory alias of next; all five legacy fields remain.
No preparation envelope or schema version is added. Ordinary text keeps its
state and legacy next line, adding the same Suggested next step: on stderr.
Ignore missing, blank or non-string advice; it grants no authority to act.
A JSON object by itself, especially complete: false, is not proof of delivery.
Use state, reason, next and evidence together with the process exit status.
Exit 0 means the selected goal was achieved; exit 1 means incomplete or
unconfirmed; exit 2 means invocation/internal error. State values are local,
uncommitted, unpublished, missing_pr, mismatched_pr, pending, failed, cancelled,
action_required, published, merged and unconfirmed. Pending means wait and
observe again; other incomplete states require the stated next action.
Unconfirmed means evidence is unavailable, not success. Correct errors using the
diagnostic. Re-observation grants no permission to retry a remote write.
Stderr progress is advisory and can also contain errors; inspect final results.
More workflow guidance: <loom-code>/skills/ship/SKILL.md.
Hook forms: delivery --hook; delivery --hook --host claude|codex.
Hook mode consumes host stdin and emits host-specific feedback with its own
exit semantics; it is separate from ordinary --json. Do not mix hook forms
with observation options. Duplicate options are invalid. Malformed ordinary
invocations may report text on stderr even when --json was supplied.
`published`/`merged` observation needs trusted git/gh from supported host install
locations, a literal GitHub origin, authenticated gh and network read access;
missing prerequisites can yield unconfirmed/exit 1. `published` completion with
"No required checks registered" does not mean tests passed.
""",
}

HELP_NOTICE = """
No validation ran and no PR was opened: help only, exit 0.
Use "<loom-code>/scripts/loom-python" --ready <command> <arguments>.
Replace <loom-code> with the installed loom-code plugin directory; launcher
runtime readiness is still required. Bundled paths above are plugin-relative.
--ready with missing runtime exits 86 without provisioning. --repair may use
network and write runtime caches/locks before checker help; it is not offline.
For a literal file operand named --help or -h, use ./--help or ./-h.
Ordinary text guidance uses Suggested next step: on stderr, except the normal
github-rules human report on stdout. Advice is optional and never authorizes
execution, retry, opening a PR, merge or bypassing trust. Advice-only write
failures do not change results. Hooks, setup, CI annotations and mandatory cwd
handoffs retain their separate protocols; help itself is discovery only.
"""


COMMANDS = {
    "intent": cmd_intent,
    "intents": cmd_intents,
    "intake": cmd_intake,
    "push": cmd_push,
    "open-pr": cmd_publish,
    "delivery": cmd_delivery,
    "land": cmd_land,
    "sync-trunk": cmd_sync_trunk,
    "github-rules": cmd_github_rules,
    "pr-floor": cmd_pr_floor,
    "standing": cmd_standing,
    "contract": cmd_contract,
    "charter": cmd_charter,
    "plan": cmd_plan,
    "reviewer-count": cmd_reviewer_count,
    "package-tests": cmd_package_tests,
    "finalize-review": cmd_finalize_review,
}


def main(argv: list[str], out=sys.stdout, err=sys.stderr) -> int:
    preparation = new_result(argv[0]) if len(argv) >= 2 and argv[0] in {"plan", "intake", "contract", "reviewer-count"} and argv[-1] == "--json" else None
    if preparation is not None:
        argv = argv[:-1]
    protected = bool(argv) and ((argv[0] in {"push", "delivery"} and "--hook" in argv[1:])
                               or (argv[0] == "github-rules" and "--print-setup" in argv[1:]))
    hint = ""
    if argv and argv[0] in {"finalize-review", "open-pr", "delivery", "plan", "intake", "reviewer-count"} and not (argv[0] == "delivery" and "--hook" in argv[1:]):
        hint = (f'Help: "<loom-code>/scripts/loom-python" --ready {argv[0]} --help '
                '(replace <loom-code> with the installed loom-code plugin directory).\n')
    try:
        if preparation is not None and "--json" in argv[1:]:
            raise UsageError("duplicate --json selector.")
        if not argv:
            raise UsageError("no sub-command given." + USAGE)
        if argv in (["--help"], ["-h"]):
            out.write(USAGE)
            return 0
        if preparation is None and len(argv) == 2 and argv[0] in COMMAND_HELP and argv[1] in {"--help", "-h"}:
            out.write(COMMAND_HELP[argv[0]])
            if argv[0] in {"plan", "intake"}:
                out.write(PREPARATION_JSON_HELP)
            elif argv[0] in {"contract", "reviewer-count"}:
                out.write(READONLY_JSON_HELP)
            out.write(HELP_NOTICE)
            return 0
        if argv[0] == "--list-rules":
            return list_rules(out)
        command = COMMANDS.get(argv[0])
        if command is None:
            raise UsageError(f"unknown sub-command {argv[0]!r}." + USAGE)
        if preparation is not None:
            if argv[0] in {"contract", "reviewer-count"}:
                # Keep partial handler text out of the single JSON result, even on failure.
                result = command(argv[1:], io.StringIO(), io.StringIO(), result=preparation)
            else:
                result = command(argv[1:], out, err, result=preparation)
            write_result(preparation, out)
            return result
        result = command(argv[1:], out, err)
        if result != 0 and hint:
            err.write(hint)
        # The finalize-review "passed" advice is to commit evidence; a check wrote none.
        check_passed = argv[0] == "finalize-review" and "--check" in argv and result == 0
        if not protected and not check_passed and (argv[0] != "delivery" or result not in (0, 1)):
            category = {0: "passed", 1: "blocked"}.get(result, "unclassified")
            if argv[0] in {"plan", "delivery"} and result == 2:
                category = "usage"  # file/argument errors return usage directly
            write_suggestion(suggested_next(argv[0], category), err)
        return result
    except UsageError as exc:
        if preparation is not None:
            error_result(preparation, "usage", str(exc))
            write_result(preparation, out)
            return 2
        err.write(f"{exc}\n")
        if hint:
            err.write(hint)
        if not protected:
            write_suggestion(suggested_next(argv[0] if argv else "", "usage" if argv and argv[0] in COMMANDS else "global"), err)
        return 2
    except Exception as exc:
        if preparation is not None:
            error_result(preparation, "internal", f"loom_checker internal error: {type(exc).__name__}: {exc}")
            write_result(preparation, out)
            return 2
        if argv[:2] == ["push", "--hook"]:  # the push hook never refuses on a crash (REQ-4)
            err.write(f"loom: push hook failed ({type(exc).__name__}: {exc}); allowing.\n")
            return 0
        err.write(f"loom_checker internal error: {type(exc).__name__}: {exc}\n")
        if not protected:
            write_suggestion(suggested_next(argv[0] if argv else "", "internal"), err)
        return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
