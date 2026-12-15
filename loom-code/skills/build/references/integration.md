# End-of-Build checks

1. From the change worktree, run
   `"<loom-code>/scripts/loom-python" --repair sync-trunk`, so the adversary,
   the suite and the programs all see the fetched trunk tip. On
   `BLOCK review.sync`, fix the cause inside Build, where a conflict is resolved as
   implementation work in a new build round, never by the command. On
   `WARN review.sync`, continue unsynced. Any other result, including exit 2,
   does not continue and reports the printed message.
2. On the first run, or when a rerun requires dispatch under §3, dispatch the
   `loom-code:adversary` agent fresh-context, resolving its
   profile as the entry requires before every host-native dispatch. Never dispatch an
   agent that implemented any part of the change. Give it only the change id,
   `HEAD`, and paths: the intent, the retained plan when present, and the changed paths with their
   artifact types; never pass an implementer's explanation of its own code. The adversary writes and commits its
   adversarial programs, or records a no-program outcome and its reason when
   nothing earned a program.
3. Commit, then run the repository's complete package suite on the clean tree
   with `"<loom-code>/scripts/loom-python" --repair package-tests <change-id>`,
   which records a passing run; then run each committed adversarial program.
   The suite command is the `package-tests:` value in
   `docs/loom/KICKOFF-DEFAULTS.md`, or, when absent, the command of the first
   `TEST_COMMAND_MARKERS` row in `<loom-code>/scripts/loom_checker/probes.py`
   whose marker file is committed and not git-ignored; when it is `none`, the complete package suite is skipped:
   the change reaches
   Ship unattested and the PR discloses `absent`.

`finalize-review` reuses that passing suite run when functional content and
the suite command are unchanged and runs the suite again otherwise; it always
runs the adversarial programs again.
When the user skipped the suite or the adversary in plain words, closing-review
hands the change to Ship unattested.
