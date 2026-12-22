# concern: a comment that starts after code and wraps onto the next line is still judged from its second line
"""Attack the wrapped-comment rule with a comment that starts after code."""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest

CHECKER = Path(__file__).resolve().parents[2] / "loom-code/skills/coding-style/scripts/checker_minimal.py"


@pytest.mark.parametrize("name, body", [
    ("wrap.py", '"""Cap the retries."""\nretry = 1  # The host keeps a\n           # fixed retry budget.\nrun()\n'),
    ("wrap.sh", "# Cap the retries.\n\nretry=1  # The host keeps a\n         # fixed retry budget.\nrun\n"),
    ("wrap.ts", "// Cap the retries.\n\nconst r = 1; // The host keeps a\n             // fixed retry budget.\nrun();\n"),
], ids=["python", "shell", "typescript"])
def test_checker_wrapped_trailing_comment_silent(tmp_path, name, body):
    """The aligned second line of a trailing comment is not a finding of its own."""
    path = tmp_path / name
    path.write_text(body, encoding="utf-8")
    result = subprocess.run([sys.executable, str(CHECKER), str(path)], capture_output=True, text=True, encoding="utf-8")
    assert (result.returncode, result.stdout, result.stderr) == (0, "", "")
