"""Decide whether a trunk sync left the reviewed change as it was.

Compares four whole trees path by path: the fork point, the reviewed commit,
the trunk commit and the synced head. Comparing trees, not patches, also shows
an edit made inside the merge commit. Whatever cannot be decided is a reason to
refuse. Only release versions, read from the changelog sections the change
added, may be renumbered by the sync.
"""
from __future__ import annotations

from collections import Counter
from collections import defaultdict
from functools import cache
from git_exec import run_git
from loom_checker.digest import publication_only_matchers
from loom_checker.helpers import GIT_TIMEOUT
from loom_checker.helpers import git_maybe
from loom_checker.helpers import git_ok
from loom_checker.helpers import show_text
from pathlib import Path
from typing import Callable
import os.path
import re


# Manual pages this module relies on:
# git ls-tree -r -z --full-tree (raw paths, root-relative): https://git-scm.com/docs/git-ls-tree
# git merge-base --all / --is-ancestor: https://git-scm.com/docs/git-merge-base
# git cat-file blob: https://git-scm.com/docs/git-cat-file


_OBJECT_ID = re.compile(r"[0-9a-f]{40}(?:[0-9a-f]{24})?")
_VERSION = r"(?<![0-9.])[0-9]+\.[0-9]+\.[0-9]+(?!\.?[0-9])"
_VERSIONS = re.compile(_VERSION)
# The version must come first: a heading such as `### Needs Python 3.12.1`
# names no release, so it can never allow a renumbering.
_RELEASE_HEADING = re.compile(rf"#+[ \t]+\[?v?({_VERSION})")
_DATE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")

_CONTENT = "the change's own content differs from what was reviewed: "
_OVERLAP = "the change and the trunk both changed "

_Tree = dict[str, str]
_Renumbering = dict[str, set[str]]


def sync_reuse_problems(
    repo: Path, reviewed_sha: str, trunk_sha: str, head_sha: str,
    change_id: str, manifest: dict | None = None,
) -> list[str]:
    """Why the review of `reviewed_sha` does not cover `head_sha`; [] when it does.

    The three commits are full object ids. An empty list means the synced head
    is the trunk commit plus the reviewed change, unchanged except for its
    release renumbering. Otherwise each entry is one reason, for a commit
    that does not fit or for one path. `change_id` names the change whose
    publication-only files are left out. Nothing is written.
    """
    fork, problem = _fork_point(repo, reviewed_sha, trunk_sha, head_sha)
    if fork is None:
        return [problem]
    ignored = publication_only_matchers(change_id, manifest)
    trees = [_tree(repo, sha, ignored) for sha in (fork, reviewed_sha, trunk_sha, head_sha)]
    if None in trees:
        return ["git could not list the files of the commits to compare"]
    base, reviewed, trunk, head = trees
    changed = {
        path for path in base.keys() | reviewed.keys()
        if base.get(path) != reviewed.get(path)
    }
    if not changed:
        return [f"the reviewed commit {reviewed_sha} changes no file since it left the trunk"]

    @cache
    def texts(path: str) -> list[str] | None:
        return _texts(repo, [tree.get(path) for tree in trees])

    sections, renumbered, released = _release_renumbering(sorted(changed), texts)
    problems = []
    for path in sorted(base.keys() | reviewed.keys() | trunk.keys() | head.keys()):
        if path not in changed:
            if head.get(path) != trunk.get(path):
                problems.append(_CONTENT + show_text(path))
        elif base.get(path) == trunk.get(path):
            if head.get(path) != reviewed.get(path) and not _only_renumbered(
                _texts(repo, [reviewed.get(path), head.get(path)]), renumbered
            ):
                problems.append(_CONTENT + show_text(path))
        elif path not in sections and not _versions_reconciled(texts(path), renumbered, released):
            problems.append(_OVERLAP + show_text(path))
    return problems


