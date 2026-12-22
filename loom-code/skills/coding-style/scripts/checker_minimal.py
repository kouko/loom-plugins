#!/usr/bin/env python3
"""Minimal comment checker for the coding-style skill.

Scope (spec REQ-5): exactly two prohibited comment patterns:
  1. change-narration comments (recording "this change did X": fixed/added/
     removed/updated/changed/refactored/WIP-style history comments)
  2. comments that merely restate what the code does

Those two patterns are read from line comments only (`#` and `//`).

check_file also reports a Python, TypeScript, Shell or Swift file that does
not open with a description: a module docstring for Python, a leading comment
for the others, after an optional shebang. A file without a suffix is
identified by its shebang interpreter (sh, bash, zsh or python). It checks
only that the opening exists, never how it is worded.

SQL-specific checks are deferred per spec REQ-5; formatting is delegated to
each language's existing formatter, so neither is checked here.

Importable API: check_text(text) -> list[Finding] and check_file(path) ->
list[Finding], each Finding carrying line_number (1-indexed) plus reason.
Thin CLI prints check_file's findings and exits 1 when any are found, 0 when
clean.
"""
from __future__ import annotations

import ast
import re
import sys
from ast import literal_eval
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Finding:
    line_number: int
    reason: str


# Case-insensitive match of change-history markers at the start of a comment,
# optionally preceded by a narration-introducing phrase ("this change", "the
# change", "this commit", "this PR", "WIP", "work in progress") or a first-person
# subject ("I", "we", "I've", "we've"). Bare verbs mid-sentence in a why-comment
# are not narration and are not flagged.
CHANGE_NARRATION_RE = re.compile(
    r"^(?:\s*(?:this change|the change|this commit|this PR|WIP|work in progress)"
    r"\s+)?(?:\b(?:I|we|I've|we've)\s+)?"
    r"(?:fixed|added|removed|updated|changed|refactored)\b",
    re.IGNORECASE,
)

# Words that mean the same thing but are spelled differently in a comment
# versus the code it describes (e.g. comment says "counter", code says "count").
WORD_NORMALIZE = {
    "counter": "count",
    "counters": "count",
    "index": "idx",
    "indexes": "idx",
    "indices": "idx",
    "iterator": "iter",
    "iterators": "iter",
}

# Verbs that may appear in a restatement comment without proving it explains
# "why"; any comment word that is either such a verb or appears verbatim in
# the following code line makes the comment a pure restatement.
RESTATEMENT_VERBS = {
    "increment", "decrement", "initialize", "create", "delete", "set",
    "assign", "update", "modify", "change", "add", "append", "remove",
    "call", "return", "log", "print", "check", "verify", "parse", "read",
    "write", "load", "store", "open", "close", "start", "stop", "reset",
    "clear", "copy", "filter", "map", "sort", "reverse", "count",
}

# Function words that do not signal intent (why / because / since / note).
STOPWORDS = {
    "the", "a", "an", "is", "are", "was", "were", "be", "been", "being",
    "to", "of", "in", "on", "for", "and", "or", "but", "with", "by", "at",
    "from", "into", "after", "before", "over", "under", "via", "per", "has",
    "have", "had", "do", "does", "did", "not", "no", "so", "then", "than",
    "when", "while", "this", "that", "these", "those", "it", "its", "we",
    "you", "he", "she", "they", "them", "i", "just", "only", "also", "still",
}


def _line_comment(stripped: str) -> str | None:
    """Return the comment text for a `#` or `//` line comment, else None."""
    if stripped.startswith("#"):
        return stripped[1:].strip()
    if stripped.startswith("//"):
        return stripped[2:].strip()
    return None


def _words(text: str) -> set[str]:
    return {w.lower() for w in re.findall(r"[A-Za-z_][A-Za-z0-9_]*", text)}


def _normalize(word: str) -> str:
    return WORD_NORMALIZE.get(word, word)


def _restates_code(comment: str, code: str) -> bool:
    """True when comment merely repeats what `code` does.

    Heuristic: every meaningful word of the comment (stopwords removed) is
    either a plain restatement verb or appears verbatim (after normalization)
    in the code line. Related words like comment "counter" vs code "count"
    are normalized before comparison.
    """
    c_words = {_normalize(w) for w in _words(comment)} - STOPWORDS
    if not c_words:
        return False
    code_words = {_normalize(w) for w in _words(code)}
    return all(w in code_words or w in RESTATEMENT_VERBS for w in c_words)


