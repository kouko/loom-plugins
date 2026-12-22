# Codex first contact

Codex uses the installed `loom-code` plugin's own hooks
(`hooks/hooks-codex.json`). No repository-local scaffold, copied checker, probe
remote, or firing ledger is created.

<!-- gate: write-plan.codex-installed-hook-trust-boundary -->
As observed on Codex 0.153.4, creating another worktree does not create another
installed Loom hook identity: Codex keys that definition to the installed
plugin, not the repository path. On a later host version, identify a prompt
from the hook source Codex displays rather than assuming the key format stayed
unchanged.
Repository-local hooks are separate host identities and may require their own
review for each absolute worktree path; name them separately rather than
attributing their prompt to Loom.

At the start of a change:

1. Resolve the injected plugin root and confirm
   `"<plugin-root>/scripts/loom-python" --repair --list-rules`
   includes `push.contextual-body`.
2. For each new or modified installed definition that Codex presents a trust
   prompt for, ask the user to review that installed definition. Never edit Codex
   trust state, use `--dangerously-bypass-hook-trust`, or write hook files into
   the adopting repository to suppress the host decision.
<!-- /gate -->

If the installed checker is missing, for example after a plugin update, the
push hook checks nothing: it allows every command, `git push` included, and
prints a restart instruction. Restart Codex before pushing.