def _fork_point(
    repo: Path, reviewed_sha: str, trunk_sha: str, head_sha: str
) -> tuple[str | None, str]:
    """(where the change left the trunk, "") or (None, why the commits do not fit)."""
    for name, sha in (("reviewed", reviewed_sha), ("trunk", trunk_sha), ("synced", head_sha)):
        if not _OBJECT_ID.fullmatch(sha) or not git_ok(repo, "cat-file", "-e", f"{sha}^{{commit}}"):
            return None, f"the {name} commit {show_text(sha)} is not a commit in this repository"
    for name, sha in (("reviewed", reviewed_sha), ("trunk", trunk_sha)):
        if not git_ok(repo, "merge-base", "--is-ancestor", sha, head_sha):
            return None, f"the synced commit {head_sha} does not contain the {name} commit {sha}"
    forks = (git_maybe(repo, "merge-base", "--all", reviewed_sha, trunk_sha) or "").split()
    if len(forks) != 1:
        return None, (
            f"the reviewed commit {reviewed_sha} and the trunk commit {trunk_sha} have "
            f"{len(forks)} common starting points, so the change cannot be told apart"
        )
    if forks[0] == reviewed_sha:
        return None, f"the reviewed commit {reviewed_sha} is already part of the trunk"
    return forks[0], ""


def _tree(repo: Path, sha: str, ignored: list[re.Pattern[str]]) -> _Tree | None:
    """Path to `<mode> <type> <object id>`, without the ignored paths."""
    listing = run_git(
        repo, "ls-tree", "-r", "-z", "--full-tree", sha, timeout=GIT_TIMEOUT, text=False
    )
    if listing is None:
        return None
    entries = {}
    for record in listing.decode("utf-8", "surrogateescape").split("\0"):
        entry, _, path = record.partition("\t")
        if path and not any(matcher.fullmatch(path) for matcher in ignored):
            entries[path] = entry
    return entries


def _texts(repo: Path, entries: list[str | None]) -> list[str] | None:
    """The text of every entry, or None unless all are UTF-8 regular files of one mode."""
    if None in entries:
        return None
    modes, types, blobs = zip(*(entry.split() for entry in entries))
    if len(set(modes)) != 1 or not modes[0].startswith("100") or set(types) != {"blob"}:
        return None
    texts = []
    for blob in blobs:
        raw = run_git(repo, "cat-file", "blob", blob, timeout=GIT_TIMEOUT, text=False)
        try:
            texts.append(raw.decode("utf-8"))
        except (AttributeError, UnicodeDecodeError):  # None: git could not read it
            return None
    return texts


def _release_renumbering(
    changed: list[str], texts: Callable[[str], list[str] | None]
) -> tuple[set[str], _Renumbering, _Renumbering]:
    """What the change's own changelog sections say about its releases.

    Returns the changelogs whose section the sync only moved and renumbered,
    each reviewed release version with its synced versions, and each version
    the trunk last released with the change's version that follows it.
    """
    sections: set[str] = set()
    renumbered: _Renumbering = defaultdict(set)
    released: _Renumbering = defaultdict(set)
    for path in changed:
        if not os.path.basename(path).casefold().startswith("changelog"):
            continue
        sides = texts(path)
        if sides is None:
            continue
        base, reviewed, trunk, head = sides
        pairs = _section_pairs(_insertions(base, reviewed), _insertions(trunk, head))
        if pairs is None:
            continue
        sections.add(path)
        for old, new in pairs.items():
            renumbered[old].add(new)
        trunk_releases = _release_versions(trunk)
        if pairs and trunk_releases:
            released[_newest(trunk_releases)].add(_newest(pairs.values()))
    return sections, renumbered, released


def _insertions(old: str, new: str) -> list[str]:
    """Every contiguous block of lines whose insertion turns `old` into `new`.

    There is more than one when the block repeats a line next to it: the same
    edit can then be read as an insertion a line earlier or later.
    """
    before, after = old.splitlines(keepends=True), new.splitlines(keepends=True)
    size = len(after) - len(before)
    if size <= 0:
        return []
    prefix = _common_length(before, after)
    suffix = _common_length(before[::-1], after[::-1])
    return list(dict.fromkeys(
        "".join(after[start:start + size])
        for start in range(len(before) - suffix, prefix + 1)
    ))


