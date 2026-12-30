#!/usr/bin/env python3
"""A runtime prose contract cites only what ships with it.

Scans `loom-code/skills/**/*.md`, `loom-code/agents/*.md` (non-recursive —
that directory is flat), `loom-code/references/*.md`, `loom-design/skills/**/*.md`,
`loom-code/contract/templates/*.md`, and `loom-workflow/skills/**/*.md` for a
backtick-quoted citation of a file under THIS repository's `docs/`
development records (a dated entry under `specs/`, `plans/`, `audits/`,
`design/`, `research/`, `dogfood/`, `backlog/`, or a named entry under
`memory/`, etc.) — a path applicable only in this repository
(`loom-plugins`) itself, never in a repo that merely installed loom. Only `.md` files are scanned: a `.py`
or `.sh` comment reaches no model, so those are out of scope by design.

A citation counts wherever it appears — backticked or in plain prose. An
earlier revision extracted only from backtick spans, claiming those were the
shape every real citation uses. That was false, and it left the gate blind: a
dated record cited in bare prose sat three lines from a backticked one and the
checker printed OK. External URLs containing `docs/` are excluded by the
`docs/loom` prefix filter instead, which is what actually did that work all
along — no URL in this corpus contains `docs/loom`.

The exemption boundary is PROTOCOL versus RECORD, not directory versus
filename. A path loom defines for every host repository is exempt whatever
its shape; a path naming one of THIS repository's development records is a
citation, whichever directory holds it. Concretely, a `docs/loom/...`
candidate is exempt (never a citation) when any of these hold:

  - it names a directory, not a file — its final path segment carries no
    extension (e.g. `docs/loom/plans/`, `docs/loom/memory`, `docs/loom/`,
    `docs/loom/spec/`, `docs/**`) AND no path segment carries a literal
    `YYYY-MM-DD`. Any store loom scaffolds for a host repo is exempt this
    way, whatever the store is named; a dated folder such as
    `docs/loom/archive/2026-08-13-some-change` is one of THIS repo's
    records and is banned, directory or not. The closed protocol-filename
    list below is for named FILES only;
  - it contains a `<...>` template placeholder, or is the `docs/**` glob —
    a grammar SHAPE the host repo will instantiate, not a citation of an
    existing document (e.g. `docs/loom/specs/<date>-<topic>.md`,
    `docs/loom/discovery/<date>-<slug>/evidence.md`,
    `docs/loom/spec/<capability>/README.md`);
  - its final path segment is one of the closed protocol filenames a
    host repo owns, including legacy documents: `PRINCIPLES.md`, `PURPOSE.md`, `KICKOFF-DEFAULTS.md`,
    `INDEX.md`, `DESIGN.md`, `QUEUE.toml`, a store's own `README.md`,
    `ui-flows.md`, `queue-state.json` — or the path ends in the specific
    `spec/MODEL.md` (that literal parent+file pair only, not any
    `MODEL.md` anywhere).

Everything else naming a real file under `docs/loom/` is BANNED: a citation
of this repository's own development record.

`DEBT_LIST` is a shrink-only literal naming every file known to violate. It
is empty: every file it once named was cleaned or deleted, so nothing may be
added and any violation fails.
`evaluate()` fails on EITHER direction of drift: a violating file absent
from `DEBT_LIST` (a new violation slipped in), or a listed file that no
longer violates (the list must be edited down as files are cleaned, never
left to over-claim debt that no longer exists).

Stdlib only.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

# (relative-to-repo-root directory, recursive?) pairs defining the scan
# scope. `loom-code/agents` is intentionally non-recursive — that
# directory is flat by this repo's own skill-structure convention.
_SCOPE_DIRS: tuple[tuple[str, bool], ...] = (
    ("loom-code/skills", True),
    ("loom-code/agents", False),
    ("loom-code/references", False),
    ("loom-design/skills", True),
    ("loom-code/contract/templates", False),
    ("loom-code/contract", False),
    ("loom-workflow/skills", True),
)

# One backtick-delimited span, single line (every real citation in this
# corpus is written this way; a triple-backtick fenced block spanning
# multiple lines is not a citation site in this corpus).
_BACKTICK_RE = re.compile(r"`([^`\n]+)`")

# A `docs/...`-shaped candidate inside a backtick span, up to the next
# whitespace — isolates the path out of a longer backticked command
# (e.g. `` `git add docs/loom/archive/<date>-<change-id>/` ``).
# Path-shaped characters only. `docs/\S*` was safe while extraction ran
# inside backtick spans, whose delimiters were already stripped; scanning
# plain text it swallowed the trailing backtick, comma or paren and broke the
# protocol-basename comparison (`PRINCIPLES.md\`` != `PRINCIPLES.md`).
_DOCS_CANDIDATE_RE = re.compile(r"docs/[A-Za-z0-9_.<>*/-]+")

# A literal `YYYY-MM-DD` inside a path segment: the mark of one dated
# record rather than a store. Directory citations carrying one are banned.
_DATED_SEGMENT_RE = re.compile(r"/\d{4}-\d{2}-\d{2}")

# Trailing `:<line>` or `:<line>-<line>` citation-line suffix, stripped
# before classifying (it never changes exempt/banned status).
_TRAILING_LINE_RE = re.compile(r":\d+(?:-\d+)?$")

# A `<...>` template placeholder segment — the signal a candidate is a
# grammar SHAPE, not a citation of an existing document.
_PLACEHOLDER_RE = re.compile(r"<[^>]+>")

# The closed protocol-filename list includes legacy host-owned documents;
# membership does not require or scaffold a file. `README.md` covers a store's own
# README (`docs/loom/backlog/README.md`, `docs/loom/memory/README.md`,
# ...); `spec/MODEL.md` is handled separately below since it is a
# specific parent+file pair, not a bare basename.
_PROTOCOL_BASENAMES = frozenset(
    {
        "PRINCIPLES.md",
        "PURPOSE.md",  # Legacy host-owned file; new scaffolding is retired.
        "KICKOFF-DEFAULTS.md",
        # Mechanism population every adopting repo keeps at
        # `docs/loom/evidence/mechanisms.yaml` — a scaffolded store path,
        # not a development record.
        "mechanisms.yaml",
        "INDEX.md",
        "DESIGN.md",
        "ARCHITECTURE.md",
        "QUEUE.toml",
        "README.md",
        "ui-flows.md",
        "queue-state.json",
        # Generated index of the backlog store in an adopting repo.
        "BACKLOG.md",
        # Adversarial-audit instance store; every adopting repo owns one at
        # `docs/loom/evidence/attack-catalogue.md` alongside mechanisms.yaml.
        "attack-catalogue.md",
    }
)


def classify_citation(candidate: str) -> str:
    """Return `"exempt"` or `"banned"` for one extracted `docs/...` candidate.

    See the module docstring for the full protocol-versus-record rule this
    implements.
    """
    path = _TRAILING_LINE_RE.sub("", candidate)
    if "**" in path or _PLACEHOLDER_RE.search(path):
        return "exempt"
    if path.endswith("spec/MODEL.md"):
        return "exempt"
    stripped = path.rstrip("/")
    basename = stripped.rsplit("/", 1)[-1]
    if basename in _PROTOCOL_BASENAMES:
        return "exempt"
    if "." not in basename:
        # A bare directory citation. Exempt as a loom-scaffolded store —
        # UNLESS a segment carries a literal date, which means it names one
        # specific record rather than a store every host repo owns:
        # `docs/loom/archive/2026-08-13-some-change` is this repo's history,
        # `docs/loom/backlog` is anyone's store. Placeholder shapes such as
        # `docs/loom/discovery/<date>-<slug>` never reach here — the `<...>`
        # rule above exempts them first.
        if _DATED_SEGMENT_RE.search(stripped):
            return "banned"
        return "exempt"
    return "banned"


def extract_docs_candidates(text: str) -> list[str]:
    """Return every `docs/loom/...`-shaped candidate in `text`.

    Scans the WHOLE text, not only backtick spans. An earlier revision
    extracted only from inside backticks, on the stated ground that backticks
    were "the shape every real citation in this corpus uses". That was false:
    a whole-branch reviewer found a dated record cited in plain prose three
    lines from a backticked one, invisible to the gate. Since the gate exists
    to catch every new citation, a contributor omitting backticks defeated it
    entirely and the script still printed OK.

    The backtick constraint had been added to exclude external URLs
    containing `docs/`, but the prefix filter below already does that: the two
    such URLs in this corpus are `.../docs/core/display/material` and
    `.../docs/en/workflows.md`, neither of which starts `docs/loom`. No URL in
    this corpus contains `docs/loom`, so scanning plain text costs nothing.

    Only candidates that could plausibly be one of this repo's `docs/loom`
    citations are returned — `docs/loom...`, the `docs/**` glob, or a
    `docs/<placeholder>...` shape.
    """
    candidates: list[str] = []
    for cand_match in _DOCS_CANDIDATE_RE.finditer(text):
            cand = cand_match.group(0).rstrip(".,;:-")
            if (
                cand.startswith("docs/loom")
                or cand.startswith("docs/**")
                or cand.startswith("docs/<")
            ):
                candidates.append(cand)
    return candidates


def find_banned_citations(text: str) -> list[str]:
    """Return every BANNED `docs/...` citation candidate found in `text`."""
    return [
        cand
        for cand in extract_docs_candidates(text)
        if classify_citation(cand) == "banned"
    ]


def iter_scope_files(repo_root: Path) -> list[Path]:
    """Every `.md` file under the scan scope, sorted for determinism."""
    files: list[Path] = []
    for rel_dir, recursive in _SCOPE_DIRS:
        base = repo_root / rel_dir
        if not base.is_dir():
            continue
        pattern = "**/*.md" if recursive else "*.md"
        files.extend(base.glob(pattern))
    return sorted(files)


def scan_repo(repo_root: Path) -> dict[str, list[str]]:
    """Map repo-root-relative posix path -> its banned citations, for every
    scoped file that has at least one. A file with zero banned citations is
    absent from the result (it does not violate)."""
    violators: dict[str, list[str]] = {}
    for path in iter_scope_files(repo_root):
        text = path.read_text(encoding="utf-8")
        banned = find_banned_citations(text)
        if banned:
            violators[path.relative_to(repo_root).as_posix()] = banned
    return violators


def evaluate(
    actual_violators: set[str], debt_list: frozenset[str]
) -> tuple[bool, list[str]]:
    """Compare the files that actually violate today against `debt_list`.

    Fails in EITHER direction: a violating file missing from `debt_list`
    (a new violation), or a listed file that no longer violates (the list
    must shrink as files are cleaned, never be left stale). Returns
    `(ok, messages)`; `ok` is `True` only when the two sets match exactly.
    """
    unlisted = sorted(actual_violators - debt_list)
    stale = sorted(debt_list - actual_violators)
    messages = [f"NEW VIOLATION (not in debt list): {f}" for f in unlisted]
    messages += [
        f"STALE DEBT ENTRY (no longer violates, remove from DEBT_LIST): {f}"
        for f in stale
    ]
    return (len(messages) == 0, messages)


# Shrink-only and now empty — see the module docstring. Fix a new violation in
# the file that carries it; never add an entry here.
DEBT_LIST: frozenset[str] = frozenset()


# Only Claude Code substitutes this token in skill text; Codex CLI and
# Antigravity CLI pass it through literally. A scoped contract that names it
# (braced or not) must also carry OTHER_HOST_MARKER in a prose clause that
# locates the plugin root (e.g. "on any other host it is the directory two
# levels above this SKILL.md"). No debt list: every live file was fixed when
# the rule landed.
PLUGIN_ROOT_TOKEN = "${CLAUDE_PLUGIN_ROOT}"
OTHER_HOST_MARKER = "on any other host"

_PLUGIN_ROOT_TOKEN_RE = re.compile(r"\$\{?CLAUDE_PLUGIN_ROOT\b")
# A fenced code block: an example, not prose the reader follows.
_CODE_FENCE_RE = re.compile(r"^[ \t]*(`{3,}|~{3,}).*?^[ \t]*\1", re.M | re.S)
# Clause boundary: sentence end or semicolon. Colons and dashes stay inside a
# clause — live fallbacks read "on any other host: the ... directory".
_CLAUSE_SPLIT_RE = re.compile(r"[.;!?](?:\s|$)")
# The location a fallback clause must give: a count of levels above/up from a
# file, or the directory that holds a named file.
_LOCATION_RE = re.compile(r"\blevels (?:above|up)\b|\bholding\b|\bthat holds\b")
_NEGATION_RE = re.compile(r"\b(?:no|not|never|cannot|none)\b|n't\b")

# Plugin-level reference directories hold runtime prose too; the fallback
# lint covers them in addition to the citation scope.
_FALLBACK_EXTRA_DIRS: tuple[str, ...] = (
    "loom-code/references",
    "loom-design/references",
    "loom-workflow/references",
)


def lacks_other_host_fallback(text: str) -> bool:
    """True when `text` names the Claude-only plugin-root token without an
    other-host fallback clause: outside fenced code, one clause holding the
    marker and a location (`levels above`/`levels up`, or the directory
    `holding`/`that holds` a file), with no negation. Whitespace is collapsed
    so wrapped prose still matches; case is ignored."""
    if not _PLUGIN_ROOT_TOKEN_RE.search(text):
        return False
    prose = " ".join(_CODE_FENCE_RE.sub(" ", text).split()).lower()
    for clause in _CLAUSE_SPLIT_RE.split(prose):
        if (
            OTHER_HOST_MARKER in clause
            and _LOCATION_RE.search(clause)
            and not _NEGATION_RE.search(clause)
        ):
            return False
    return True


def _runtime_prose_files(repo_root: Path) -> list[Path]:
    """Citation scope plus the plugin `references/` directories, sorted."""
    files = set(iter_scope_files(repo_root))
    for rel_dir in _FALLBACK_EXTRA_DIRS:
        base = repo_root / rel_dir
        if base.is_dir():
            files.update(base.glob("*.md"))
    return sorted(files)


def scan_plugin_root_fallbacks(repo_root: Path) -> list[str]:
    """Repo-root-relative posix paths of scoped files (citation scope plus the
    plugin `references/` directories) that lack the fallback."""
    return [
        path.relative_to(repo_root).as_posix()
        for path in _runtime_prose_files(repo_root)
        if lacks_other_host_fallback(path.read_text(encoding="utf-8"))
    ]


# An interpreter run on a `scripts/` path with no anchor resolves against the
# agent's working directory, not the skill folder, on every host. Anchored
# forms (`<skill-dir>/scripts/...`, `${CLAUDE_SKILL_DIR}/scripts/...`) never
# match: the path must start at `scripts/` or `./scripts/`. Fenced code is
# scanned too — agents copy commands out of fences. No debt list.
# Interpreter names match case-sensitively (`python`, `python3`, `python3.12`,
# `bash`, `sh`) so prose like "Python scripts/ folder" is not a command.
# Interpreter flags (`-u`, `-X utf8`, `-W error`) and a quoted path still run
# the bare path. A backslash-continued command is joined before matching.
_BARE_SCRIPT_RE = re.compile(
    r"(?<![\w-])(?:python(?:3(?:\.\d+)?)?|bash|sh)"
    r"(?:[ \t]+(?:-[XW][ \t]*[^\s\"'-]\S*|-[A-Za-z]+))*"
    r"[ \t]+[\"']?(?:\./)?scripts/"
)


def find_bare_script_paths(text: str) -> list[int]:
    """1-based line numbers in `text` running a bare `scripts/` path. A
    backslash-continued command reports its first line."""
    hits: list[int] = []
    lines = text.splitlines()
    index = 0
    while index < len(lines):
        start = index
        command = lines[index]
        while command.endswith("\\") and index + 1 < len(lines):
            index += 1
            command = command[:-1] + " " + lines[index]
        if _BARE_SCRIPT_RE.search(command):
            hits.append(start + 1)
        index += 1
    return hits


def scan_bare_script_paths(repo_root: Path) -> list[str]:
    """`path:line` entries, over the fallback scope, that run a bare
    `scripts/` path."""
    return [
        f"{path.relative_to(repo_root).as_posix()}:{number}"
        for path in _runtime_prose_files(repo_root)
        for number in find_bare_script_paths(path.read_text(encoding="utf-8"))
    ]


def find_repo_root(start: Path) -> Path:
    """Walk up from `start` to the nearest `.git` dir; else cwd."""
    current = start.resolve()
    for parent in (current, *current.parents):
        if (parent / ".git").exists():
            return parent
    return Path.cwd()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description=(
            "Check that every runtime prose contract under the scope "
            "cites only files that ship with it, against a shrink-only "
            "debt list of today's known violators."
        )
    )
    parser.add_argument(
        "--repo-root",
        type=Path,
        default=None,
        help="repo root to scan (default: nearest .git ancestor of this script)",
    )
    args = parser.parse_args(argv)

    repo_root = args.repo_root or find_repo_root(Path(__file__).parent)
    actual = scan_repo(repo_root)
    ok, messages = evaluate(set(actual.keys()), DEBT_LIST)

    if not ok:
        for message in messages:
            print(message, file=sys.stderr)
        # New violations carry their offending citations for the fixer.
        for rel_path in sorted(set(actual) - DEBT_LIST):
            for cand in actual[rel_path]:
                print(f"    {rel_path}: {cand}", file=sys.stderr)
        return 1

    no_fallback = scan_plugin_root_fallbacks(repo_root)
    if no_fallback:
        for rel_path in no_fallback:
            print(
                f"PLUGIN ROOT WITHOUT OTHER-HOST FALLBACK: {rel_path} names "
                f"{PLUGIN_ROOT_TOKEN} but no prose clause says "
                f"'{OTHER_HOST_MARKER}' with where the plugin root is",
                file=sys.stderr,
            )
        return 1

    bare_scripts = scan_bare_script_paths(repo_root)
    if bare_scripts:
        for location in bare_scripts:
            print(
                f"BARE BUNDLED-SCRIPT PATH: {location} runs scripts/ relative "
                "to the working directory; anchor it as <skill-dir>/scripts/",
                file=sys.stderr,
            )
        return 1

    print(
        f"OK: {len(DEBT_LIST)} known-violating files unchanged, "
        "no new contract citations of this repo's records."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
