"""Test which lines the coding-style checker judges as a comment.

Python string content is not a comment, and a comment wrapped over adjacent
lines in the same column is judged once, from its first line. Every case runs the checker's CLI.
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest

CHECKER = Path(__file__).resolve().parents[1] / "skills" / "coding-style" / "scripts" / "checker_minimal.py"
OPENING = '"""Count the retries the deploy hook makes."""\n'


def _findings(path: Path, body: str) -> list[str]:
    """Write `body` to `path` and return the checker's output without the path prefix."""
    path.write_text(body, encoding="utf-8")
    result = subprocess.run(
        [sys.executable, str(CHECKER), str(path)], capture_output=True, text=True, encoding="utf-8"
    )
    assert result.stderr == ""
    # Split on newlines alone: a form feed inside a finding is not a new line.
    lines = result.stdout.split("\n")[:-1]
    assert result.returncode == (1 if lines else 0)
    return [line.removeprefix(f"{path}:") for line in lines]


@pytest.mark.parametrize("name, body", [
    ("intent.py", OPENING + 'TEXT = """\n# Problem\n// fixed the retry\nProblem\n"""\n'),
    ("intent", "#!/usr/bin/env python3\n" + OPENING + 'TEXT = """\n# fixed the retry\n"""\n'),
    ("bom.py", "\ufeff" + OPENING + 'TEXT = """\n# fixed the retry\n"""\n'),
    ("trailing.py", OPENING + 'TEXT = """\n# fixed the retry"""  # noqa\n'),
], ids=["suffix", "shebang", "byte-order-mark", "comment-after-string"])
def test_python_string_lines_silent(tmp_path, name, body):
    """Lines inside a Python string are content, whatever marker they start with."""
    assert _findings(tmp_path / name, body) == []


@pytest.mark.parametrize("name, body, expected", [
    ("real.py", OPENING + 'TEXT = """\n# Problem\n"""\n# fixed the retry\nretry = 1\n',
     "5:"),
    ("form_feed.py", OPENING + 'TEXT = "a"\n\f\n# fixed the retry\nretry = 1\n', "4:"),
    ("shebang.sh", "#!/bin/bash\n# fixed the retry\nretry=1\n", "2:"),
    ("after_empty.py", OPENING + "# Retries are capped.\n#\n# fixed the retry\nretry = 1\n", "4:"),
], ids=["python", "form-feed", "after-shebang", "after-empty-comment"])
def test_real_comment_reported(tmp_path, name, body, expected):
    """A comment outside a string is reported at its own line number."""
    assert _findings(tmp_path / name, body) == [f"{expected} change-narration comment: fixed the retry"]


@pytest.mark.parametrize("body, line", [
    ("retry = 1  # The host keeps a budget.\n# fixed the retry\nrun()\n", 3),
    ("if retry:\n    # The host keeps a budget.\n# fixed the retry\n    run()\n", 4),
    ('retry = "a # b"\n           # fixed the retry\nrun()\n', 3),
], ids=["below-trailing-comment", "below-indented-comment", "below-marker-in-string"])
def test_comment_not_aligned_with_one_above_reported(tmp_path, body, line):
    """A comment that does not line up with a comment above it is judged on its own."""
    assert _findings(tmp_path / "column.py", OPENING + body) == [
        f"{line}: change-narration comment: fixed the retry"
    ]


@pytest.mark.parametrize("name, body", [
    ("narration.py", OPENING + "# Hosts differ, so the\n# fixed runner records it.\nretry = 1\n"),
    ("restatement.sh", "# The payload was unreadable (no path\n# to check)\ncheck\n"),
    ("bom.sh", "\ufeff# The host keeps a\n# fixed retry budget.\nretry=1\n"),
], ids=["narration", "restatement", "byte-order-mark"])
def test_wrapped_line_silent(tmp_path, name, body):
    """The second line of a wrapped comment is not judged on its own."""
    assert _findings(tmp_path / name, body) == []


@pytest.mark.parametrize("comment, reason", [
    ("# fixed the retry\n# after the outage\n", "change-narration comment: fixed the retry after the outage"),
    ("# set the\n# retry\n", "restatement comment: set the retry"),
], ids=["narration", "restatement"])
def test_first_line_narration_reported(tmp_path, comment, reason):
    """A wrapped comment that is a violation is one finding, at its first line."""
    assert _findings(tmp_path / "wrapped.py", OPENING + comment + "retry = 1\n") == [f"2: {reason}"]


@pytest.mark.parametrize("name, body, text", [
    ("propose.py", OPENING + "# Filter to skill A only\nonly_a = filter(results, skill='A')\n",
     "Filter to skill A only"),
    ("refs.ts", "// Resolve note references.\n\n// Add to existingFiles\nexistingFiles.add(path);\n",
     "Add to existingFiles"),
], ids=["python", "typescript"])
def test_measured_true_kept(tmp_path, name, body, text):
    """Restatements of the kind measured as correct on 2026-12-22 are still reported."""
    [finding] = _findings(tmp_path / name, body)
    assert finding.endswith(f": restatement comment: {text}")


@pytest.mark.parametrize("rest", [
    'TEXT = """never closed\n',
    "TEXT = " + "lambda: " * 5000 + "1\n",
], ids=["tokenizer-rejects", "parser-runs-out-of-memory"])
def test_untokenizable_python_completes(tmp_path, rest):
    """Python the tokenizer or the parser rejects is still scanned."""
    body = OPENING + "# fixed the retry\nretry = 1\n" + rest
    assert _findings(tmp_path / "broken.py", body) == ["2: change-narration comment: fixed the retry"]