def check_text(text: str) -> list[Finding]:
    """Scan `text` for prohibited comment patterns, oldest finding first."""
    lines = text.splitlines()
    findings: list[Finding] = []
    for i, line in enumerate(lines):
        stripped = line.strip()
        comment = _line_comment(stripped)
        if comment is None:
            continue
        if not comment:
            continue

        if CHANGE_NARRATION_RE.search(comment):
            findings.append(
                Finding(i + 1, f"change-narration comment: {comment}")
            )
            continue

        next_code = None
        for j in range(i + 1, len(lines)):
            tail = lines[j].strip()
            if not tail or tail.startswith("#") or tail.startswith("//"):
                continue
            next_code = tail
            break
        if next_code is not None and _restates_code(comment, next_code):
            findings.append(
                Finding(i + 1, f"restatement comment: {comment}")
            )
    return findings


PYTHON_SUFFIXES = {".py"}
TYPESCRIPT_SUFFIXES = {".ts", ".tsx", ".mts", ".cts"}
SHELL_SUFFIXES = {".sh", ".bash", ".zsh"}
SWIFT_SUFFIXES = {".swift"}
MISSING_OPENING = "missing file-opening description"


def _first_line_after_shebang(text: str) -> str | None:
    """Return the first non-blank line, skipping one leading `#!` line."""
    lines = text.splitlines()
    if lines and lines[0].startswith("#!"):
        lines = lines[1:]
    for line in lines:
        if line.strip():
            return line.strip()
    return None


# One str literal plus the blanks after it, read in a single pass. `unclosed` is
# set when a triple-quoted literal runs to the end of the file, or when text
# touches its closing quotes: those quotes then most likely open a later string.
STRING_LITERAL_RE = re.compile(
    r"""[rRuU]?(?:
        (?P<quote>"{3}|'{3})(?:\\.|[^\\])*?
        (?:(?P<unclosed>(?P=quote)(?=[\w"'])|\\?\Z)|(?P=quote))
        |"(?:\\.|[^"\\\n])*"
        |'(?:\\.|[^'\\\n])*'
    )(?:[ \t\f]|\\\n)*""",
    re.DOTALL | re.VERBOSE,
)


def _opens_with_docstring(text: str) -> bool:
    """True when the first statement of `text` is only a non-blank str literal."""
    end = 0
    while literal := STRING_LITERAL_RE.match(text, end):
        if literal["unclosed"] is not None:
            return True
        end = literal.end()
    if end == 0 or text[end:end + 1] not in ("", "\n", "#", ";"):
        return False
    try:
        return bool(literal_eval(text[:end]).strip())
    except (SyntaxError, ValueError):
        # A bad escape or a NUL byte inside the literal: it is not blank.
        return True


def _python_has_docstring(text: str) -> bool:
    try:
        return bool((ast.get_docstring(ast.parse(text)) or "").strip())
    except (SyntaxError, ValueError, RecursionError):
        # Code that does not parse still shows its opening as text: skip the
        # shebang, encoding and other leading `#` lines. Older Pythons (3.9)
        # raise ValueError, not SyntaxError, for a NUL byte; a very deep
        # expression raises RecursionError.
        return _opens_with_docstring(text[re.match(r"(?:\s|#.*)*", text).end():])


def _shebang_suffix(text: str) -> str:
    """Map a `#!` interpreter to the suffix its rules use, e.g. bash -> .sh; "" if unknown."""
    lines = text.splitlines()
    if not lines or not lines[0].startswith("#!"):
        return ""
    words = lines[0][2:].split()
    if words and Path(words[0]).name == "env":
        words = [w for w in words[1:] if not w.startswith("-")]
    interpreter = Path(words[0]).name if words else ""
    if interpreter in ("sh", "bash", "zsh"):
        return ".sh"
    if re.fullmatch(r"python[0-9.]*", interpreter):
        return ".py"
    return ""


def _has_opening(path: Path, text: str) -> bool:
    """True when the file opens with a description, or its language is unchecked."""
    # Editors on Windows save a UTF-8 byte-order mark; it precedes the opening
    # without being part of it.
    text = text.removeprefix("\ufeff")
    suffix = path.suffix.lower() or _shebang_suffix(text)
    first = _first_line_after_shebang(text)
    if first is None:
        return True
    if suffix in PYTHON_SUFFIXES:
        return _python_has_docstring(text)
    if suffix in TYPESCRIPT_SUFFIXES:
        return first.startswith(("/*", "//"))
    if suffix in SHELL_SUFFIXES:
        return first.startswith("#") and not first.startswith("#!")
    if suffix in SWIFT_SUFFIXES:
        return first.startswith(("//", "/*"))
    return True


def check_file(path: Path) -> list[Finding]:
    """Scan the file at `path`: its file opening first, then check_text's findings."""
    text = path.read_text(encoding="utf-8", errors="replace")
    opening = [] if _has_opening(path, text) else [Finding(1, MISSING_OPENING)]
    return opening + check_text(text)


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python3 checker_minimal.py <file>", file=sys.stderr)
        return 2
    path = Path(sys.argv[1])
    if not path.is_file():
        print(f"File not found: {path}", file=sys.stderr)
        return 2
    findings = check_file(path)
    for f in findings:
        print(f"{path}:{f.line_number}: {f.reason}")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
