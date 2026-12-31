"""Decide whether a trunk sync left the reviewed change as it was.

Compares four whole trees path by path: the fork point, the reviewed commit,
the trunk commit and the synced head. Comparing trees, not patches, also shows
an edit made inside the merge commit. For every path the change touched it
computes the one text the head must hold. Release versions, read from
changelog sections, are the only thing the sync may renumber: only when the
trunk has since released the change's number or a higher one, and only where both
sides moved the version. Whatever cannot be decided is a reason to refuse.
"""
from __future__ import annotations

from collections import Counter
from collections import defaultdict
from difflib import SequenceMatcher
from git_exec import run_git
from loom_checker.digest import publication_only_matchers
from loom_checker.helpers import GIT_TIMEOUT
from loom_checker.helpers import git_maybe
from loom_checker.helpers import git_ok
from loom_checker.helpers import show_text
from pathlib import Path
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

_CONTEXT_LINES = 3  # what `git diff` shows around a change by default

_CONTENT = "the change's own content differs from what was reviewed: "
_OVERLAP = "the change and the trunk both changed "

_Tree = dict[str, str]
_Mask = tuple[str, ...]  # a line's text around its versions
_Releases = dict[tuple[str, str], str]  # (release before the change, as reviewed) to as synced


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

    sections = {}
    for path in sorted(filter(_is_changelog, changed)):
        texts = _texts(repo, [tree.get(path) for tree in trees])
        section = _synced_section(*texts) if texts else None
        if section is not None:
            sections[path] = section
    renumbered = defaultdict(set)
    for before, own, synced in filter(None, sections.values()):
        renumbered[before, own].add(synced)
    # Changelogs that disagree on a release allow no renumbering of it.
    releases = {pair: min(synced) for pair, synced in renumbered.items() if len(synced) == 1}
    trunk_releases = _trunk_releases(repo, base, trunk)

    problems = []
    for path in sorted(base.keys() | reviewed.keys() | trunk.keys() | head.keys()):
        shared = path in changed and base.get(path) != trunk.get(path)
        if path not in changed:
            kept = head.get(path) == trunk.get(path)
        elif path in sections:
            kept = True
        elif texts := _texts(repo, [tree.get(path) for tree in trees]):
            kept = texts[3] == _synced_text(*texts[:3], releases, trunk_releases)
        else:
            kept = not shared and head.get(path) == reviewed.get(path)
        if not kept:
            problems.append((_OVERLAP if shared else _CONTENT) + show_text(path))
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


def _trunk_releases(repo: Path, base: _Tree, trunk: _Tree) -> set[str]:
    """Every version the trunk released since the fork, read from its changelogs."""
    releases = set()
    for path in trunk:
        if not _is_changelog(path) or trunk[path] == base.get(path):
            continue
        texts = _texts(repo, [tree[path] for tree in (base, trunk) if path in tree])
        if texts is not None:
            *before, after = map(_release_versions, texts)
            releases.update(set(after).difference(*before))
    return releases


def _is_changelog(path: str) -> bool:
    """Whether the name marks a Markdown or plain-text changelog, not code."""
    name, extension = os.path.splitext(os.path.basename(path).casefold())
    return name.startswith("changelog") and extension in ("", ".md")


def _synced_section(base: str, reviewed: str, trunk: str, head: str) -> tuple[str, ...] | None:
    """What became of the section the change added to a changelog.

    None when the head is not the trunk's text plus that whole section, or when
    its number does not fit: it must stay as reviewed, unless the trunk has since
    released that number or a higher one; then it must be above every trunk
    release. The three versions of its release (last one before it, as reviewed,
    as synced) when it is one release, which may be dated anew. Otherwise (), and
    the section is unchanged.
    """
    earlier, existing = _release_versions(base), _release_versions(trunk)
    newest = max(map(_order, existing), default=[])
    newest_added = max(map(_order, set(existing).difference(earlier)), default=[])
    for new, rest in _insertions(trunk, head):
        if not _RELEASE_HEADING.match(new.lstrip("\r\n")):
            continue
        if rest and not _RELEASE_HEADING.match(rest):
            continue
        after = _release_versions(new)
        for old, _ in _insertions(base, reviewed):
            before = _release_versions(old)
            taken = any(_order(version) <= newest_added for version in before)
            if not earlier or len(before) != 1 or len(after) != 1:
                if old == new and not taken:
                    return ()
                continue
            if _order(after[0]) <= newest if taken else after != before:
                continue
            old_text, new_text = _without_release_dates(old), _without_release_dates(new)
            if _VERSIONS.split(old_text) == _VERSIONS.split(new_text) and all(
                was == now or [was, now] == before + after
                for was, now in zip(_VERSIONS.findall(old_text), _VERSIONS.findall(new_text))
            ):
                return max(earlier, key=_order), *before, *after
    return None