def _common_length(left: list[str], right: list[str]) -> int:
    """How many leading items two lists share."""
    count = 0
    for one, other in zip(left, right):
        if one != other:
            break
        count += 1
    return count


def _section_pairs(reviewed: list[str], synced: list[str]) -> dict[str, str] | None:
    """Release version to synced version for the section both sides inserted, or None."""
    for old in reviewed:
        for new in synced:
            before, after = _release_versions(old), _release_versions(new)
            pairs = dict(zip(before, after))
            if (
                len(before) == len(after)
                and [pairs[version] for version in before] == after
                and _only_renumbered(
                    [_without_release_dates(old), _without_release_dates(new)],
                    {version: {synced_as} for version, synced_as in pairs.items()},
                )
            ):
                return pairs
    return None


def _release_versions(text: str) -> list[str]:
    """The version of every release heading, in file order."""
    matches = (_RELEASE_HEADING.match(line) for line in text.splitlines())
    return [match[1] for match in matches if match]


def _without_release_dates(section: str) -> str:
    """The section with the date in each release heading set to one fixed date."""
    return "".join(
        _DATE.sub("0000-00-00", line) if _RELEASE_HEADING.match(line) else line
        for line in section.splitlines(keepends=True)
    )


def _newest(versions) -> str:
    """The highest version, compared as numbers of any length."""
    def order(version: str) -> list[tuple[int, str]]:
        numbers = [part.lstrip("0") for part in version.split(".")]
        return [(len(number), number) for number in numbers]
    return max(versions, key=order)


def _only_renumbered(sides: list[str] | None, renumbered: _Renumbering) -> bool:
    """Whether the second text is the first with only allowed version changes."""
    if sides is None:
        return False
    old, new = sides
    return _matches(old, new, [
        {version} | renumbered.get(version, set()) for version in _VERSIONS.findall(old)
    ])


def _versions_reconciled(
    sides: list[str] | None, renumbered: _Renumbering, released: _Renumbering
) -> bool:
    """Whether a file both sides changed differs only by versions on one of them."""
    if sides is None:
        return False
    base, reviewed, trunk, head = sides
    base_versions = _VERSIONS.findall(base)
    if _same_but_versions(base, trunk) and _matches(reviewed, head, _with_trunk_versions(
        _VERSIONS.findall(reviewed), base_versions, _VERSIONS.findall(trunk), renumbered
    )):
        return True
    if not _same_but_versions(base, reviewed):
        return False
    # Every version the change set must still be there, a release under its
    # synced number: taking the trunk's text could silently drop one.
    kept = set(_VERSIONS.findall(head))
    return all(
        kept & renumbered.get(new, {new})
        for old, new in zip(base_versions, _VERSIONS.findall(reviewed)) if old != new
    ) and _matches(trunk, head, [
        {version} | released.get(version, set()) for version in _VERSIONS.findall(trunk)
    ])


def _with_trunk_versions(
    reviewed: list[str], base: list[str], trunk: list[str], renumbered: _Renumbering
) -> list[set[str]]:
    """The versions allowed at each position of the reviewed text.

    A version the change left alone takes the trunk's value, so an update made
    on the trunk cannot be lost. When the change added or removed mentions of
    that version, positions no longer line up and the reviewed value or any
    trunk value passes; aligning the lines first would close that gap.
    """
    moved = defaultdict(list)
    for old, new in zip(base, trunk):
        moved[old].append(new)
    counts, seen = Counter(reviewed), Counter()
    allowed = []
    for version in reviewed:
        choices = moved[version]
        if version in renumbered or len(choices) != counts[version]:
            allowed.append({version, *choices} | renumbered.get(version, set()))
        else:
            allowed.append({choices[seen[version]]})
        seen[version] += 1
    return allowed


def _same_but_versions(old: str, new: str) -> bool:
    """Whether two texts are equal once every version is left out."""
    return _VERSIONS.split(old) == _VERSIONS.split(new)


def _matches(old: str, new: str, allowed: list[set[str]]) -> bool:
    """Whether `new` is `old` with an allowed version at each version's position."""
    return _same_but_versions(old, new) and all(
        version in choices for version, choices in zip(_VERSIONS.findall(new), allowed)
    )
