#!/usr/bin/env python3
"""Minimal comment checker for the coding-style skill.

Scope (spec REQ-5): exactly two prohibited patterns, nothing else:
  1. change-narration comments (recording "this change did X": fixed/added/
     removed/updated/changed/refactored/WIP-style history comments)
  2. comments that merely restate what the code does

SQL-specific checks are deferred per spec REQ-5; formatting is delegated to
each language's existing formatter, so neither is checked here.

Importable API: check_text(text) -> list[Finding], each Finding carrying
line_number (1-indexed) plus reason. Thin CLI prints findings and exits
1 when any are found, 0 when clean.
"""
from __future__ import annotations

import re
import sys
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Finding:
    line_number: int
    reason: str


# Case-insensitive whole-word match of change-history markers in a comment.
CHANGE_NARRATION_RE = re.compile(
    r"\b(?:this change|the change|this commit|this PR|WIP|work in progress"
    r"|fixed|added|removed|updated|changed|refactored)\b",
    re.IGNORECASE,
)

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
    return set(re.findall(r"[A-Za-z_][A-Za-z0-9_]*", text))


def _restates_code(comment: str, code: str) -> bool:
    """True when comment merely repeats what `code` does.

    Heuristic: every meaningful word of the comment (stopwords removed) is
    either a plain restatement verb or appears verbatim in the code line.
    """
    c_words = _words(comment) - STOPWORDS
    if not c_words:
        return False
    code_words = _words(code)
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


def check_file(path: Path) -> list[Finding]:
    return check_text(path.read_text(encoding="utf-8", errors="replace"))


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
