# Rare branch states

Loaded by step 3 of `../SKILL.md`, whose prohibitions still hold here. When
another worktree has the change's branch, work there.

HEAD detached, or on a branch unrelated to this change. Resolve it with a new
worktree: `git worktree add <path> <type>/<change-id>` if it exists, else
`git worktree add -b <type>/<change-id> <path> <trunk>` — on any move to
another worktree, move every uncommitted file this change produced (intent
draft, `PRINCIPLES.md` edit) there, to commit on the change branch.
