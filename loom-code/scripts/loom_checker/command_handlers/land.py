from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from loom_checker.cli_advice import write_suggestion
from loom_checker.command_handlers.publish import PUBLISH_CI_PENDING_WAITS
from loom_checker.command_handlers.publish import PUBLISH_CI_POLL_SECONDS
from loom_checker.command_handlers.publish import PUBLISH_CI_REGISTRATION_WAITS
from loom_checker.command_handlers.publish import PUBLISH_REDIRECT_CONFIG
from loom_checker.command_handlers.publish import PUBLISH_REDIRECT_ENV
from loom_checker.command_handlers.publish import _publish_env
from loom_checker.command_handlers.publish import _publish_origin_state
from loom_checker.command_handlers.publish import classify_checks
from loom_checker.command_handlers.publish import resolve_publish_executable
from loom_checker.helpers import ON_A_BRANCH
from loom_checker.helpers import REOPEN_TRUNK_CANDIDATES
from loom_checker.helpers import TRUNK_BRANCH_NAMES
from loom_checker.helpers import UsageError
from loom_checker.helpers import artifact_path
from loom_checker.helpers import artifact_text
from loom_checker.helpers import current_branch
from loom_checker.helpers import git_maybe
from loom_checker.helpers import git_ok
from loom_checker.helpers import git_text
from loom_checker.helpers import load_manifest
from loom_checker.helpers import repo_root
from loom_checker.helpers import report
from loom_checker.parsing import parse_document
from loom_checker.reviewers import auto_skipped_steps
from loom_checker.rule_checks.intake import flow_lines
from loom_checker.rule_checks.intake import prose_lines
from loom_checker.rule_checks.publish import validate_contextual_pr_body
from loom_checker.rule_checks.push import github_repo_from_origin
from loom_checker.verification import identify_change
from loom_checker.verification import missing_clause
from loom_checker.verification import missing_records
from loom_checker.verification import verification_status
from pathlib import Path
from urllib.parse import quote
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import time


# Manual pages this module relies on:
# gh pr merge --match-head-commit, --subject, --body-file: https://cli.github.com/manual/gh_pr_merge
# gh pr checks --json bucket and exit codes: https://cli.github.com/manual/gh_pr_checks
# gh pr view mergeStateStatus values: https://docs.github.com/en/graphql/reference/enums#mergestatestatus
# git update-ref -d <ref> <old>: https://git-scm.com/docs/git-update-ref
# git push --force-with-lease=<ref>:<expect> with a delete refspec: https://git-scm.com/docs/git-push
# git status --ignored=traditional --untracked-files=all: https://git-scm.com/docs/git-status
# git ls-files -v tags: https://git-scm.com/docs/git-ls-files
# git worktree list --porcelain -z (git >= 2.36): https://git-scm.com/docs/git-worktree


LAND_READ_TIMEOUT = 30


# Reserved for gh pr merge, git fetch, git push and git worktree remove.
LAND_WRITE_TIMEOUT = 300


LAND_MERGE_STATE_WAITS = 6  # re-read UNKNOWN for up to 60 seconds


BLOCKING_MERGE_STATES = {"BLOCKED", "DIRTY", "BEHIND", "UNSTABLE", "DRAFT"}


ACCEPTANCE_NOT_RECORDED = (
    "acceptance not recorded; pass --accepted-by <name> after the maintainer accepts"
)


def run_land_external(argv: list[str], timeout: int, **kwargs) -> subprocess.CompletedProcess:
    """Run one trusted land argv; kept as a seam for isolated tests."""
    return subprocess.run(argv, capture_output=True, text=True, timeout=timeout, **kwargs)


wait_land_interval = time.sleep


@dataclass(frozen=True)
class LandTarget:
    """Everything the merge step needs once the preconditions hold."""

    repo: Path
    head: str
    branch: str
    base: str
    identity: str
    number: int
    trusted_git: str
    trusted_gh: str
    env: dict[str, str]
    change_id: str = ""
    status: str = ""  # verification status, computed before merging
    body: str = ""  # the live PR body checked before the checks and merge state


def _usage(reason: str, err) -> int:
    err.write(f"land: {reason}\n")
    return 2


def _block(reason: str, err, next_action: str | None = None,
           *, rule: str = "land.merge") -> int:
    remedy = (next_action or
              "Inspect the merge diagnostics and resolve the named condition before retrying land; "
              "preserve work and do not switch merge routes.")
    return report([(rule, f"{reason}; next: {remedy}")], err)


def _land_args(args: list[str]) -> tuple[str, str | None, str | None, bool, bool] | str:
    """Return (form, value, confirm, keep, close_out) for one of the three
    forms, or a usage error."""
    rest = list(args)
    form: str | None = None
    value: str | None = None
    confirm: str | None = None
    keep = close_out = False
    while rest:
        token = rest.pop(0)
        if token == "--keep-worktree":
            if keep:
                return "--keep-worktree may appear only once"
            keep = True
            continue
        if token == "--close-out":
            if close_out:
                return "--close-out may appear only once"
            close_out = True
            continue
        if token in {"--accepted-by", "--cleanup", "--confirm"}:
            if not rest or not rest[0].strip():
                return f"{token} needs a value"
            operand = rest.pop(0)
            if token == "--confirm":
                if confirm is not None:
                    return "--confirm may appear only once"
                confirm = operand
                continue
        elif token == "--sweep":
            operand = None
        else:
            return f"unexpected argument {token!r}"
        if form is not None:
            return "use exactly one of --accepted-by, --cleanup, or --sweep"
        form, value = token, operand
    if confirm is not None and form != "--sweep":
        return "--confirm applies only to --sweep"
    if keep and form != "--accepted-by":
        return "--keep-worktree applies only to --accepted-by"
    if close_out and form != "--accepted-by":
        return "--close-out applies only to --accepted-by"
    return form or "--accepted-by", value, confirm, keep, close_out


def cmd_land(args: list[str], out=sys.stdout, err=sys.stderr) -> int:
    """Land one accepted change, clean up one named merged change, or sweep."""
    parsed = _land_args(args)
    if isinstance(parsed, str):
        return _usage(parsed, err)
    form, value, confirm, keep, close_out = parsed

    redirected = sorted(
        key for key in os.environ
        if key in PUBLISH_REDIRECT_ENV
        or key.startswith("GIT_CONFIG_KEY_") or key.startswith("GIT_CONFIG_VALUE_")
    )
    if redirected:
        return _usage(
            "remove repository or host redirect environment variables: "
            + ", ".join(redirected), err,
        )
    trusted_git = resolve_publish_executable("git")
    trusted_gh = resolve_publish_executable("gh")
    if not trusted_git or not trusted_gh:
        return _block("land requires trusted git and gh executables", err)

    previous_path = os.environ.get("PATH")
    os.environ["PATH"] = os.pathsep.join(dict.fromkeys(
        [str(Path(trusted_git).parent), str(Path(trusted_gh).parent), "/usr/bin", "/bin"]
    ))
    try:
        if form == "--accepted-by":
            return _land_accepted(value, trusted_git, trusted_gh, out, err,
                                  keep=keep, close_out=close_out)
        context = _cleanup_context(trusted_git, trusted_gh, err)
        if isinstance(context, int):
            return context
        if form == "--cleanup":
            return _land_named_cleanup(context, value, out, err)
        return _land_sweep(context, confirm, out, err)
    finally:
        if previous_path is None:
            os.environ.pop("PATH", None)
        else:
            os.environ["PATH"] = previous_path


