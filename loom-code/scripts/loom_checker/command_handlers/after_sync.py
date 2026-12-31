"""`finalize-review --after-sync`: keep a committed review across a trunk sync.

`finalize.py` dispatches here. The committed record keeps every original
field; only its `trunk_sync` key is written, and only after the reviewed
change is shown to be unchanged, the combined content passed the package suite
and an independent agent's check of it is complete.
"""
from __future__ import annotations

from loom_checker.attestation import TRUNK_SYNC
from loom_checker.attestation import kept_review
from loom_checker.attestation import trunk_check_problems
from loom_checker.attestation import validate_attestation
from loom_checker.command_handlers.finalize import _package_command
from loom_checker.command_handlers.finalize import _read_review_input
from loom_checker.command_handlers.finalize import _write_json
from loom_checker.command_handlers.finalize import run_work
from loom_checker.command_handlers.finalize import stable_tree_problems
from loom_checker.command_handlers.finalize import suite_work
from loom_checker.digest import functional_content_digest
from loom_checker.helpers import GIT_TIMEOUT
from loom_checker.helpers import artifact_path
from loom_checker.helpers import artifact_text
from loom_checker.helpers import dirty_tree_reason
from loom_checker.helpers import git_text
from loom_checker.helpers import load_manifest
from loom_checker.helpers import show_text
from loom_checker.review_model import private_name_failure, published_name
from git_exec import run_git
from pathlib import Path
import json


RULE = "finalize.trunk-sync"


def finalize_after_sync(
    repo: Path, change_id: str, rest: list[str], out, err,
) -> list[tuple[str, str]]:
    """Record the reuse, or with `--check` only say whether it is possible.

    Returns the findings that refuse it; the committed record is untouched then.
    """
    if rest == ["--check"]:
        return _check(repo, change_id, out)
    return _record(repo, change_id, _read_review_input(rest), out, err)


def _committed_review(
    repo: Path, change_id: str, head_sha: str, manifest: dict,
) -> tuple[dict, tuple[str, str] | None, list[tuple[str, str]]]:
    """(the original record, its reviewed and trunk commits, every refusal)."""
    dirty = dirty_tree_reason(repo)
    problems = [dirty] if dirty else []
    text = artifact_text(manifest, "attestation", change_id, repo, commit=head_sha)
    try:
        record = json.loads(text) if text is not None else None
    except (ValueError, RecursionError):
        record = None
    if not isinstance(record, dict):
        path = artifact_path(manifest, "attestation", change_id, repo).relative_to(repo)
        problems.append(f"there is no committed, readable review record at {path.as_posix()}")
        return {}, None, _refusals(problems)
    original = {key: value for key, value in record.items() if key != TRUNK_SYNC}
    commits, reasons = kept_review(repo, head_sha, change_id, original, manifest)
    return original, commits, _refusals(problems + reasons)


def _refusals(reasons: list[str]) -> list[tuple[str, str]]:
    return [(RULE, reason) for reason in reasons]


def _check(repo: Path, change_id: str, out) -> list[tuple[str, str]]:
    head_sha = git_text(repo, "rev-parse", "HEAD")
    _original, commits, findings = _committed_review(repo, change_id, head_sha, load_manifest())
    if findings:
        return findings
    reviewed, trunk = commits
    fork = git_text(repo, "merge-base", reviewed, trunk)
    # -z: raw names, never quoted: https://git-scm.com/docs/git-diff
    listing = run_git(repo, "diff", "--name-only", "--no-renames", "-z", fork, trunk,
                      timeout=GIT_TIMEOUT, strip=False)
    if listing is None:
        return _refusals(["git could not list the files the trunk changed"])
    out.write(
        "finalize-review --after-sync --check: the reviewed content is unchanged, so the review "
        "can be kept once the package suite and an independent check of the combined content "
        "pass. No suite ran and no record was written. This is not review evidence.\n"
        f"reviewed commit: {reviewed}\ntrunk commit: {trunk}\nhead commit: {head_sha}\n"
        "paths the trunk brought in:\n"
        + "".join(f"  {show_text(path)}\n" for path in listing.split("\0") if path))
    return []


def _record(repo: Path, change_id: str, check: dict, out, err) -> list[tuple[str, str]]:
    head_sha = git_text(repo, "rev-parse", "HEAD")
    config_before = git_text(repo, "config", "--list", "--null")
    manifest = load_manifest()
    original, _commits, findings = _committed_review(repo, change_id, head_sha, manifest)
    if findings:
        return findings
    check = {key: published_name(value) if key in ("vendor", "model") else value
             for key, value in check.items()}  # the record can be public
    failure = private_name_failure(check.get("agent"))
    problems = [f"the check's agent {failure}"] if failure else []
    problems += trunk_check_problems(repo, head_sha, change_id, original, check, manifest)
    if problems:
        return _refusals(problems)
    command, missing = _package_command(repo)
    if missing:
        return [missing]
    digest = functional_content_digest(repo, head_sha, change_id, manifest)
    executions, failed = run_work(
        repo, change_id, head_sha, manifest, set(), digest,
        [suite_work(repo, change_id, head_sha, command)], err)
    if failed:
        return failed + _refusals([
            "the package suite did not pass on the combined content; fix it through Build, then "
            "run a complete closing review"])
    unstable = stable_tree_problems(repo, head_sha, config_before)
    if unstable:
        return unstable
    record = {**original, TRUNK_SYNC: {
        "content_digest": digest, "execution": executions[0], "check": check}}
    failures = validate_attestation(repo, head_sha, change_id, record, manifest)
    if failures:
        return failures
    target = artifact_path(manifest, "attestation", change_id, repo)
    _write_json(target, record)
    out.write(f"wrote {target.relative_to(repo)} for {digest}; the original review is kept\n")
    return []
