from __future__ import annotations

from loom_checker.helpers import GIT_TIMEOUT
from loom_checker.helpers import git_maybe
from loom_checker.helpers import glob_to_regex
from loom_checker.helpers import load_manifest
from pathlib import Path
import re
import subprocess


_CONTENT_TREE_CACHE: dict[tuple[str, str, tuple[str, ...]], str | None] = {}


def _publication_only_patterns(change_id: str, manifest: dict | None) -> tuple[str, ...]:
    """The manifest's publication-only globs, scoped to one change."""
    contract = manifest if manifest is not None else load_manifest()
    return tuple(
        str(pattern).replace("<change-id>", change_id)
        for pattern in contract.get("publication_only_paths", [])
    )


def publication_only_matchers(
    change_id: str, manifest: dict | None = None
) -> list[re.Pattern[str]]:
    """Patterns whose full match marks a path as this change's publication metadata.

    Every comparison of functional content leaves these paths out.
    """
    return [glob_to_regex(pattern) for pattern in _publication_only_patterns(change_id, manifest)]


def functional_content_digest(
    repo: Path, sha: str, change_id: str, manifest: dict | None = None
) -> str | None:
    """Return a Git-derived identity with only declared publication metadata
    for this change excluded. The declaration is repo-neutral; replacing
    ``<change-id>`` scopes every pattern so another change's evidence remains
    ordinary functional content."""
    patterns = _publication_only_patterns(change_id, manifest)
    key = (sha, change_id, patterns)
    if key in _CONTENT_TREE_CACHE:
        return _CONTENT_TREE_CACHE[key]
    listing = git_maybe(repo, "ls-tree", "-r", sha)
    if listing is None:
        _CONTENT_TREE_CACHE[key] = None
        return None

    matchers = [glob_to_regex(pattern) for pattern in patterns]
    kept: list[str] = []
    for line in listing.splitlines():
        if not line or "\t" not in line:
            continue
        path = line.split("\t", 1)[1]
        if not any(matcher.fullmatch(path) for matcher in matchers):
            kept.append(line)
    digest = _hash_object_stdin(repo, "\n".join(kept))
    _CONTENT_TREE_CACHE[key] = digest
    return digest


def _hash_object_stdin(repo: Path, content: str) -> str | None:
    """`git hash-object --stdin -t blob` over `content` -- `run_git` (the
    shared git-invocation body) has no stdin plumbing, and adding it there
    is a change to a file outside this one; this one call stays local and
    uses the same encoding discipline (`git_exec.run_git`'s own
    docstring): UTF-8 text with `surrogateescape` on both sides."""
    try:
        result = subprocess.run(
            ["git", "-C", str(repo), "hash-object", "--stdin", "-t", "blob"],
            input=content, capture_output=True, timeout=GIT_TIMEOUT,
            text=True, encoding="utf-8", errors="surrogateescape",
        )
    except (OSError, subprocess.TimeoutExpired):
        return None
    if result.returncode != 0:
        return None
    return result.stdout.strip()