def _land_accepted(
    accepted_by: str | None, trusted_git: str, trusted_gh: str, out, err,
    *, keep: bool = False, close_out: bool = False,
) -> int:
    target = _merge_preconditions(accepted_by, trusted_git, trusted_gh, out, err,
                                  close_out=close_out)
    if isinstance(target, int):
        return target
    merged = _squash_merge(target, accepted_by, err)
    if merged is None:
        return 1
    merge_commit, title, body = merged
    out.write(f"Merged PR #{target.number} as {merge_commit[:7]}\n")
    if target.status not in {"", "valid"}:
        clause = missing_clause(missing_records(target.repo, target.change_id, target.status))
        out.write(f"loom: verification {target.status}{' ' + clause if clause else ''}; "
                  "merged anyway.\n")
    if _verify_merge(target, merge_commit, title, body, err) != 0:
        return 1
    return _sync_and_clean(target, out, err, keep=keep)


def _sync_and_clean(target: LandTarget, out, err, *, keep: bool = False) -> int:
    """After a verified merge: fast-forward the trunk, then clean up the
    invoking worktree's change (spec 'Which worktree path'), or, with
    `keep`, leave the worktree and both branches for a later `--cleanup`."""
    sync_trunk(target, out)
    if keep:
        # The keep record: common config, so every worktree's sweep sees it.
        value = date.today().isoformat()
        code, _stdout, detail = _git_run(
            target, target.repo, "config", f"branch.{target.branch}.loomKept", value
        )
        out.write(f"Kept worktree {target.repo} on branch {target.branch}; "
                  f"remove it later with: land --cleanup {target.branch}\n")
        if code != 0:
            return _cleanup_block(
                f"keep record not written: {detail}; run: "
                f"git config branch.{target.branch}.loomKept {value}", err)
        return 0
    return cleanup_change(target, out, err, worktree=target.repo)


REGENERABLE_DIRS = {".pytest_cache", ".mypy_cache", ".ruff_cache", ".venv", "node_modules"}


def _regenerable(path: str) -> bool:
    """An ignored path cleanup may delete: `.DS_Store`, a `.pyc` file (which
    covers `__pycache__/*.pyc`), or anything inside a cache directory."""
    parts = path.split("/")
    name = parts[-1]
    if name == ".DS_Store" or name.endswith(".pyc"):
        return True
    return any(part in REGENERABLE_DIRS for part in (parts if not name else parts[:-1]))


@dataclass(frozen=True)
class Worktree:
    path: Path
    branch: str | None  # the porcelain `branch` field, e.g. refs/heads/main


@dataclass(frozen=True)
class CleanupPlan:
    """What cleanup of one change would do, once every precondition held."""

    branch: str
    head: str
    main: Path
    anchor: Path
    worktree: Path | None  # linked worktree to remove
    in_main: bool  # the branch is checked out in the main worktree
    local: bool
    remote: bool


def _cleanup_block(reason: str, err) -> int:
    return report([("land.cleanup", reason)], err)


