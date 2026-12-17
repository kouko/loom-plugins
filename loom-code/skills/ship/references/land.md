## 5. Land after acceptance

After all checks pass, present the result and the acceptance test report when one
exists (decision point ③). Opening the PR never authorizes or invokes merge; only
the maintainer's explicit acceptance does. Never type `gh pr merge` yourself:
merge through land, which checks the live PR body and discloses verification.
PR-opening authorization, including `publication: automatic`, is not
acceptance; always present the result and ask at decision point ③ before
running land. Before running land, invoke `loom-workflow:git-memory` for the
merge checkpoint.

On that acceptance, take the root of the change branch's worktree —
`git rev-parse --show-toplevel` run from that worktree, never the
task or main checkout — and land the change as one Bash command:

```text
cd '<absolute worktree root>' && "<loom-code>/scripts/loom-python" --repair land --accepted-by <name>
```

`<name>` is the maintainer who accepted; it must match the intent originator or
the PR-opening authorizer. When the maintainer asks to keep the worktree, add
`--keep-worktree` to that land command. Always render that absolute `cd`;
never rely on the Bash tool's workdir, because Codex may report the task root
rather than the executor worktree, and `land` acts on the worktree it runs in.
Without `--keep-worktree`, `land` removes that worktree, so the agent's next
Bash command starts with the `cd` printed on land's `next:` line. When no
`next:` line is printed, keep the current directory. With `--keep-worktree`,
the kept worktree and branch stay until a later `land --cleanup <branch>`;
land prints no `next:` line, so stay in the kept worktree.
