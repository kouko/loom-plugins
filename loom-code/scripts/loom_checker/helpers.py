from __future__ import annotations

from loom_checker.parsing import _COMMENT

from datetime import date
from git_exec import run_git
from pathlib import Path
import os
import re
import sys
import yaml
import hashlib
import io
import subprocess


def _contract_dir() -> Path:
    """Where the contract package sits. In the plugin it is a sibling of
    `scripts/`; in the Codex scaffold copy (concept-model §7a) the checker
    is copied next to its own `contract/`, so both layouts resolve."""
    here = Path(__file__).resolve()
    candidates = (
        here.parents[2] / "contract",
        here.parents[1] / "contract",
        here.parent / "contract",
    )
    for candidate in candidates:
        if (candidate / "manifest.yaml").is_file():
            return candidate
    return candidates[0]


CONTRACT_DIR = _contract_dir()


MANIFEST_PATH = CONTRACT_DIR / "manifest.yaml"


class UsageError(Exception):
    """Bad invocation or an unreadable operand -- exit 2, never exit 0."""


def report(failures: list[tuple[str, str]], err=sys.stderr) -> int:
    for rule_id, reason in failures:
        err.write(f"BLOCK {rule_id}: {reason}\n")
    return 1 if failures else 0


def is_real_date(value: str) -> bool:
    """Return whether value is an actual ISO calendar date."""
    try:
        date.fromisoformat(value)
    except ValueError:
        return False
    return True


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="surrogateescape")


def blob_sha(data: bytes) -> str:
    """`git hash-object` without shelling out -- the same value git stores."""
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()


def sha_agrees(recorded: str, current: str) -> bool:
    """Either abbreviation is a prefix of the other; git shortens freely."""
    recorded, current = recorded.strip().lower(), current.strip().lower()
    return bool(recorded) and (current.startswith(recorded) or recorded.startswith(current))


def manifest_path_in_effect() -> Path:
    """The manifest the checker reads: `LOOM_MANIFEST_PATH` when set (a
    test points it at a scratch copy so nothing writes into the tree),
    else the plugin's own contract manifest."""
    override = os.environ.get("LOOM_MANIFEST_PATH", "").strip()
    return Path(override) if override else MANIFEST_PATH


def load_manifest(path: Path | None = None):
    return yaml.safe_load(read_text(path if path is not None else manifest_path_in_effect()))


GIT_TIMEOUT = 30


def git_maybe(repo: Path, *args: str) -> str | None:
    """Stripped stdout, or None when git fails, is missing, or times out."""
    return run_git(repo, *args, timeout=GIT_TIMEOUT)


def current_branch(repo: Path) -> str | None:
    """Exact heads name, unaffected by same-named tags; None when detached."""
    ref = git_maybe(repo, "symbolic-ref", "--quiet", "HEAD")
    prefix = "refs/heads/"
    return ref[len(prefix):] if ref and ref.startswith(prefix) else None


def git_text(repo: Path, *args: str) -> str:
    """Same, but a failure is undecidable and fails closed -- the caller
    must never read a git error as "nothing changed"."""
    output = git_maybe(repo, *args)
    if output is None:
        raise UsageError(f"`git {' '.join(args)}` failed or timed out in {repo}.")
    return output


def git_ok(repo: Path, *args: str) -> bool:
    """True when git exits 0 (used for existence probes like cat-file -e)."""
    return git_maybe(repo, *args) is not None


# -z: raw names, never quoted or escaped: https://git-scm.com/docs/git-status
STATUS_ARGS = ("status", "--porcelain", "-z", "--untracked-files=all")


DIRTY_FILES_SHOWN = 10


def show_text(text: str) -> str:
    """A path or git message as one unambiguous line: quoted when it holds a
    newline or other control character, so it cannot forge a BLOCK line."""
    return text if text.isprintable() else repr(text)


def status_paths(status: str) -> list[str]:
    """The paths in unstripped STATUS_ARGS output, one per entry. A rename or
    copy names its new path; the old path git puts in the next field is skipped."""
    paths = []
    fields = iter(status.split("\0"))
    for entry in fields:
        if not entry:
            continue
        paths.append(entry[3:])
        if "R" in entry[:2] or "C" in entry[:2]:
            next(fields, None)
    return paths


def dirty_tree_reason(repo: Path) -> str | None:
    """Which folder was checked, what is uncommitted there and what to do
    about it; None when the tree is clean. A git failure fails closed."""
    status = run_git(repo, *STATUS_ARGS, timeout=GIT_TIMEOUT, strip=False)
    if status is None:
        raise UsageError(f"`git {' '.join(STATUS_ARGS)}` failed or timed out in {repo}.")
    paths = status_paths(status)
    if not paths:
        return None
    shown = ", ".join(show_text(path) for path in paths[:DIRTY_FILES_SHOWN])
    if len(paths) > DIRTY_FILES_SHOWN:
        shown += f", and {len(paths) - DIRTY_FILES_SHOWN} more"
    noun = "file" if len(paths) == 1 else "files"
    return (
        f"{len(paths)} uncommitted {noun} in {show_text(str(repo))}: {shown}. "
        "If this is the wrong folder, run the command again in the right one; "
        "if these changes belong to this work, commit them first."
    )