def _git_run(
    target: LandTarget, where: Path, *args: str, timeout: int = LAND_READ_TIMEOUT
) -> tuple[int | None, str, str]:
    """(returncode or None when it could not run, stdout, failure detail)."""
    try:
        result = run_land_external(
            [target.trusted_git, "-C", str(where), *args], timeout,
            cwd=where, env=target.env,
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        return None, "", f"{type(exc).__name__}: {exc}"
    detail = (result.stderr or result.stdout or f"exit {result.returncode}").strip()
    return result.returncode, result.stdout, detail


def _git_reason(detail: str, fallback: str) -> str:
    """git's last `fatal:`/`error:` line, never a hint line or one that
    suggests forcing or overriding; `fallback` when no such line remains."""
    lines = [
        line.strip() for line in detail.splitlines()
        if line.strip().startswith(("fatal:", "error:"))
        and not re.search(r"(^|\s|')-f\b|force|override|rebase|--no-ff", line, re.IGNORECASE)
    ]
    return lines[-1] if lines else fallback


def _worktrees(target: LandTarget, where: Path) -> tuple[list[Worktree], Path] | str:
    """(porcelain worktree entries, main worktree) or a failure reason."""
    code, stdout, detail = _git_run(target, where, "worktree", "list", "--porcelain", "-z")
    if code != 0:
        return f"cannot list worktrees: {detail}"
    entries: list[Worktree] = []
    path: Path | None = None
    branch: str | None = None
    for field in stdout.split("\0"):
        if field.startswith("worktree "):
            path, branch = Path(field[len("worktree "):]).resolve(), None
        elif field.startswith("branch "):
            branch = field[len("branch "):]
        elif not field and path is not None:
            entries.append(Worktree(path, branch))
            path = None
    code, stdout, detail = _git_run(
        target, where, "rev-parse", "--path-format=absolute", "--git-common-dir"
    )
    if code != 0:
        return f"cannot find the main worktree: {detail}"
    main = Path(stdout.strip()).resolve().parent
    if not entries or entries[0].path != main:
        return f"main worktree {main} is not the first worktree entry"
    return entries, main


def _tip(target: LandTarget, where: Path, ref: str) -> str | None | tuple[str]:
    """The ref's oid, None when absent, or a 1-tuple failure reason."""
    code, stdout, detail = _git_run(target, where, "rev-parse", "--verify", "--quiet", ref)
    if code == 0:
        return stdout.strip()
    if code == 1 and not stdout.strip():
        return None
    return (f"cannot read {ref}: {detail}",)


def _status_entries(target: LandTarget, where: Path, *extra: str) -> list[str] | str:
    code, stdout, detail = _git_run(target, where, "status", "--porcelain", "-z", *extra)
    if code != 0:
        return f"cannot read the status of {where}: {detail}"
    return [entry for entry in stdout.split("\0") if entry]


def sync_trunk(target: LandTarget, out) -> None:
    """Spec 'Trunk sync': fast-forward only; a skipped sync never stops cleanup."""
    trunk = target.base
    listed = _worktrees(target, target.repo)
    if isinstance(listed, str):
        out.write(f"trunk not updated: {listed}\n")
        return
    entries, main = listed
    checkout = next((e.path for e in entries if e.branch == f"refs/heads/{trunk}"), None)
    if checkout is not None:
        status = _status_entries(target, checkout)
        if isinstance(status, str):
            out.write(f"trunk not updated: {status}\n")
            return
        if status:
            out.write(f"trunk not updated: {checkout} has local changes\n")
            return
        where = checkout
        code, _stdout, detail = _git_run(
            target, checkout, "merge", "--ff-only", f"origin/{trunk}", timeout=LAND_WRITE_TIMEOUT
        )
    else:
        where = main
        code, _stdout, detail = _git_run(
            target, main, "fetch", "origin", f"{trunk}:{trunk}", timeout=LAND_WRITE_TIMEOUT
        )
    if code != 0:
        reason = detail if code is None else _git_reason(detail, "not a fast-forward")
        out.write(f"trunk not updated: {reason}\n")
        return
    tip = _tip(target, where, f"refs/heads/{trunk}")
    shown = tip[:7] if isinstance(tip, str) else "an unreadable tip"
    out.write(f"Trunk {trunk} fast-forwarded to {shown}\n")


def plan_cleanup(
    target: LandTarget, *, worktree: Path | None = None, fetch: bool = True
) -> CleanupPlan | str:
    """Spec 'Cleanup preconditions, per change', read-only apart from
    `git fetch --prune origin` (skip it with fetch=False when the caller has
    already fetched). `target.head` is the merged PR's headRefOid.

    `worktree` is the invoking worktree's own top-level path (`--accepted-by`);
    None looks the worktree up by exact equality of the porcelain branch field.
    Returns the plan, or the refusal reason."""
    branch, head, ref = target.branch, target.head, f"refs/heads/{target.branch}"
    where = target.repo
    try:
        view = run_land_external(
            [target.trusted_gh, "pr", "view", str(target.number), "--json", "state,headRefOid"],
            LAND_READ_TIMEOUT, cwd=where, env=target.env,
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        return f"PR state lookup could not run: {type(exc).__name__}: {exc}"
    if view.returncode != 0:
        return "PR state lookup failed: " + (
            view.stderr or view.stdout or f"exit {view.returncode}"
        ).strip()
    try:
        payload = json.loads(view.stdout)
        state = str(payload.get("state", "")).upper()
        pr_head = str(payload.get("headRefOid", ""))
    except (json.JSONDecodeError, AttributeError) as exc:
        return f"cannot decode PR state response: {exc}"
    if state != "MERGED":
        return f"PR #{target.number} is not merged ({state or 'UNKNOWN'})"
    if pr_head != head:
        return f"PR #{target.number} head {pr_head[:7]} is not {head[:7]}"

    if fetch:
        code, _stdout, detail = _git_run(
            target, where, "fetch", "--prune", "origin", timeout=LAND_WRITE_TIMEOUT
        )
        if code != 0:
            return f"cannot fetch origin: {detail}"
    local = _tip(target, where, ref)
    if isinstance(local, tuple):
        return local[0]
    if local is not None and local != head:
        return f"local branch tip {local[:7]} is not PR head {head[:7]}"
    remote = _tip(target, where, f"refs/remotes/origin/{branch}")
    if isinstance(remote, tuple):
        return remote[0]
    if remote is not None and remote != head:
        return f"remote branch tip {remote[:7]} is not PR head {head[:7]}"

    listed = _worktrees(target, where)
    if isinstance(listed, str):
        return listed
    entries, main = listed
    if worktree is not None:
        path = worktree.resolve()
        entry = next((e for e in entries if e.path == path), None)
        if entry is None or entry.branch != ref:
            return f"worktree {path} does not have {branch} checked out"
    else:
        entry = next((e for e in entries if e.branch == ref), None)
    trunk_checkout = next(
        (e.path for e in entries if e.branch == f"refs/heads/{target.base}"), None
    )
    in_main = entry is not None and entry.path == main
    if in_main:
        status = _status_entries(target, main)
        if isinstance(status, str):
            return status
        if status:
            return f"main worktree {main} has local changes"
        if trunk_checkout is not None:
            return f"trunk is checked out in {trunk_checkout}"
    elif entry is not None:
        # Explicit flags override status.showUntrackedFiles; `traditional` with
        # `all` lists each file inside an ignored directory individually.
        status = _status_entries(
            target, entry.path, "--ignored=traditional", "--untracked-files=all"
        )
        if isinstance(status, str):
            return status
        changed = [e for e in status if not e.startswith("!! ")]
        if changed:
            kind = "untracked" if all(e.startswith("?? ") for e in changed) else "modified"
            return f"worktree {entry.path} has {kind} files"
        # assume-unchanged (lowercase tag) and skip-worktree (S) edits are
        # invisible to status, and `git worktree remove` deletes them.
        code, stdout, detail = _git_run(target, entry.path, "ls-files", "-v", "-z")
        if code != 0:
            return f"cannot list the index of {entry.path}: {detail}"
        hidden = [e[2:] for e in stdout.split("\0")
                  if e[:1].islower() or e[:1] == "S"]
        if hidden:
            return f"worktree {entry.path} has files hidden from git status ({hidden[0]})"
        outside = sorted(e[3:] for e in status if e.startswith("!! ") and not _regenerable(e[3:]))
        if outside:
            return (f"worktree {entry.path} has ignored files outside the regenerable set: "
                    + ", ".join(outside))
    return CleanupPlan(
        branch=branch, head=head, main=main,
        anchor=trunk_checkout or main,
        worktree=entry.path if entry is not None and not in_main else None,
        in_main=in_main, local=local is not None, remote=remote is not None,
    )


def execute_cleanup(
    target: LandTarget, plan: CleanupPlan, out, err, *, label: str = "",
    announce_next: bool = True,
) -> int:
    """Spec 'Cleanup actions, in order', for a plan from `plan_cleanup`.
    `label` prefixes each refusal reason (the sweep names the branch);
    `announce_next=False` leaves the `next:` line to the caller."""
    branch, anchor = plan.branch, plan.anchor
    removed = False

    def labelled_block(reason: str, err) -> int:
        return report([("land.cleanup", label + reason)], err)

    def finish(code: int) -> int:
        if removed and announce_next:
            quoted = str(anchor).replace("'", "'\\''")
            out.write(f"next: cd '{quoted}'\n")
        return code

    if plan.worktree is not None:
        try:
            cwd = Path.cwd().resolve()
        except OSError:
            cwd = None
        if cwd is None or cwd == plan.worktree or plan.worktree in cwd.parents:
            os.chdir(anchor)
        code, _stdout, detail = _git_run(
            target, anchor, "worktree", "remove", str(plan.worktree), timeout=LAND_WRITE_TIMEOUT
        )
        if code is not None and code != 0 and _status_entries(target, plan.worktree) == []:
            # git refused before deleting anything (for example a locked
            # worktree): name its error line, never its force/override hint.
            reason = _git_reason(detail, f"exit {code}")
            return labelled_block(
                f"git refused to remove worktree {plan.worktree}: {reason}", err
            )
        if code != 0:
            return labelled_block(
                f"worktree removal interrupted at {plan.worktree}; "
                "run git worktree prune after checking the directory", err,
            )
        out.write(f"Removed worktree {plan.worktree}\n")
        removed = True
    elif plan.in_main:
        code, _stdout, detail = _git_run(target, plan.main, "switch", target.base)
        if code != 0:
            return labelled_block(f"cannot switch {plan.main} to {target.base}: {detail}", err)

    if plan.local:
        code, _stdout, detail = _git_run(
            target, anchor, "update-ref", "-d", f"refs/heads/{branch}", plan.head
        )
        if code != 0:
            return finish(labelled_block(f"local branch {branch} not deleted: {detail}", err))
        out.write(f"Deleted local branch {branch}\n")
    # Also clears a keep record left without a local branch. An absent
    # section exits non-zero; that is the state we want.
    _git_run(target, anchor, "config", "--remove-section", f"branch.{branch}")

    if plan.remote:
        code, _stdout, detail = _git_run(
            target, anchor, "push", f"--force-with-lease=refs/heads/{branch}:{plan.head}",
            "origin", f":refs/heads/{branch}", timeout=LAND_WRITE_TIMEOUT,
        )
        if code != 0:
            return finish(labelled_block(f"remote branch {branch} not deleted: {detail}", err))
        out.write(f"Deleted remote branch {branch}\n")
    else:
        out.write("remote branch already deleted\n")
    return finish(0)


def cleanup_change(
    target: LandTarget, out, err, *, worktree: Path | None = None, fetch: bool = True
) -> int:
    """Check every precondition, then remove the change's worktree and refs.
    Exit 1 with `BLOCK land.cleanup` and nothing removed on any refusal."""
    plan = plan_cleanup(target, worktree=worktree, fetch=fetch)
    if isinstance(plan, str):
        return _cleanup_block(plan, err)
    return execute_cleanup(target, plan, out, err)


SWEEP_PR_LIMIT = 1000


def _cleanup_context(trusted_git: str, trusted_gh: str, err) -> LandTarget | int:
    """Repository, identity, environment and trunk for `--cleanup`/`--sweep`;
    branch, head and number are filled in per change."""
    try:
        repo = repo_root(Path.cwd()).resolve()
    except UsageError as exc:
        return _cleanup_block(str(exc), err)
    origin_urls = (git_maybe(repo, "config", "--get-all", "remote.origin.url") or "").splitlines()
    if len(origin_urls) != 1:
        return _cleanup_block("literal origin must have exactly one fetch URL", err)
    if git_maybe(repo, "config", "--get-regexp", PUBLISH_REDIRECT_CONFIG):
        return _cleanup_block(
            "origin redirection, transport, remote executable, pushurl, insteadOf, "
            "sshCommand, or proxy configuration must be removed", err,
        )
    identity = github_repo_from_origin(repo)
    if not identity:
        return _cleanup_block("literal origin is not a supported GitHub repository URL", err)
    env = _publish_env(identity, repo, (trusted_git, trusted_gh))
    base_result = _read(
        [trusted_gh, "repo", "view", identity, "--json", "defaultBranchRef",
         "--jq", ".defaultBranchRef.name"],
        "default branch lookup", repo=repo, env=env, err=err, rule="land.cleanup",
    )
    if base_result is None:
        return 1
    base = base_result.stdout.strip()
    if not base or not git_ok(repo, "check-ref-format", "--branch", base):
        return _cleanup_block("origin default branch is missing or unsafe", err)
    return LandTarget(repo, "", "", base, identity, 0, trusted_git, trusted_gh, env)


def _merged_prs(context: LandTarget, err, *extra: str) -> list[dict] | None:
    """`gh pr list --state merged` rows, or None after a reported block."""
    result = _read(
        [context.trusted_gh, "pr", "list", "--state", "merged", *extra],
        "merged PR lookup", repo=context.repo, env=context.env, err=err, rule="land.cleanup",
    )
    if result is None:
        return None
    try:
        rows = json.loads(result.stdout)
        if not isinstance(rows, list):
            raise ValueError("not a list")
        return [{"number": int(row["number"]), "headRefOid": str(row["headRefOid"]),
                 "headRefName": str(row.get("headRefName", ""))} for row in rows]
    except (json.JSONDecodeError, KeyError, TypeError, ValueError, AttributeError) as exc:
        _cleanup_block(f"cannot decode merged PR response: {exc}", err)
        return None


def _fetch_prune(context: LandTarget, err) -> int:
    code, _stdout, detail = _git_run(
        context, context.repo, "fetch", "--prune", "origin", timeout=LAND_WRITE_TIMEOUT
    )
    return 0 if code == 0 else _cleanup_block(f"cannot fetch origin: {detail}", err)


def _branch_tips(context: LandTarget, branch: str) -> tuple[set[str], str | None]:
    """(existing local and remote tips of branch, failure reason)."""
    tips: set[str] = set()
    for ref in (f"refs/heads/{branch}", f"refs/remotes/origin/{branch}"):
        tip = _tip(context, context.repo, ref)
        if isinstance(tip, tuple):
            return set(), tip[0]
        if tip is not None:
            tips.add(tip)
    return tips, None


def _land_named_cleanup(context: LandTarget, branch: str, out, err) -> int:
    """Spec 'Named cleanup': never merges and never syncs the trunk."""
    if branch == context.base or not git_ok(context.repo, "check-ref-format", "--branch", branch):
        return _cleanup_block(f"{branch} is not a change branch", err)
    prs = _merged_prs(context, err, "--head", branch, "--json", "number,headRefOid,mergedAt")
    if prs is None:
        return 1
    if not prs:
        return _cleanup_block(f"no merged PR for {branch}", err)
    if _fetch_prune(context, err) != 0:
        return 1
    if len(prs) > 1:
        tips, failure = _branch_tips(context, branch)
        if failure:
            return _cleanup_block(failure, err)
        prs = [pr for pr in prs if pr["headRefOid"] in tips]
        if not prs:
            return _cleanup_block(
                f"no merged PR for {branch} has its local or remote tip as head", err
            )
    pr = prs[0]
    target = _change_target(context, branch, pr)
    plan = plan_cleanup(target, fetch=False)
    if isinstance(plan, str):
        return _cleanup_block(plan, err)
    if plan.worktree is not None:
        out.write(f"Worktree for {branch}: {plan.worktree}\n")
    return execute_cleanup(target, plan, out, err)


def _change_target(context: LandTarget, branch: str, pr: dict) -> LandTarget:
    return LandTarget(
        context.repo, pr["headRefOid"], branch, context.base, context.identity,
        pr["number"], context.trusted_git, context.trusted_gh, context.env,
    )


def _sweep_list(
    context: LandTarget, err
) -> tuple[list[str], list[tuple[LandTarget, CleanupPlan]], bool] | int:
    """Spec 'Sweep', read-only apart from one `git fetch --prune origin`:
    (output lines, removable changes, PR list truncated) or an exit code."""
    if _fetch_prune(context, err) != 0:
        return 1
    code, stdout, detail = _git_run(
        context, context.repo, "for-each-ref", "--format=%(refname)",
        "refs/heads", "refs/remotes/origin",
    )
    if code != 0:
        return _cleanup_block(f"cannot list branches: {detail}", err)
    branches: set[str] = set()
    for ref in stdout.splitlines():
        for prefix in ("refs/heads/", "refs/remotes/origin/"):
            if ref.startswith(prefix):
                branches.add(ref[len(prefix):])
    branches.discard(context.base)
    branches.discard("HEAD")
    prs = _merged_prs(
        context, err, "--json", "number,headRefName,headRefOid", "--limit", str(SWEEP_PR_LIMIT)
    )
    if prs is None:
        return 1
    invoking = current_branch(context.repo)
    # The key's presence is the record, whatever its value. `git branch -m`
    # moves the record to the new name, so a kept change is also recognised
    # by its PR head being the tip of a local branch that carries a record.
    _code, records, _detail = _git_run(
        context, context.repo, "config", "--get-regexp", r"^branch\..*\.loomkept$"
    )
    kept_branches: set[str] = set()
    kept_tips: set[str] = set()
    for record in records.splitlines():
        key = record.split(" ", 1)[0]
        if key.lower().startswith("branch.") and key.lower().endswith(".loomkept"):
            name = key[len("branch."):-len(".loomkept")]
            kept_branches.add(name)
            tip = _tip(context, context.repo, f"refs/heads/{name}")
            if isinstance(tip, str):
                kept_tips.add(tip)

    lines: list[str] = []
    removable: list[tuple[LandTarget, CleanupPlan]] = []
    for branch in sorted(branches):
        tips, failure = _branch_tips(context, branch)
        if failure:
            lines.append(f"skip {branch} — {failure}")
            continue
        pr = next((pr for pr in prs
                   if pr["headRefName"] == branch and pr["headRefOid"] in tips), None)
        if pr is None:
            continue
        kept = branch in kept_branches or pr["headRefOid"] in kept_tips
        if branch == invoking and not kept:
            lines.append(f"skip {branch} — current working directory")
            continue
        target = _change_target(context, branch, pr)
        plan = plan_cleanup(target, fetch=False)
        if isinstance(plan, str):
            where = plan
        elif plan.worktree is not None:
            where = f"worktree {plan.worktree}"
        elif plan.in_main:
            where = f"main worktree {plan.main} switches to {context.base}"
        else:
            where = "no worktree"
        if kept:
            once = " once that is resolved" if isinstance(plan, str) else ""
            lines.append(f"kept {branch} — {where}; remove with: land --cleanup {branch}{once}")
            continue
        if isinstance(plan, str):
            lines.append(f"skip {branch} — {plan}")
            continue
        lines.append(
            f"remove {branch} {plan.head[:7]} — {where}, "
            f"{'local' if plan.local else 'no local'}, {'remote' if plan.remote else 'no remote'}"
        )
        removable.append((target, plan))
    return lines, removable, len(prs) >= SWEEP_PR_LIMIT


def sweep_token(lines: list[str]) -> str:
    """First 12 hex digits of SHA-256 over the sorted `remove` lines."""
    removes = sorted(line for line in lines if line.startswith("remove "))
    return hashlib.sha256("\n".join(removes).encode("utf-8")).hexdigest()[:12]


def _land_sweep(context: LandTarget, confirm: str | None, out, err) -> int:
    listed = _sweep_list(context, err)
    if isinstance(listed, int):
        return listed
    lines, removable, truncated = listed
    token = sweep_token(lines)

    if confirm is None:
        for line in lines:
            out.write(line + "\n")
        if truncated:
            out.write(f"only the latest {SWEEP_PR_LIMIT} merged PRs were checked; "
                      "older merged PRs were not examined\n")
        if not removable:
            out.write("No merged changes to clean up\n")
        else:
            out.write(f"confirm with: land --sweep --confirm {token}\n")
            write_suggestion("Review the listed removals and obtain approval before deliberately using the printed confirmation token; listing does not authorize cleanup.", err)
        return 0

    if confirm != token or not removable:
        return _cleanup_block(
            "the sweep list differs from the one confirmed; run land --sweep again", err
        )
    refused = False
    anchor: Path | None = None
    for target, plan in removable:
        # Earlier removals take time: re-check read-only right before this one.
        current = plan_cleanup(target, fetch=False)
        if current != plan:
            reason = current if isinstance(current, str) else "state changed since confirmation"
            _cleanup_block(f"{plan.branch}: {reason}", err)
            refused = True
            continue
        code = execute_cleanup(
            target, plan, out, err, label=f"{plan.branch}: ", announce_next=False
        )
        refused = refused or code != 0
        if plan.worktree is not None and not plan.worktree.exists():
            anchor = plan.anchor
    if anchor is not None:
        quoted = str(anchor).replace("'", "'\\''")
        out.write(f"next: cd '{quoted}'\n")
    return 1 if refused else 0


def _normalized(text: str) -> str:
    return " ".join(text.split())


def _acceptance_line(repo: Path, change_id: str, accepted_by: str, head: str) -> str:
    """`Accepted-by: <name> <date>`, citing the acceptance test report blob when one
    is committed at the candidate `head`."""
    line = f"Accepted-by: {accepted_by} {date.today().isoformat()}"
    if change_id:
        report_rel = artifact_path(
            load_manifest(), "acceptance-test-report", change_id, repo
        ).relative_to(repo)
        blob = git_maybe(repo, "rev-parse", "--verify", "--quiet", f"{head}:{report_rel}")
        if blob:
            line += f" (acceptance-test-report {blob[:7]})"
    return line


def _live_title_body(
    number: int, *, trusted_gh: str, repo: Path, env: dict[str, str], err
) -> tuple[str, str] | None:
    """(title, body) of the live PR, or None after a reported block."""
    view = _read(
        [trusted_gh, "pr", "view", str(number), "--json", "title,body"],
        "PR title and body lookup", repo=repo, env=env, err=err,
    )
    if view is None:
        return None
    try:
        payload = json.loads(view.stdout)
        return str(payload["title"]), str(payload.get("body") or "")
    except (json.JSONDecodeError, KeyError, TypeError, AttributeError) as exc:
        _block(f"cannot decode PR title and body: {exc}", err)
        return None


def _merged_state(target: LandTarget, err) -> tuple[str, str] | None:
    """(state, mergeCommit oid) from GitHub, or None after a reported block."""
    result = _read(
        [target.trusted_gh, "pr", "view", str(target.number), "--json", "state,mergeCommit"],
        "PR state lookup", repo=target.repo, env=target.env, err=err,
    )
    if result is None:
        return None
    try:
        payload = json.loads(result.stdout)
        commit = payload.get("mergeCommit") or {}
        return str(payload.get("state", "")).upper(), str(commit.get("oid", ""))
    except (json.JSONDecodeError, AttributeError) as exc:
        _block(f"cannot decode PR state response: {exc}", err)
        return None


def _squash_merge(
    target: LandTarget, accepted_by: str, err
) -> tuple[str, str, str] | None:
    """Spec 'Merge command': squash with the PR title and body; returns
    (merge commit oid, title, body) once GitHub reports the PR merged."""
    live = _live_title_body(target.number, trusted_gh=target.trusted_gh,
                            repo=target.repo, env=target.env, err=err)
    if live is None:
        return None
    title, body = live
    # The body squashed is the body checked before the checks were read.
    if body != target.body:
        _block("PR body changed after it was checked; run land again", err)
        return None
    # What was verified is the candidate commit on its branch; a checkout
    # that moved since then merges content nobody checked.
    if _head_and_branch(target.repo) != (target.head, target.branch):
        _block(f"HEAD or branch changed after land selected {target.head[:7]} on "
               f"{target.branch}; run land again", err)
        return None
    acceptance = _acceptance_line(target.repo, target.change_id, accepted_by, target.head)
    message = f"{body.rstrip()}\n\n{acceptance}\n"

    with tempfile.TemporaryDirectory(prefix="loom-land-") as message_dir:
        body_file = Path(message_dir) / "squash-body.md"
        body_file.write_text(message, encoding="utf-8")
        body_file.chmod(0o600)
        try:
            result = run_land_external(
                [target.trusted_gh, "pr", "merge", str(target.number), "--squash",
                 "--match-head-commit", target.head,
                 "--subject", f"{title} (#{target.number})",
                 "--body-file", str(body_file)],
                LAND_WRITE_TIMEOUT, cwd=target.repo, env=target.env,
            )
            detail = "" if result.returncode == 0 else (
                result.stderr or result.stdout or f"exit {result.returncode}"
            ).strip()
        except (OSError, subprocess.TimeoutExpired) as exc:
            detail = f"{type(exc).__name__}: {exc}"

    # A failed or timed-out command may still have merged: re-read up to 60s.
    state = ""
    for attempt in range(LAND_MERGE_STATE_WAITS + 1):
        observed = _merged_state(target, err)
        if observed is None:
            return None
        state, oid = observed
        if state == "MERGED" and oid:
            return oid, title, body
        if attempt < LAND_MERGE_STATE_WAITS:
            wait_land_interval(PUBLISH_CI_POLL_SECONDS)
    if not detail:
        detail = f"PR #{target.number} is {state or 'UNKNOWN'}"
    _block(f"merge not performed: {detail}", err)
    return None


def _verify_merge(
    target: LandTarget, merge_commit: str, title: str, body: str, err
) -> int:
    """Spec 'Verification': the squash commit carries the PR title and body."""
    def verify_block(reason: str) -> int:
        return _block(reason, err, rule="land.verify")

    try:
        fetched = run_land_external(
            [target.trusted_git, "fetch", "origin", target.base],
            LAND_WRITE_TIMEOUT, cwd=target.repo, env=target.env,
        )
        if fetched.returncode != 0:
            detail = (fetched.stderr or fetched.stdout or f"exit {fetched.returncode}").strip()
            return verify_block(f"cannot fetch origin {target.base}: {detail}")
        commit = run_land_external(
            [target.trusted_git, "cat-file", "commit", merge_commit],
            LAND_READ_TIMEOUT, cwd=target.repo, env=target.env,
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        return verify_block(f"cannot read the squash commit: {type(exc).__name__}: {exc}")
    if commit.returncode != 0:
        detail = (commit.stderr or commit.stdout or f"exit {commit.returncode}").strip()
        return verify_block(f"cannot read the squash commit: {detail}")

    _header, _sep, message = commit.stdout.partition("\n\n")
    normalized = _normalized(message)
    first_line = _normalized(message.split("\n", 1)[0])
    if not first_line.startswith(_normalized(title)):
        return verify_block("squash commit lacks the PR title")
    if _normalized(body) not in normalized:
        return verify_block("squash commit lacks the PR body")
    return 0


def _head_and_branch(repo: Path) -> tuple[str | None, str | None]:
    """HEAD's commit and its branch from one `git rev-parse`, so the pair
    names one state of the checkout; the branch is None when detached."""
    pair = git_maybe(repo, "rev-parse", "HEAD", "--symbolic-full-name", "HEAD")
    lines = (pair or "").splitlines()
    if len(lines) != 2:
        return None, None
    prefix = "refs/heads/"
    return lines[0], (lines[1][len(prefix):] if lines[1].startswith(prefix) else None)


def _origin_context(
    repo: Path, branch: str, trusted_git: str, trusted_gh: str, err
) -> tuple[str, dict[str, str]] | int:
    """The origin's GitHub identity and the environment land calls it with."""
    _origin_url, origin_error = _publish_origin_state(repo, branch)
    if origin_error:
        return _block(origin_error, err)
    identity = github_repo_from_origin(repo)
    if not identity:
        return _block("literal origin is not a supported GitHub repository URL", err)
    return identity, _publish_env(identity, repo, (trusted_git, trusted_gh))


def _default_branch(
    repo: Path, branch: str, identity: str, env: dict[str, str], trusted_gh: str, err
) -> str | int:
    """The origin's default branch, which the PR must target."""
    base_result = _read(
        [trusted_gh, "repo", "view", identity, "--json", "defaultBranchRef",
         "--jq", ".defaultBranchRef.name"],
        "default branch lookup", repo=repo, env=env, err=err,
    )
    if base_result is None:
        return 1
    base = base_result.stdout.strip()
    if not base or base == branch or not git_ok(repo, "check-ref-format", "--branch", base):
        return _block("origin default branch is missing, unsafe, or equals the head branch", err)
    return base


def _remote_context(
    repo: Path, branch: str, trusted_git: str, trusted_gh: str, err
) -> tuple[str, dict[str, str], str] | int:
    """The origin's identity, environment and default branch, looked up
    before identification only when no local trunk ref resolves."""
    origin = _origin_context(repo, branch, trusted_git, trusted_gh, err)
    if isinstance(origin, int):
        return origin
    identity, env = origin
    base = _default_branch(repo, branch, identity, env, trusted_gh, err)
    if isinstance(base, int):
        return base
    return identity, env, base


def _trunk_refs(default: str | None) -> list[str]:
    """Every trunk ref land knows, most specific first: the origin's default
    branch once looked up, its local `origin/HEAD` record, then the usual
    names `branch_base` tries."""
    named = [f"origin/{default}", default] if default else []
    return [*named, "origin/HEAD", *REOPEN_TRUNK_CANDIDATES]


def _candidate_fork(
    repo: Path, head: str, branch: str, default: str | None = None
) -> tuple[str | None, str | None]:
    """The trunk commit the candidate `head` grew from, or why there is none.

    Resolved from `head` and the trunk refs, never from the checkout's HEAD,
    so the change's delta is the candidate's committed delta. On the trunk,
    or where no trunk resolves, the delta is empty or unknown and land refuses
    as `branch_base` does for every other recomputed rule."""
    if branch in TRUNK_BRANCH_NAMES or branch == default:
        return None, (f"cannot identify the change on the trunk branch {branch!r}: "
                      f"its branch diff is empty; {ON_A_BRANCH}")
    for trunk in _trunk_refs(default):
        fork = git_maybe(repo, "merge-base", head, trunk)
        if fork:
            return fork, None
    tried = ", ".join(_trunk_refs(default))
    return None, (f"cannot identify the change on branch {branch!r}: no trunk ref "
                  f"({tried}) shares history with {head[:7]}; fetch the origin's "
                  f"default branch and run land again")


def _accepted_names(repo: Path, change_id: str, head: str) -> tuple[set[str], str | None]:
    """Names that may accept: the originator of the intent committed at the
    candidate `head`, and the authorizer in its `publication:` line."""
    intent_rel = artifact_path(load_manifest(), "intent", change_id, repo).relative_to(repo)
    try:
        committed = git_text(repo, "show", f"{head}:{intent_rel}")
    except UsageError:
        return set(), f"the change's intent is not committed at {head[:7]}"
    front, _sections = parse_document(committed)
    names = set()
    if front.get("originator", "").strip():
        names.add(front["originator"].strip())
    match = re.fullmatch(
        r"automatic — authorized \d{4}-\d{2}-\d{2} by (\S(?:.*\S)?)",
        front.get("publication", ""),
    )
    if match:
        names.add(match.group(1))
    return names, None


def _read(argv: list[str], what: str, *, repo: Path, env: dict[str, str], err,
          rule: str = "land.merge"):
    try:
        result = run_land_external(argv, LAND_READ_TIMEOUT, cwd=repo, env=env)
    except (OSError, subprocess.TimeoutExpired) as exc:
        _block(f"{what} could not run: {type(exc).__name__}: {exc}", err,
               "Inspect gh authentication, permissions and diagnostics; "
               "retry land without switching merge routes.", rule=rule)
        return None
    if result.returncode != 0:
        detail = (result.stderr or result.stdout or f"exit {result.returncode}").strip()
        _block(f"{what} failed: {detail}", err,
               "Inspect gh authentication, permissions and diagnostics; "
               "retry land without switching merge routes.", rule=rule)
        return None
    return result


CLOSE_OUT_NEXT = (
    "Obtain missing or stale verification through closing-review; otherwise stop the "
    "close-out before the merge, report this blocker and ask the maintainer the "
    "acceptance question about it; never merge outside land."
)
ACCEPTANCE_SKIP_LINE = re.compile(
    r"^skipped-by-instruction: acceptance-test \d{4}-\d{2}-\d{2}$", re.MULTILINE
)


def _acceptance_skip_recorded(repo: Path, change_id: str, head: str, fork: str) -> bool:
    """A committed instruction to skip the acceptance test (plan Risks or
    intent Constraints), or a readable delta the review policy skips it for."""
    manifest = load_manifest()
    for artifact, section in (("plan", "Risks"), ("intent", "Constraints")):
        text = artifact_text(manifest, artifact, change_id, repo, commit=head)
        if text is None:
            continue
        _front, sections = parse_document("\n".join(prose_lines(text)))
        if ACCEPTANCE_SKIP_LINE.search(sections.get(section, "")):
            return True
    return "acceptance-test" in auto_skipped_steps(repo, change_id, head, base_sha=fork)


def _close_out_blocker(
    repo: Path, change_id: str, head: str, fork: str, status: str
) -> str | None:
    """Why a close-out may not merge, recomputed from recorded facts in the
    committed tree at `head` and its delta from `fork`, or None. The report's
    Markdown is never read here."""
    if status != "valid":
        return f"verification {status or 'not computed'}"
    manifest = load_manifest()
    if artifact_text(manifest, "acceptance-test-report", change_id, repo, commit=head) is None:
        # Nothing recorded tells a report omitted as mechanically settled from
        # a missing one, so only the maintainer can accept either.
        if not _acceptance_skip_recorded(repo, change_id, head, fork):
            return "no acceptance report and no recorded skip"
    else:
        # A `valid` status means the attestation parsed and its statuses match the report.
        attestation = json.loads(artifact_text(manifest, "attestation", change_id, repo,
                                               commit=head))
        statuses = attestation.get("acceptance_status")
        if not statuses:
            return "the attestation records no Acceptance status"
        for row in statuses:
            if row["status"] != "works":
                return f"Acceptance {row['acceptance']} is recorded {row['status']}, not works"
    spec = artifact_text(manifest, "spec", change_id, repo, commit=head)
    # Finalize records no status for a UI flow, so only the maintainer can accept one.
    if spec is not None and flow_lines(parse_document(spec)[1].get("UI flows", "")):
        return "the spec defines a UI flow, which no recorded status covers; the maintainer must accept"
    return None


def _merge_preconditions(
    accepted_by: str | None, trusted_git: str, trusted_gh: str, out, err,
    *, close_out: bool = False,
) -> LandTarget | int:
    """Spec 'Merge preconditions, in order'; every refusal is land.merge.
    With `close_out`, unpassed verification refuses before any remote call
    other than the default-branch lookup `_candidate_fork` needs when no
    local trunk ref resolves."""
    if not accepted_by:
        return _block(ACCEPTANCE_NOT_RECORDED, err)
    try:
        repo = repo_root(Path.cwd()).resolve()
    except UsageError as exc:
        return _block(str(exc), err)

    # The candidate commit and branch, read once by one git process. The
    # change is identified, and its attestation found and validated, in the
    # committed delta from `fork` to that commit; the intent, attestation,
    # report and spec are read from its tree. The merge call carries
    # --match-head-commit for it, after the guard re-reads the same pair.
    head, branch = _head_and_branch(repo)
    if not head or not branch or not git_ok(repo, "check-ref-format", "--branch", branch):
        return _block("land requires a safe current symbolic branch and HEAD", err)
    fork, fork_error = _candidate_fork(repo, head, branch)
    remote: tuple[str, dict[str, str], str] | None = None
    if fork_error:
        # No local trunk ref: ask the origin for its default branch and retry.
        looked_up = _remote_context(repo, branch, trusted_git, trusted_gh, err)
        if isinstance(looked_up, int):
            return looked_up
        remote = looked_up
        fork, fork_error = _candidate_fork(repo, head, branch, remote[2])
    if fork_error:
        return report([("land.merge", fork_error)], err)

    # (1) the change, from the branch name or its one intent; no attestation needed
    change_id, identify_error = identify_change(repo, base=fork, head=head, branch=branch)
    if identify_error:
        # Identification errors already include their precise rename/commit remedy.
        return report([("land.merge", identify_error)], err)

    # (2) acceptance
    names, intent_error = _accepted_names(repo, change_id, head)
    if intent_error:
        return _block(intent_error, err)
    if accepted_by not in names:
        return _block(ACCEPTANCE_NOT_RECORDED, err)

    if remote is None:
        origin = _origin_context(repo, branch, trusted_git, trusted_gh, err)
        if isinstance(origin, int):
            return origin
        identity, env = origin
    else:
        identity, env, _default = remote

    # Disclosed after the merge, never refused (spec 'Skipping'), except that
    # a close-out request, which no one has read a report for, refuses it.
    # Verified, and merged with --match-head-commit, at the one candidate commit.
    status = verification_status(repo, change_id, base=fork, head=head)
    if close_out:
        blocker = _close_out_blocker(repo, change_id, head, fork, status)
        if blocker:
            return _block(f"close-out refused: {blocker}", err, CLOSE_OUT_NEXT)

    # (3) exactly one open PR for this branch against the default base
    if remote is None:
        base = _default_branch(repo, branch, identity, env, trusted_gh, err)
        if isinstance(base, int):
            return base
    else:
        base = remote[2]
    host, owner, name = identity.split("/", 2)
    pulls_endpoint = (
        f"repos/{quote(owner, safe='')}/{quote(name, safe='')}/pulls"
        f"?state=open&head={quote(f'{owner}:{branch}', safe='')}"
    )
    list_result = _read(
        [trusted_gh, "api", "--hostname", host, pulls_endpoint],
        "open PR lookup", repo=repo, env=env, err=err,
    )
    if list_result is None:
        return 1
    try:
        candidates = json.loads(list_result.stdout)
    except json.JSONDecodeError as exc:
        return _block(f"cannot decode open PR response: {exc}", err)
    if not isinstance(candidates, list):
        return _block("open PR response is not a list", err)
    expected_repo = f"{owner}/{name}".casefold()
    matching = []
    for candidate in candidates:
        try:
            if (
                candidate["base"]["ref"] == base
                and candidate["base"]["repo"]["full_name"].casefold() == expected_repo
                and candidate["head"]["repo"]["full_name"].casefold() == expected_repo
            ):
                matching.append((int(candidate["number"]), str(candidate["head"]["sha"])))
        except (KeyError, TypeError, ValueError, AttributeError):
            return _block("open PR response has an unreadable pull request", err)
    if not matching:
        return _block(f"no open PR for {branch} against {base}; run open-pr again", err)
    if len(matching) > 1:
        return _block(f"multiple open PRs for {branch} against {base}", err)
    number, pr_head = matching[0]
    if pr_head != head:
        return _block(
            f"PR #{number} head {pr_head[:7]} is not HEAD {head[:7]}; run open-pr again", err
        )

    # The live body is the one squashed, so it is checked first: a missing
    # heading also fails the floor check and blocks the merge state, and
    # only this names the heading.
    live = _live_title_body(number, trusted_gh=trusted_gh, repo=repo, env=env, err=err)
    if live is None:
        return 1
    body = live[1]
    fault = validate_contextual_pr_body(body)
    if fault:
        return _block(fault if fault.startswith("PR body") else f"PR body {fault}", err)

    # (4) every check, not only required ones
    if _observe_all_checks(number, trusted_gh=trusted_gh, repo=repo, env=env,
                           out=out, err=err) != 0:
        return 1

    # (5) GitHub's merge state
    if _await_mergeable(number, trusted_gh=trusted_gh, repo=repo, env=env, err=err) != 0:
        return 1

    return LandTarget(repo, head, branch, base, identity, number, trusted_git, trusted_gh, env,
                      change_id, status, body)


def _observe_all_checks(
    number: int, *, trusted_gh: str, repo: Path, env: dict[str, str], out, err
) -> int:
    pending_waits = registration_waits = 0
    announced = False
    while True:
        try:
            response = run_land_external(
                [trusted_gh, "pr", "checks", str(number), "--json", "name,state,bucket"],
                LAND_READ_TIMEOUT, cwd=repo, env=env,
            )
        except (OSError, subprocess.TimeoutExpired) as exc:
            return _block(
                f"checks could not be observed: {type(exc).__name__}: {exc}", err,
                "Inspect gh authentication, permissions and diagnostics; retry land without switching merge routes.",
            )
        observed = classify_checks(response, required=False)
        if observed.state == "empty":
            if registration_waits >= PUBLISH_CI_REGISTRATION_WAITS:
                out.write(f"No checks registered on PR #{number}\n")
                return 0
            registration_waits += 1
        elif observed.state == "pending":
            if pending_waits >= PUBLISH_CI_PENDING_WAITS:
                return _block(
                    f"checks on PR #{number} still pending after 60 minutes: "
                    + ", ".join(name for name, _ in observed.issues), err, observed.next,
                )
            if not announced:
                out.write(f"Waiting for checks on PR #{number}\n")
                announced = True
            pending_waits += 1
        elif observed.state == "passed":
            out.write(f"All checks registered on PR #{number} passed\n")
            return 0
        elif observed.issues:
            code = report([("land.merge", f"check {name}: {state}; next: {observed.next}")
                           for name, state in observed.issues], err)
            return code
        else:
            reason = (f"checks on PR #{number} could not be observed"
                      if observed.reason == "could not be observed"
                      else "checks " + observed.reason)
            return _block(reason, err, observed.next)
        wait_land_interval(PUBLISH_CI_POLL_SECONDS)


def _await_mergeable(
    number: int, *, trusted_gh: str, repo: Path, env: dict[str, str], err
) -> int:
    status = mergeable = ""
    for attempt in range(LAND_MERGE_STATE_WAITS + 1):
        result = _read(
            [trusted_gh, "pr", "view", str(number), "--json", "mergeable,mergeStateStatus"],
            "merge state lookup", repo=repo, env=env, err=err,
        )
        if result is None:
            return 1
        try:
            payload = json.loads(result.stdout)
            mergeable = str(payload.get("mergeable", "")).upper()
            status = str(payload.get("mergeStateStatus", "")).upper()
        except (json.JSONDecodeError, AttributeError) as exc:
            return _block(f"cannot decode merge state response: {exc}", err)
        if status in BLOCKING_MERGE_STATES:
            return _block(f"PR #{number} is {status}", err)
        if mergeable == "CONFLICTING":
            return _block(f"PR #{number} is {status or mergeable}", err)
        if mergeable == "MERGEABLE" and status not in {"", "UNKNOWN"}:
            return 0
        if attempt < LAND_MERGE_STATE_WAITS:
            wait_land_interval(PUBLISH_CI_POLL_SECONDS)
    return _block(f"PR #{number} is {status or mergeable or 'UNKNOWN'}", err)
