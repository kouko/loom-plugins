# concern: the widened single-quote fallback for unparseable Python accepts a string that is not a docstring (empty, or an expression such as "".join) as the file opening
"""Adversarial probe: a Python file that fails to parse is reported as missing
its opening when its first statement is a string ast.get_docstring would
reject, the same verdict the checker gives the parseable file."""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[5]
CHECKER = REPO / "loom-code" / "skills" / "coding-style" / "scripts" / "checker_minimal.py"
MISSING = "missing file-opening description"


@pytest.mark.parametrize("opening", ["''", '"".join(parts)'])
def test_unparseable_nondocstring_string_reported(tmp_path, opening):
    """An empty string or a string expression is no docstring, parse or not."""
    p = tmp_path / "tool.py"
    p.write_text(f"{opening}\ndef broken(:\n", encoding="utf-8")
    proc = subprocess.run([sys.executable, str(CHECKER), str(p)], capture_output=True, text=True)
    assert MISSING in proc.stdout, proc.stdout
