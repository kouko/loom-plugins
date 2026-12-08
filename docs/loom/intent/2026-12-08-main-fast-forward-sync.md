# Allow protected trunk fast-forward synchronization
originator: kouko
kind: engineering
needs-design: no — bounded correction to the existing internal main/master guard; no new interface or multi-object workflow
evidence: [loom-code/scripts/loom_checker/command_handlers/push.py, loom-code/tests/test_main_branch_hook.py, loom-code/scripts/loom_checker/command_handlers/land.py]
intent_confirmed_sha: 97eaf6346f34192ddc87f2187bec2c3f0ab016d9
status: confirmed 2026-12-08
publication: automatic — authorized 2026-12-08 by kouko

## Problem
Agents using Loom cannot synchronize a local main checkout with already-published remote main history: the agent hook refuses the fast-forward merge before Git executes it. In the latest komado-Viewfinder session, the requested synchronization stopped with local main at 448e863 and origin/main at 2253386. The user must perform the synchronization manually even though the branches have not diverged.

## Proposed outcome
Agents can perform fast-forward-only synchronization of a protected local trunk from its corresponding remote trunk while Loom continues to prevent direct development and publication on protected branches.

## Acceptance
1. Fast-forward-only synchronization from the corresponding remote trunk is allowed on main and master, including the command form used by the Viewfinder session.
2. Direct commits, direct pushes to protected branches, merges from feature branches, and merges without an explicit fast-forward-only restriction remain refused under the existing protection policy.
3. A permitted synchronization preserves local tracked and untracked work; divergence or an obstructing local change stops the operation without discarding work.
4. The exception follows the effective checkout for command forms already recognized by the guard, including directory changes and git -C, and behaves consistently through the shared hook and its existing host adapters.
5. Existing feature-branch operations and the explicit protection opt-out retain their current behavior.

## Constraints
- Keep the existing protection active; do not disable or bypass hooks to achieve synchronization.
- Preserve existing refusal behavior outside the bounded synchronization exception.
- Preserve user files and Git history; no forced updates, resets, or cleanup of unrelated work.

## Out of scope
- Synchronizing the Viewfinder repository or updating installed plugin copies as part of this change.
- Changing GitHub branch protection or Loom's publication and acceptance requirements.
- Expanding shell parsing to previously unsupported wrappers, scripts, or aliases.
- Changing land cleanup policy for checkouts containing local changes.

## Open questions
- none
