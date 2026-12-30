"""`sync-trunk`: bring the change branch up to date with the remote trunk
before closing review dispatches reviewers (rule `review.sync`).

The attestation digest covers the whole tree, so a sync after review
invalidates it; this runs first. While the branch has never been pushed its
own commits are rebased onto the trunk tip, keeping the history linear; once
any of it is pushed to any remote, or the branch has a configured upstream or
push remote (or that cannot be told), trunk is merged instead, so
pushed history is never rewritten. A branch whose own commits touch an
ignored or untracked local path also merges, so the replay cannot delete it.
So does a branch whose own commits touch a review attestation, so the
reviewed commit that record names stays in its history.
A rebase gives the branch's commits new ids, so its output says to re-pin
any commit-sha reference recorded on the branch.
A rebase that fails without a conflict is
aborted and, once the restore is verified, the merge is tried instead. Never
force. A conflict is named, never resolved: detected in memory before the
sync when git can, else aborted.
"""
from __future__ import annotations

from loom_checker.command_handlers.land import _git_reason
from loom_checker.command_handlers.publish import resolve_publish_executable
from loom_checker.cli_advice import write_suggestion
from loom_checker.helpers import STATUS_ARGS
from loom_checker.helpers import TRUNK_BRANCH_NAMES
from loom_checker.helpers import TRUNK_CANDIDATES
from loom_checker.helpers import UsageError
from loom_checker.helpers import load_manifest
from loom_checker.helpers import repo_root
from loom_checker.helpers import show_text
from loom_checker.helpers import status_paths
from pathlib import Path
import os
import subprocess
import sys


# Manual pages this module relies on:
# git -C and GIT_TERMINAL_PROMPT=0 (never prompt for credentials): https://git-scm.com/docs/git
# git merge --ff --no-edit -m / --abort: https://git-scm.com/docs/git-merge
# git merge-base --is-ancestor exit 0 ancestor / 1 not: https://git-scm.com/docs/git-merge-base
# git diff --diff-filter=U (unmerged) / --diff-filter=A --no-renames --name-only -z: https://git-scm.com/docs/git-diff
# git merge-tree --write-tree --name-only --no-messages -z, exit 1 on conflict (git >= 2.38): https://git-scm.com/docs/git-merge-tree
# git fetch --no-tags with a forced (+) refspec: https://git-scm.com/docs/git-fetch
# git ls-files -z --others, ignored included without --exclude-standard: https://git-scm.com/docs/git-ls-files
# git status --porcelain -z --untracked-files=all --ignored: https://git-scm.com/docs/git-status
# git symbolic-ref --quiet [--short], nonzero when not a symbolic ref: https://git-scm.com/docs/git-symbolic-ref
# git rev-parse --verify --quiet <ref>^{commit}: https://git-scm.com/docs/git-rev-parse
# git rebase --merge --no-autostash --no-autosquash --no-update-refs --no-rebase-merges / --abort: https://git-scm.com/docs/git-rebase
# git ls-remote --heads <remote> <pattern> (tail match, so lines are compared exactly): https://git-scm.com/docs/git-ls-remote
# git rev-list --count / --merges / --not --remotes: https://git-scm.com/docs/git-rev-list
# git rev-list --full-history --no-merges -- <pathspec>: https://git-scm.com/docs/git-rev-list
# pathspec magic :(glob), where * does not match a slash: https://git-scm.com/docs/gitglossary
# git log --format= --name-only -z --no-renames: https://git-scm.com/docs/git-log
# git config --get, exit 1 when the key is unset: https://git-scm.com/docs/git-config


RULE = "review.sync"
SYNC_READ_TIMEOUT = 30
SYNC_WRITE_TIMEOUT = 300
ORIGIN_HEAD = "refs/remotes/origin/HEAD"


