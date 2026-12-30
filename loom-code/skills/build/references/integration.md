# End-of-Build checks

1. From the change worktree, run
   `"<loom-code>/scripts/loom-python" --repair sync-trunk`, so the adversary,
   the suite and the programs all see the fetched trunk tip. On
   `BLOCK review.sync`, fix the cause inside Build, where a conflict is resolved as
   implementation work in a new build round, never by the command. On
   `WARN review.sync`, continue unsynced. Any other result, including exit 2,
   does not continue and reports the printed message.
2. On the first run, or when the fix or recovery procedure requires
   another dispatch, dispatch the `loom-code:adversary` agent fresh-context; on a repeat after a fix,
   first re-run the committed adversarial programs and kept cases until they pass,
   and only then attack. Never dispatch an
   agent that implemented any part of the change. Give it only the change id,
   `HEAD`, one sentence naming the risk most worth attacking, and paths: the intent, the retained plan when present, and the changed paths with their
   artifact types; never pass an implementer's explanation of its own code. The adversary commits its
   adversarial programs and reused tests, or records a no-program outcome and
   its reason.
3. Fix its findings as §3 requires. When its cases make total test lines grow,
   remove the duplicate or dead tests it names; if none, keep the new
   tests and continue. Commit, then run each committed
   adversarial program and reused test until every one passes.
4. On the clean tree, run the repository's complete package suite
   with `"<loom-code>/scripts/loom-python" --repair package-tests <change-id>`,
   which records a passing run.
   The suite command is the `package-tests:` value in
   `docs/loom/KICKOFF-DEFAULTS.md`, or, when absent, the command of the first
   `TEST_COMMAND_MARKERS` row in `<loom-code>/scripts/loom_checker/probes.py`
   whose marker file is committed and not git-ignored; when it is `none`, the complete package suite is skipped:
   the change reaches
   Ship unattested and the PR discloses `absent`. The run stops after the
   `test-timeout:` seconds in `docs/loom/KICKOFF-DEFAULTS.md` (default 600).
5. Unless the user skipped acceptance testing, call `loom-code:closing-review`
   while the suite runs, reporting the complete package suite still running.
   Meanwhile write nothing in the worktree, make no commit and keep HEAD where
   it is. When the suite ends, give closing-review the result. Otherwise let
   the suite finish before handing off.
