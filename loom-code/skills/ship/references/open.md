## 3. Open the PR once

Before opening the PR, run `"<loom-code>/scripts/loom-python" --repair github-rules`
and relay in the result what it reports. Give a missing rule or a
`template not on <trunk>` line one line, without asking. When the rules
could not be confirmed, tell the user. Neither delays the PR.

Set up either only when the user asks. First state the consequence — from
then on <trunk> accepts changes only through a PR whose body check passes, for
them too — show the setup command that `github-rules --print-setup` prints, and
get their explicit agreement. A missing template lands first, as its own change,
never inside the current change's PR; then run `github-rules` again.

Repository protection is opt-in and affects ordinary human Git operations too.
Only after explicit consent, run
`"<loom-code>/scripts/loom-python" --repair push --install-git-hooks` in that
repository; explicit removal uses `push --remove-git-hooks` through the same
launcher. Installation refuses foreign/shared hooks and preserves work; report
the conflict and integration remedy rather than overwrite it. Static native
hooks protect the observed default branch plus main/master and remote trunk
destinations, across shell spellings and linked worktrees. They use local default
metadata offline; refresh that metadata when the server default changes.
History operations and fast-forward local merges may not invoke these hooks;
server PR/check restrictions remain authoritative.

For an intent carrying automatic authorization (its `publication:` line), pass its absolute
path to the installed plugin's one PR-opening command:

```text
"<loom-code>/scripts/loom-python" --repair open-pr --intent <absolute-intent-path> --title <title> --body-file <absolute-path>
```

For a legacy intent, obtain one decision to open the PR and acknowledge it with:

```text
"<loom-code>/scripts/loom-python" --repair open-pr --confirm-authorized --title <title> --body-file <absolute-path>
```

The `<title>` is a Conventional Commits subject whose type equals the current
branch's `<type>/` prefix, because it becomes the squash-merge commit.

The command checks the body and the change, makes at most one non-forced push,
only when the remote branch is not already at HEAD, and opens or reuses one PR, which then awaits merge as a separate user decision. An
absent or stale attestation is disclosed, not refused. Do not run a
separate attestation preflight, construct Git push or PR-create commands, or
hand a refused PR-opening command to the user to run; where a refusal names a
remedy, take it, and where it names none, follow the applicable recovery procedure
before stopping; otherwise report the refusal and stop.

The installed plugin's `PreToolUse` hook gives early shell feedback and
PR-opening reminders; it cannot cover every shell spelling. Native Git
protection is independent of that reminder and of workflow simplification.
Preserve work on a feature branch/worktree when blocked; never recommend bypass
or data discard. Follow a scoped failure's observed reason and safe next action;
follow the applicable recovery procedure before stopping on connectivity failures;
if automatic repair is unjustified, report the missing condition and stop.