def _git(git: str, repo: Path, *args: str, timeout: int = SYNC_READ_TIMEOUT) -> tuple[int | None, str, str]:
    """(returncode or None when it could not run, stdout, failure detail).
    A credential prompt would hang an agent, so the terminal prompt is off."""
    env = {**os.environ, "GIT_TERMINAL_PROMPT": "0"}
    try:
        result = subprocess.run(
            [git, "-C", str(repo), *args], capture_output=True, timeout=timeout,
            env=env, text=True, encoding="utf-8", errors="surrogateescape",
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        return None, "", f"{type(exc).__name__}: {exc}"
    detail = (result.stderr or result.stdout or f"exit {result.returncode}").strip()
    return result.returncode, result.stdout, detail


def _oid(git: str, repo: Path, ref: str) -> str | None:
    code, stdout, _detail = _git(git, repo, "rev-parse", "--verify", "--quiet", f"{ref}^{{commit}}")
    return stdout.strip() if code == 0 and stdout.strip() else None


def _trunk_name(git: str, repo: Path) -> str | None:
    """origin/HEAD's target, else the first local trunk candidate -- no network."""
    code, stdout, _detail = _git(git, repo, "symbolic-ref", "--quiet", ORIGIN_HEAD)
    prefix = "refs/remotes/origin/"
    if code == 0 and stdout.strip().startswith(prefix):
        return stdout.strip()[len(prefix):]
    for candidate in TRUNK_CANDIDATES:
        name = candidate.removeprefix("origin/")
        if name not in TRUNK_BRANCH_NAMES:
            continue
        ref = f"refs/remotes/{candidate}" if candidate.startswith("origin/") else f"refs/heads/{name}"
        if _oid(git, repo, ref):
            return name
    return None


def _status(git: str, repo: Path) -> str | None:
    code, stdout, _detail = _git(git, repo, *STATUS_ARGS)
    return stdout if code == 0 else None


def _snapshot(git: str, repo: Path) -> str | None:
    """Status including ignored files: the before/after restore check must
    notice an ignored file a merge deleted."""
    code, stdout, _detail = _git(git, repo, *STATUS_ARGS, "--ignored")
    return stdout if code == 0 else None


def _collisions(git: str, repo: Path, tip: str) -> tuple[list[str], str | None]:
    """(ignored or untracked worktree paths that collide with a path the trunk
    tip tracks but HEAD does not -- git merge treats those as expendable,
    git's reason when the check could not run). A failed check is never
    "no collisions": the caller must refuse to merge."""
    # Without --exclude-standard, --others lists ignored and untracked files alike.
    code, stdout, detail = _git(git, repo, "ls-files", "-z", "--others")
    if code != 0:
        return [], detail
    local = [path for path in stdout.split("\0") if path]
    code, added, detail = _git(git, repo, "diff", "--name-only", "-z", "--no-renames", "--diff-filter=A", "HEAD", tip)
    if code != 0:
        return [], detail
    incoming = [path for path in added.split("\0") if path]
    return _overlap(local, incoming), None


def _overlap(local: list[str], tracked: list[str]) -> list[str]:
    """Local paths equal to, inside, or containing a tracked path."""
    return sorted({
        path for path in local for new in tracked
        if path == new or path.startswith(new + "/") or new.startswith(path + "/")
    })


def _history_touches_local(git: str, repo: Path, tip: str) -> bool:
    """True when an ignored or untracked local path matches a path the
    branch's own commits touch -- replaying them could delete or overwrite
    it, where a merge keeps it -- or when that cannot be told."""
    code, stdout, _detail = _git(git, repo, "ls-files", "-z", "--others")
    if code != 0:
        return True
    local = [path for path in stdout.split("\0") if path]
    code, touched, _detail = _git(git, repo, "log", "--format=", "--name-only", "-z", "--no-renames", f"{tip}..HEAD")
    if code != 0:
        return True
    return bool(_overlap(local, [path for path in touched.split("\0") if path]))


def _preflight_conflicts(git: str, repo: Path, tip: str) -> list[str] | None:
    """Conflicting paths from an in-memory merge (git >= 2.38), so a conflict
    never touches the worktree; None when merge-tree cannot tell."""
    code, stdout, _detail = _git(git, repo, "merge-tree", "--write-tree", "--name-only", "--no-messages", "-z", "HEAD", tip)
    if code != 1:
        return None
    return list(dict.fromkeys(path for path in stdout.split("\0")[1:] if path))


def _count(git: str, repo: Path, *args: str) -> int | None:
    code, stdout, _detail = _git(git, repo, "rev-list", "--count", *args)
    return int(stdout.strip()) if code == 0 and stdout.strip().isdigit() else None


def _config(git: str, repo: Path, key: str) -> str | None:
    """The value, "" when unset, None when the lookup failed."""
    code, stdout, _detail = _git(git, repo, "config", "--get", key)
    return stdout.strip() if code == 0 else "" if code == 1 else None


def _has_push_target(git: str, repo: Path, branch: str, trunk: str) -> bool:
    """A configured upstream or pushRemote means the branch went to some
    remote. An upstream of origin's trunk itself (a branch started from
    origin/<trunk>) is not a push of this branch. A failed lookup is True."""
    push_remote = _config(git, repo, f"branch.{branch}.pushRemote")
    remote = _config(git, repo, f"branch.{branch}.remote")
    merge = _config(git, repo, f"branch.{branch}.merge")
    if push_remote is None or remote is None or merge is None:
        return True
    if push_remote:
        return True
    return bool(remote) and (remote, merge) != ("origin", f"refs/heads/{trunk}")


def _own_record_commits(git: str, repo: Path, tip: str) -> int | None:
    """How many of the branch's own commits touch an attestation of any
    change; None when the lookup failed. Merge commits are left out: one that
    brought in an earlier trunk carries other changes' records."""
    pattern = load_manifest()["artifacts"]["attestation"]["path"].replace("<change-id>", "*")
    return _count(git, repo, "--full-history", "--no-merges", f"{tip}..HEAD", "--", f":(glob){pattern}")


def _may_rebase(git: str, repo: Path, branch: str, trunk: str, tip: str, records: int | None) -> bool:
    """True only when the branch is provably unpushed and its own commits hold
    no merge commit, touch no attestation (`records`, from
    _own_record_commits) and touch no ignored or untracked local path; every
    failed lookup answers False, so the caller merges.
    Pushed means: origin lists the branch (origin is where loom publishes), a
    push target is configured, or an own commit is on any remote-tracking ref."""
    if records != 0:
        return False
    code, stdout, _detail = _git(git, repo, "ls-remote", "--heads", "origin", f"refs/heads/{branch}")
    if code != 0 or any(line.endswith(f"\trefs/heads/{branch}") for line in stdout.splitlines()):
        return False
    if _has_push_target(git, repo, branch, trunk):
        return False
    own = _count(git, repo, f"{tip}..HEAD")
    unpushed = _count(git, repo, "HEAD", "--not", tip, "--remotes")
    merges = _count(git, repo, "--merges", f"{tip}..HEAD")
    if own is None or own != unpushed or merges != 0:
        return False
    return not _history_touches_local(git, repo, tip)


def _block(err, *reasons: str) -> int:
    for reason in reasons:
        err.write(f"BLOCK {RULE}: {reason}\n")
    return 1


def cmd_sync_trunk(args: list[str], out=sys.stdout, err=sys.stderr) -> int:
    if args:
        raise UsageError("sync-trunk takes no arguments; run it from the change worktree.")
    git = resolve_publish_executable("git")
    if not git:
        raise UsageError("sync-trunk: no trusted git executable found in the host install roots.")
    repo = repo_root(Path.cwd())

    # Refusals: nothing below this block may run until every one has passed.
    code, stdout, _detail = _git(git, repo, "symbolic-ref", "--quiet", "--short", "HEAD")
    branch = stdout.strip() if code == 0 else ""
    if not branch:
        return _block(err, "HEAD is detached; switch to the change branch before syncing.")
    trunk = _trunk_name(git, repo)
    if trunk is None:
        tried = ", ".join([ORIGIN_HEAD, *(c for c in TRUNK_CANDIDATES if c != "@{upstream}")])
        return _block(err, f"no trunk name resolves in {repo} (tried {tried}).")
    if branch == trunk or branch in TRUNK_BRANCH_NAMES:
        return _block(err, f"HEAD is the trunk branch {branch!r}; sync runs on a change branch, never the trunk.")
    status = _status(git, repo)
    if status is None:
        return _block(err, f"cannot read the status of {repo}.")
    if status:
        paths = status_paths(status)
        shown = ", ".join(show_text(path) for path in paths[:5]) +(", ..." if len(paths) > 5 else "")
        return _block(err, f"the worktree has uncommitted or untracked changes ({shown}); commit or remove them first.")

    remote_ref = f"refs/remotes/origin/{trunk}"
    code, _stdout, detail = _git(
        git, repo, "fetch", "--no-tags", "origin", f"+refs/heads/{trunk}:{remote_ref}",
        timeout=SYNC_WRITE_TIMEOUT,
    )
    tip = _oid(git, repo, remote_ref) if code == 0 else None
    if tip is None:
        reason = detail if code is None else _git_reason(detail, detail.splitlines()[-1] if detail else "fetch failed")
        err.write(
            f"WARN {RULE}: could not fetch origin/{trunk}, so the branch could not be checked "
            f"against {trunk}: {reason}; continuing without syncing.\n"
        )
        write_suggestion("The branch remains unsynced; inspect the fetch diagnostic and restore access before deliberately rerunning sync-trunk. Do not infer trunk freshness.", err)
        return 0

    head = _oid(git, repo, "HEAD")
    code, _stdout, detail = _git(git, repo, "merge-base", "--is-ancestor", tip, "HEAD")
    if code == 0:
        out.write(
            f"sync-trunk: up to date -- {branch} ({head}) already contains origin/{trunk} ({tip}); "
            "no commit added.\n"
        )
        return 0
    if code != 1 or head is None:
        return _block(err, f"cannot compare HEAD with origin/{trunk}: {detail}")

    before = _snapshot(git, repo)
    collisions, unchecked = _collisions(git, repo, tip)
    if unchecked is not None:
        return _block(
            err,
            f"cannot check untracked files against origin/{trunk}: {show_text(unchecked)}",
            f"the merge was not attempted; {branch} is still at {head} and the worktree is untouched.",
        )
    # A merge-tree failure (None) falls back to merge-then-abort; that is safe
    # only because the collision guard above has already passed.
    preflight = _preflight_conflicts(git, repo, tip)
    if collisions or preflight:
        reasons = [f"conflict: {show_text(path)}" for path in preflight or []]
        reasons += [
            f"ignored or untracked path {show_text(path)} collides with a path origin/{trunk} tracks; "
            "move it out of the worktree first, or the merge would overwrite it."
            for path in collisions
        ]
        reasons.append(f"the merge was not attempted; {branch} is still at {head} and the worktree is untouched.")
        if preflight:
            reasons.append("Conflicts are never resolved automatically -- resolve them in a new build round.")
        return _block(err, *reasons)

    # The fetched commit id, never the name `origin/<trunk>`: a local branch or
    # tag of that name would shadow the remote-tracking ref.
    records = _own_record_commits(git, repo, tip)
    rebase = _may_rebase(git, repo, branch, trunk, tip, records)
    if rebase:
        # Explicit flags override user rebase.* config (backend, autoStash,
        # autoSquash, updateRefs, rebaseMerges); only unpushed commits move.
        verb = "rebase"
        code, _stdout, detail = _git(
            git, repo, "rebase", "--merge", "--no-autostash", "--no-autosquash", "--no-update-refs",
            "--no-rebase-merges", tip, timeout=SYNC_WRITE_TIMEOUT,
        )
        if code != 0:
            conflicts = _unmerged(git, repo)
            # Abort unconditionally: a rebase that stopped early leaves state too.
            _git(git, repo, "rebase", "--abort", timeout=SYNC_WRITE_TIMEOUT)
            restored = _restored(git, repo, head, before)
            if conflicts or not restored:
                return _refuse(err, verb, branch, trunk, repo, head, code, detail, conflicts, restored)
            # No conflict and a verified restore: replaying commits failed
            # where a merge need not (an older git, an ignored file a branch
            # commit once tracked), so take the merge path instead.
            rebase = False
    if not rebase:
        # `--ff` overrides a user `merge.ff=only`; a merge commit or
        # fast-forward never rewrites history.
        verb = "merge"
        code, _stdout, detail = _git(
            git, repo, "merge", "--ff", "--no-edit", "-m", f"Merge origin/{trunk} into {branch}", tip,
            timeout=SYNC_WRITE_TIMEOUT,
        )
    if code == 0:
        new_head = _oid(git, repo, "HEAD")
        if rebase:
            out.write(f"sync-trunk: rebased {branch} onto origin/{trunk} ({tip}); HEAD is now {new_head}.\n")
            out.write(
                "sync-trunk: the branch's commit ids changed -- re-pin any commit-sha reference "
                "recorded on this branch (for example a plan's intent: line).\n"
            )
        else:
            out.write(f"sync-trunk: merged origin/{trunk} ({tip}) into {branch}; HEAD is now {new_head}.\n")
        if records:
            out.write(
                "sync-trunk: content changed after a review record was made -- follow closing-review's "
                "trunk-sync procedure; it says whether the record can be kept.\n"
            )
        else:
            out.write(
                "sync-trunk: content changed -- re-run the package suite and adversarial programs "
                "before dispatching reviewers.\n"
            )
        return 0

    conflicts = _unmerged(git, repo)
    if _oid(git, repo, "MERGE_HEAD"):
        _git(git, repo, "merge", "--abort", timeout=SYNC_WRITE_TIMEOUT)
    return _refuse(err, verb, branch, trunk, repo, head, code, detail, conflicts, _restored(git, repo, head, before))


def _unmerged(git: str, repo: Path) -> list[str]:
    _code, unmerged, _detail = _git(git, repo, "diff", "--name-only", "--diff-filter=U", "-z")
    return [path for path in unmerged.split("\0") if path]


def _restored(git: str, repo: Path, head: str, before: str | None) -> bool:
    """HEAD and the status snapshot, ignored files included, match the start."""
    return _oid(git, repo, "HEAD") == head and before is not None and _snapshot(git, repo) == before


def _refuse(
    err, verb: str, branch: str, trunk: str, repo: Path, head: str,
    code: int | None, detail: str, conflicts: list[str], restored: bool,
) -> int:
    reasons = [f"conflict: {show_text(path)}" for path in conflicts]
    if not conflicts:
        reason = detail if code is None else _git_reason(detail, f"{verb} failed")
        action = f"rebasing {branch} onto" if verb == "rebase" else "merging"
        reasons.append(f"{action} origin/{trunk} failed without a conflict: {show_text(reason)}")
    if restored:
        line = f"the {verb} was aborted; {branch} is back at {head} with a clean worktree."
        if conflicts:
            line += " Conflicts are never resolved automatically -- resolve them in a new build round."
        reasons.append(line)
    else:
        reasons.append(
            f"the aborted {verb} did not restore {branch} to {head} with a clean worktree; "
            f"inspect {repo} by hand before anything else runs."
        )
    return _block(err, *reasons)
