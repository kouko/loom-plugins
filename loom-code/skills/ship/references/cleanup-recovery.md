Run the land commands below through `"<loom-code>/scripts/loom-python" --repair`.
If land prints `Merged PR` and then a BLOCK, do not rerun `--accepted-by`;
resolve the named state. When the land that printed the BLOCK carried
`--keep-worktree`, keep the worktree for a later `land --cleanup <branch>` once
the maintainer wants it removed; otherwise run `land --cleanup <branch>`. If it
names a failing non-required check, follow [Ship's CI repair procedure](../SKILL.md).

If land prints `trunk not updated`, report that line to the maintainer and
leave the local trunk as it is. Never discard local trunk commits (`git reset`,
`git branch -f`, or a forced update) or uncommitted changes in the trunk
checkout (`git stash`, `git restore`, or a checkout discard) without the
maintainer's explicit yes to that discard: the acceptance at decision point ③ is not that permission.

For merged changes left from earlier work, run `land --sweep` through the same
command: it lists merged changes, removes nothing, and prints a token. Leave
every change on a `kept` line alone: it was landed with `--keep-worktree` and
stays until the maintainer asks for it to be removed. Clean any other listed
change — `land --cleanup <branch>` for one, or pass `--sweep --confirm <token>`
— only after the maintainer answers yes to the printed list, never on your own
judgement. A yes to the printed list covers only its `remove` lines; a kept change is
removed only when the maintainer names that branch.

If the original branch/worktree is gone after partial cleanup, use the existing
`land --cleanup <type>/<change-id>` recovery from a surviving repository.