def _insertions(old: str, new: str) -> list[tuple[str, str]]:
    """Every contiguous block whose insertion turns `old` into `new`, and the line after it.

    There is more than one when the block repeats a line next to it: the same
    edit can then be read as an insertion a line earlier or later.
    """
    before, after = old.splitlines(keepends=True), new.splitlines(keepends=True)
    size = len(after) - len(before)
    if size <= 0:
        return []
    prefix = _common_length(before, after)
    suffix = _common_length(before[::-1], after[::-1])
    return [
        ("".join(after[start:start + size]), "".join(after[start + size:start + size + 1]))
        for start in range(len(before) - suffix, prefix + 1)
    ]


def _common_length(left: list[str], right: list[str]) -> int:
    """How many leading items two lists share."""
    count = 0
    for one, other in zip(left, right):
        if one != other:
            break
        count += 1
    return count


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


def _order(version: str) -> list[tuple[int, str]]:
    """Sort key that compares versions as numbers of any length."""
    numbers = [part.lstrip("0") for part in version.split(".")]
    return [(len(number), number) for number in numbers]


def _synced_text(
    base: str, reviewed: str, trunk: str, releases: _Releases, trunk_releases: set[str]
) -> str | None:
    """The one text the synced file must hold, or None when it cannot be computed.

    One side must have edited nothing but versions. The result is the other
    side's text, with the versions of both sides on the lines it shares with
    the base; its other lines stay as that side wrote them.
    """
    if trunk == base:
        return reviewed
    old, ours, theirs = (text.splitlines(keepends=True) for text in (base, reviewed, trunk))
    old_masks, our_masks, their_masks = (
        [tuple(_VERSIONS.split(line)) for line in lines] for lines in (old, ours, theirs)
    )
    our_lines, their_lines = _aligned(old_masks, our_masks), _aligned(old_masks, their_masks)
    if their_masks == old_masks:
        synced, synced_lines = list(ours), our_lines
    elif our_masks == old_masks:
        synced, synced_lines = list(theirs), their_lines
    else:
        return None
    for number, line in enumerate(old):
        our_line = ours[our_lines[number]] if number in our_lines else None
        their_line = theirs[their_lines[number]] if number in their_lines else None
        if our_line is None or their_line is None:
            if {our_line, their_line} - {None, line}:
                return None  # a version moved on a line the other side rewrote
            continue
        if {our_line, their_line} != {line} and not _in_place(number, synced_lines):
            return None
        versions = [
            _synced_version(*sides, releases, trunk_releases)
            for sides in zip(*map(_VERSIONS.findall, (line, our_line, their_line)))
        ]
        if None in versions:
            return None
        first, *others = old_masks[number]
        synced[synced_lines[number]] = first + "".join(map("".join, zip(versions, others)))
    return "".join(synced)


def _aligned(old: list[_Mask], new: list[_Mask]) -> dict[int, int]:
    """Old line number to new line number, for lines equal apart from versions.

    A line that occurs more or less often in the new text is left out: which
    of its copies is the old one would be a guess. The start and the end of the
    file are added as the lines before the first and after the last one.
    """
    start = _common_length(old, new)
    end = _common_length(old[start:][::-1], new[start:][::-1])
    middle = SequenceMatcher(
        None, old[start:len(old) - end], new[start:len(new) - end], autojunk=False
    )
    blocks = [
        (0, 0, start),
        *((start + a, start + b, size) for a, b, size in middle.get_matching_blocks()),
        (len(old) - end, len(new) - end, end),
    ]
    before, after = Counter(old), Counter(new)
    return {-1: -1, len(old): len(new)} | {
        a + step: b + step
        for a, b, size in blocks for step in range(size)
        if before[old[a + step]] == after[old[a + step]]
    }


def _in_place(number: int, lines: dict[int, int]) -> bool:
    """Whether the lines around an old line moved with it, so it is the same place.

    Equal text alone is not enough: the line may now belong to something else.
    """
    around = range(number - _CONTEXT_LINES, number + _CONTEXT_LINES + 1)
    shifts = {lines[near] - near for near in around if near != number and near in lines}
    return shifts == {lines[number] - number}


def _synced_version(
    old: str, ours: str, theirs: str, releases: _Releases, trunk_releases: set[str]
) -> str | None:
    """The version one place must hold in a file the trunk changed too.

    None when either side moved it to anything but a release. A place the trunk
    left alone keeps the change's version: another package may have moved by the
    same step as the release.
    """
    if theirs != old and theirs not in trunk_releases:
        return None
    if ours == old:
        return theirs
    synced = releases.get((old, ours))
    return ours if synced and theirs == old else synced
