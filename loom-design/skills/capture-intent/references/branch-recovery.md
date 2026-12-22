# Branch recovery

Read when HEAD is on an unrelated branch or detached, or the change's branch is
checked out in another worktree. Until this is resolved, do not commit, reset,
discard or `git switch` in the original checkout.

- The change's branch is checked out in another worktree: work in that worktree.
- Otherwise, an unrelated branch or a detached HEAD, even at the trunk's commit,
  takes the worktree route. Never run `git switch -c` in the original checkout,
  detached HEAD included. Resolve it with
  `git worktree add <path> <type>/<change-id>` when the branch already exists, else
  `git worktree add -b <type>/<change-id> <path> <trunk>`, and continue in that
  new worktree.

On any move to another worktree, first move every uncommitted file this change
produced (the intent draft, a `PRINCIPLES.md` edit) there, to be committed on the
change branch, so the original checkout keeps exactly its own earlier work. Carry
a `PRINCIPLES.md` edit as its diff, and if applying it conflicts, stop and ask the
maintainer.