def repo_root(start: Path) -> Path:
    """The git work tree holding `start` -- every path rule is relative to it."""
    anchor = start if start.is_dir() else start.parent
    top = git_maybe(anchor, "rev-parse", "--show-toplevel")
    if not top:
        raise UsageError(f"{anchor} is not inside a git work tree.")
    return Path(top)


def artifact_path(manifest, artifact: str, change_id: str, repo: Path) -> Path:
    template = manifest["artifacts"][artifact]["path"]
    return repo / template.replace("<change-id>", change_id)


def artifact_text(
    manifest, artifact: str, change_id: str, repo: Path, *, commit: str | None = None,
) -> str | None:
    """Read exact artifact bytes as UTF-8 text, from the checkout or one tree.

    None means confirmed absence. A selected-tree read error never falls back
    to the checkout; preserving newlines matters for the intent's blob pin.
    Git's NUL filename output and blob reads are documented at
    https://git-scm.com/docs/git-ls-tree and https://git-scm.com/docs/git-show;
    the commit:path object syntax is at https://git-scm.com/docs/gitrevisions.
    """
    path = artifact_path(manifest, artifact, change_id, repo)
    if commit is None:
        raw = path.read_bytes() if path.is_file() else None
    else:
        relative = path.relative_to(repo).as_posix()
        listing = run_git(repo, "ls-tree", "-z", "--name-only", commit, "--", relative,
                          timeout=GIT_TIMEOUT, text=False)
        if listing is None:
            raise UsageError(f"cannot read {relative} from selected commit {commit}")
        if not listing:
            return None
        raw = run_git(repo, "show", f"{commit}:{relative}", timeout=GIT_TIMEOUT, text=False)
        if raw is None:
            raise UsageError(f"cannot read {relative} from selected commit {commit}")
    return raw.decode("utf-8", "surrogateescape") if raw is not None else None


def kickoff_defaults(repo: Path) -> dict[str, str]:
    """`- <key>: <value> — <reason> (<date>)`, one line per key."""
    path = repo / "docs/loom/KICKOFF-DEFAULTS.md"
    if not path.is_file():
        return {}
    return kickoff_defaults_text(read_text(path))


def kickoff_defaults_text(text: str) -> dict[str, str]:
    """`kickoff_defaults` over KICKOFF-DEFAULTS.md content already read."""
    return dict(kickoff_default_lines(text))


def kickoff_default_lines(text: str) -> list[tuple[str, str]]:
    """Every key and value KICKOFF-DEFAULTS.md content holds, a repeated key included."""
    lines: list[tuple[str, str]] = []
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped.startswith("- "):
            continue
        key, sep, rest = stripped[2:].partition(":")
        if not sep or not re.fullmatch(r"[a-z][a-z0-9-]*", key.strip()):
            continue
        value = re.split(r"\s+(?:—|–|--)\s+", rest.strip(), maxsplit=1)[0]
        lines.append((key.strip(), _COMMENT.sub("", value).strip()))
    return lines


def interface_surfaces(repo: Path, manifest) -> tuple[list[str], str]:
    """The globs `needs-design` is recomputed against, and where they came
    from -- printed so the answer is never a mystery."""
    default: list[str] = []
    for entry in manifest.get("kickoff_defaults", []):
        if entry.get("name") == "interface-surfaces":
            default = [part.strip() for part in entry["default"].split(",") if part.strip()]
            break
    else:
        raise UsageError("the contract manifest declares no interface-surfaces default.")

    # A repo may ADD its own surfaces; it may not take the contract's away.
    # The narrowing move -- point the key at a glob that matches nothing --
    # is how a `needs-design: no` claim becomes unfalsifiable, so the two
    # sets are unioned rather than one replacing the other.
    declared = kickoff_defaults(repo).get("interface-surfaces")
    extra = [part.strip() for part in (declared or "").split(",") if part.strip()]
    added = [glob for glob in extra if glob not in default]
    if not extra:
        return default, "manifest default"
    if added:
        return default + added, "manifest default + docs/loom/KICKOFF-DEFAULTS.md"
    return default, "manifest default (KICKOFF-DEFAULTS adds nothing new)"


