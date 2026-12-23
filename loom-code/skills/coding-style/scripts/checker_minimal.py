#!/usr/bin/env python3
"""Minimal comment checker for the coding-style skill.

Scope (spec REQ-5): exactly two prohibited comment patterns:
  1. change-narration comments (recording "this change did X": fixed/added/
     removed/updated/changed/refactored/WIP-style history comments)
  2. comments that merely restate what the code does

Those two patterns are read from lines holding only a `#` or `//` comment.
A comment line continues the comment above when it has the same marker in the
same column. The whole comment is judged once and reported at its first line;
lines continuing a comment that follows code are not judged, as that comment is
not. An empty comment line ends a comment, and a leading shebang is not part of
one. In Python only real comments count, not string content; Python that does
not tokenize is scanned like the other languages, where every line starting
with a marker counts.

check_file also reports a Python, TypeScript, Shell or Swift file that does
not open with a description: a module docstring for Python, a leading comment
for the others, after an optional shebang. A file without a suffix is
identified by its shebang interpreter (sh, bash, zsh or python). It checks
only that the opening exists, never how it is worded.

SQL-specific checks are deferred per spec REQ-5; formatting is delegated to
each language's existing formatter, so neither is checked here.

Importable API: check_text(text, suffix="") -> list[Finding] and
check_file(path) -> list[Finding], each Finding carrying line_number
(1-indexed) plus reason.
Thin CLI prints check_file's findings and exits 1 when any are found, 0 when
clean.
"""
from __future__ import annotations

import ast
import io
import re
import sys
import tokenize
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


def _python_comment_columns(text: str) -> dict[int, int] | None:
    """Map each 0-indexed row to its comment's column, or None if `text` does not tokenize."""
    try:
        return {
            token.start[0] - 1: token.start[1]
            for token in tokenize.generate_tokens(io.StringIO(text).readline)
            if token.type == tokenize.COMMENT
        }
    except (tokenize.TokenError, SyntaxError, ValueError, SystemError):
        # Which of these a broken file raises differs between Python versions:
        # 3.12 and 3.13 raise SystemError for a NUL byte after an indented block.
        return None


def _comment_lines(text: str, suffix: str) -> list[tuple[str | None, bool]]:
    """Return each line's comment text and whether it continues the comment above.

    The text is None for a line that is not only a comment. A comment continues
    the one above when both have the same marker in the same column; the one
    above may follow code. Outside tokenized Python, a marker inside a string
    in that column of the code above is taken for a comment.
    """
    tokens = _python_comment_columns(text) if suffix in PYTHON_SUFFIXES else None
    result: list[tuple[str | None, bool]] = []
    above, above_column = "", None
    # Newline only, as the tokenizer counts lines: splitlines() also splits on
    # a form feed, which would shift every later line number.
    for row, line in enumerate(text.split("\n")):
        if row == 0 and line.startswith("#!"):
            result.append((None, False))
            continue
        column = len(line) - len(line.lstrip())
        comment = _line_comment(line.strip())
        if tokens is not None and tokens.get(row) != column:
            comment = None
        continues = (
            bool(comment)
            and above_column in (None, column)
            and above[column:column + 1] == line[column]
            and bool(_line_comment(above[column:].strip()))
        )
        result.append((comment, continues))
        above = line
        # None: the column of a comment after code is unknown without tokens.
        above_column = column if comment is not None else None
        if tokens is not None:
            above_column = tokens.get(row, -1)
    return result


def check_text(text: str, suffix: str = "") -> list[Finding]:
    """Scan `text` for prohibited comment patterns, oldest finding first.

    A `.py` suffix limits the scan to real Python comments; any other value
    reads every line that starts with a comment marker.
    """
    lines = text.split("\n")
    comments = _comment_lines(text, suffix)
    findings: list[Finding] = []
    for start, (first, continues) in enumerate(comments):
        if not first or continues:
            continue
        end = start + 1
        while end < len(lines) and comments[end][1]:
            end += 1
        # splitlines() keeps a finding on one output line even when the
        # comment holds a form feed or another line separator.
        comment = " ".join("\n".join(c for c, _ in comments[start:end] if c).splitlines())

        if CHANGE_NARRATION_RE.search(comment):
            findings.append(
                Finding(start + 1, f"change-narration comment: {comment}")
            )
            continue

        next_code = next(
            (lines[j].strip() for j in range(end, len(lines))
             if comments[j][0] is None and lines[j].strip()),
            None,
        )
        if next_code is not None and _restates_code(comment, next_code):
            findings.append(
                Finding(start + 1, f"restatement comment: {comment}")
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


# A closed '...' or "..." literal with only blanks, a comment or `;` after it.
SINGLE_QUOTED_STATEMENT_RE = re.compile(
    r"""([rRuU]?(["'])(?:\\.|(?!\2)[^\\])*\2)\s*(?:[#;]|$)"""
)


def _is_single_quoted_docstring(line: str) -> bool:
    """True when `line` is a statement made of one non-blank '...' or "..." str literal."""
    statement = SINGLE_QUOTED_STATEMENT_RE.match(line)
    if statement is None:
        return False
    try:
        return bool(literal_eval(statement[1]).strip())
    except (SyntaxError, ValueError):
        # A bad escape or a NUL byte inside the literal: it is not blank.
        return True


def _python_has_docstring(text: str) -> bool:
    try:
        return bool((ast.get_docstring(ast.parse(text)) or "").strip())
    except (SyntaxError, ValueError, RecursionError, MemoryError):
        # Code that does not parse still shows its opening as text: skip the
        # shebang, encoding and other leading `#` lines. Older Pythons (3.9)
        # raise ValueError, not SyntaxError, for a NUL byte; a very deep
        # expression raises RecursionError or MemoryError.
        for line in text.splitlines():
            stripped = line.strip()
            if not stripped or stripped.startswith("#"):
                continue
            # Triple quotes alone count: where a docstring that broke the parse
            # was meant to end cannot be known.
            if re.match(r"[rRuU]?(\"\"\"|''')", stripped):
                return True
            return _is_single_quoted_docstring(stripped)
        return False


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


def _has_opening(suffix: str, text: str) -> bool:
    """True when the file opens with a description, or its language is unchecked."""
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
    # Editors on Windows save a UTF-8 byte-order mark; it precedes the file's
    # first line without being part of it.
    text = text.removeprefix("\ufeff")
    suffix = path.suffix.lower() or _shebang_suffix(text)
    opening = [] if _has_opening(suffix, text) else [Finding(1, MISSING_OPENING)]
    return opening + check_text(text, suffix)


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
