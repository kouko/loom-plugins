## 3. Open the PR once

Before opening the PR, run `"<loom-code>/scripts/loom-python" --repair github-rules`
and relay its lines to the user. When it reports a missing rule, ask the user
in consequence form — from then on <trunk> accepts changes only through a PR
whose body check passes, for you too — then show the user the setup command
that `"<loom-code>/scripts/loom-python" --repair github-rules --print-setup` prints, and run that setup
command only after the user explicitly agrees in conversation. Never run the
setup command unasked. When it reports `template not on <trunk>`, relay the
printed step to the user; add the template only after the user explicitly
agrees, as its own change and never inside the current change's PR, then run
`github-rules` again for the rules. When it reports that the rules could not be
confirmed, tell the user and continue opening the PR.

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
server PR/check restrictions remain authoritative. Missing or unconfirmed server
rules must be disclosed; inspection never authorizes setup.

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

The command validates the body, identifies the change from the branch
`<type>/<change-id>` or its one committed intent, and computes the
verification status locally and prints it. It then derives the origin repository, default
base, current branch, and exact refspec (destination/refspec safety); performs
a non-forced push; and opens or reuses one PR, which then awaits merge as a
separate user decision. Opening the PR proceeds without an
attestation: an absent or stale one is disclosed, not refused. Before pushing,
beyond authorization and repository safety, it refuses only a malformed body
(naming the heading), a `Verification status:` line that differs from the computed status (naming
the line to carry), a body that omits the
`Adversarial outcome: no program — <reason>` line when the attestation records
that the adversarial step's outcome is no program (naming
the line to carry), an attestation left uncommitted, and an unidentified
change. Do not run a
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