def glob_to_regex(pattern: str) -> re.Pattern[str]:
    """`**` crosses directory separators, `*` and `?` do not; a leading
    `**/` also matches zero directories and a trailing `/**` zero children."""
    out, index = [], 0
    while index < len(pattern):
        if pattern.startswith("**/", index):
            out.append(r"(?:.*/)?")
            index += 3
        elif pattern.startswith("/**", index) and index + 3 == len(pattern):
            out.append(r"(?:/.*)?")
            index += 3
        elif pattern.startswith("**", index):
            out.append(r".*")
            index += 2
        elif pattern[index] == "*":
            out.append(r"[^/]*")
            index += 1
        elif pattern[index] == "?":
            out.append(r"[^/]")
            index += 1
        else:
            out.append(re.escape(pattern[index]))
            index += 1
    return re.compile("".join(out) + r"\Z")


REOPEN_TRUNK_CANDIDATES = ("origin/main", "main", "origin/master", "master")


TRUNK_BRANCH_NAMES = frozenset({"main", "master"})


HOST_PLUMBING_FILES = frozenset(
    {
        ".codex/hooks/loom-checker",  # codex_scaffold.SHIM_COMMAND
        ".codex/hooks/loom_checker.py",  # codex_scaffold.CHECKER_COPY
        ".codex/hooks/git_exec.py",  # codex_scaffold.HOOK_DIR/SIBLING_MODULES
        ".codex/hooks/loom_record_fire.py",  # codex_scaffold.HOOK_DIR/SIBLING_MODULES
        ".codex/hooks/.loom-hook-fired",  # codex_scaffold.MARKER
    }
)


HOST_PLUMBING_DIR_PREFIX = ".codex/hooks/contract/"

# Generic host / runtime artifacts that are never user-authored content and
# must not drive ritual-scale computation. Distinct from the Codex scaffold
# plumbing above: these are the host tooling, dependency tree, bytecode,
# vendored lockfiles and JSON-lines records, not surfaces a user reads.
HOST_PLUMBING_DIR_NAMES = frozenset(
    {
        ".herdr",
        "node_modules",
        "__pycache__",
    }
)
HOST_PLUMBING_NAME_SUFFIXES = (".lock", ".jsonl")


def _is_host_plumbing(path: str) -> bool:
    if path in HOST_PLUMBING_FILES or path.startswith(HOST_PLUMBING_DIR_PREFIX):
        return True
    pure = Path(path)
    return pure.name.endswith(HOST_PLUMBING_NAME_SUFFIXES) or bool(
        HOST_PLUMBING_DIR_NAMES.intersection(pure.parts)
    )


# Suffixes of files a host, a suite or the checker itself executes. One
# predicate for every rule that has to ask "is this an executed file", so a
# rule about programs and a rule about delta width cannot disagree about what
# a program is.
PROGRAM_SUFFIXES = frozenset(
    {
        ".py", ".pyw", ".sh", ".bash", ".zsh", ".fish", ".ps1",
        ".rb", ".pl", ".lua", ".js", ".mjs", ".cjs", ".ts", ".tsx",
        ".go", ".rs", ".java", ".kt", ".swift", ".exe",
    }
)


def is_program_path(path: str) -> bool:
    """True when the path NAMES a file something executes.

    A probe program added without the executable bit is still run as
    `python3 <path>`, so the mode alone is the wrong question and the name is
    asked first. It is not the whole question either: see `tree_programs`,
    which asks the two the name cannot answer.
    """
    return Path(path).suffix.casefold() in PROGRAM_SUFFIXES


def _marked_blobs(repo: Path, blobs: list[str]) -> set[str]:
    """The ids in `blobs` whose content starts with `#!` after whitespace.

    One `git cat-file --batch` answers for all of them. An object git cannot
    give is not marked, and neither is any object when git itself fails.
    """
    try:
        replies = io.BytesIO(subprocess.run(
            ["git", "-C", str(repo).encode("utf-8", "surrogateescape"), "cat-file", "--batch"],
            input="".join(f"{blob}\n" for blob in blobs).encode(),
            capture_output=True, timeout=GIT_TIMEOUT,
        ).stdout)
    except (OSError, subprocess.TimeoutExpired):
        return set()
    marked = set()
    for blob in blobs:
        header = replies.readline().split()
        if len(header) != 3:  # `<id> missing`, against `<id> <type> <size>`
            continue
        content = replies.read(int(header[2]))
        replies.read(1)  # the newline git writes after each object
        # Decoded as `run_git` decodes: `str.strip` drops Unicode whitespace.
        if content.decode("utf-8", "surrogateescape").strip().startswith("#!"):
            marked.add(blob)
    return marked


def tree_programs(repo: Path, head_sha: str, paths) -> set[str]:
    """The subset of `paths` the selected commit holds as executable files.

    A closed suffix list is a list of the names a program may be given, and a
    program is free not to take one. `evidence/probes/run` with a `#!` first
    line is executed exactly like `run.sh`, and git's 100755 mode says outright
    that someone runs this file by name. Either one answers "is this a
    program" when the name does not, so both are read here and the suffix test
    stays the cheap first answer.
    """
    found = {path for path in paths if is_program_path(path)}
    rest = [path for path in paths if path not in found]
    if not rest:
        return found
    listing = git_maybe(repo, "ls-tree", head_sha, "--", *rest) or ""
    unanswered = {}
    for line in listing.splitlines():
        meta, _, name = line.partition("\t")
        fields = meta.split()
        if not name or not fields:
            continue
        if fields[0].endswith("755"):
            found.add(name)
            continue
        # A name git quoted, or the listing's strip cut, names no asked file.
        if name in rest:
            unanswered[name] = fields[2]
    if unanswered:
        marked = _marked_blobs(repo, list(unanswered.values()))
        found.update(name for name, blob in unanswered.items() if blob in marked)
    return found


ON_A_BRANCH = (
    "work on a branch: `git switch -c <type>/<change-id>`, then re-run -- "
    "loom recomputes every claim from the branch's diff."
)


def branch_base(repo: Path) -> str:
    """The commit this branch grew from. Two ways this can go wrong, and
    both are fatal, because the alternative -- diffing against nothing and
    seeing no changes -- turns every diff-recomputing rule into a silent
    pass:

    * no trunk resolves at all; and
    * the trunk resolves TO HEAD, which is what a repo with no remote looks
      like while the work is happening on `main` itself (W2 adversary P13).
      `merge-base HEAD main` is then HEAD, the diff is empty, and a
      `needs-design: no` claim passes without ever being tested.
    """
    head = git_maybe(repo, "rev-parse", "HEAD")
    current = current_branch(repo)
    # A branch that has not committed yet also has base == HEAD, and that is
    # fine: the working tree and the untracked files are still in the diff,
    # and the first commit moves HEAD off the base. What is fatal is being ON
    # the trunk, where nothing will ever move.
    on_trunk = current in TRUNK_BRANCH_NAMES
    detached_at_the_base = current is None
    # A trunk of another name is the upstream, unless that is this branch's own
    # pushed copy; then the remote's default branch, origin/HEAD, comes first.
    # branch.<name>.merge: https://git-scm.com/docs/git-config
    pushed_to = git_maybe(repo, "config", "--get", f"branch.{current}.merge")
    fallbacks = ("@{upstream}", "origin/HEAD")
    if pushed_to == f"refs/heads/{current}":
        fallbacks = fallbacks[::-1]
    candidates = (*REOPEN_TRUNK_CANDIDATES, *fallbacks)
    for candidate in candidates:
        merge_base = git_maybe(repo, "merge-base", "HEAD", candidate)
        if not merge_base:
            continue
        if on_trunk or (detached_at_the_base and head and merge_base == head):
            where = f"the trunk branch {current!r}" if on_trunk else "the trunk commit"
            raise UsageError(
                f"HEAD is {where} in {repo} (merge-base HEAD {candidate} "
                f"resolves against it), so the branch diff is empty and every "
                f"recomputed rule would pass a claim it never tested; "
                f"{ON_A_BRANCH}"
            )
        return merge_base
    raise UsageError(
        "no branch base resolves in "
        f"{repo} (tried {', '.join(candidates)}); the diff cannot be "
        f"recomputed; {ON_A_BRANCH}"
    )


def changed_paths(repo: Path) -> set[str]:
    """Everything this branch changed, committed or not -- a claim about a
    diff must be checked against the whole diff, staging area included.

    The exception is exactly what the Codex scaffold writes (HOST_PLUMBING_FILES /
    HOST_PLUMBING_DIR_PREFIX above), never a surface a user reads -- an adopting
    repo's own hooks under `.codex/hooks/` stay visible. Left directory-wide, the
    scaffold's `contract/templates/**` matched the interface glob (W4-02 F3).

    Generic host and runtime artifacts are excluded too: host tooling under
    `.herdr/`, dependency trees under `node_modules/`, bytecode under
    `__pycache__/`, vendored lockfiles (`*.lock`) and JSON-lines records
    (`*.jsonl`). None of these is user-authored content, and leaving them in
    the diff would make ritual-scale computation disagree with what reviewers
    and finalize-review actually see."""
    merge_base = branch_base(repo)
    paths: set[str] = set()
    for command in (
        ("diff", "--name-only", merge_base, "HEAD"),
        ("diff", "--name-only", "HEAD"),
        ("diff", "--name-only", "--cached", "HEAD"),
        ("ls-files", "--others", "--exclude-standard"),
    ):
        for line in git_text(repo, *command).splitlines():
            if line.strip() and not _is_host_plumbing(line):
                paths.add(line)
    return paths
