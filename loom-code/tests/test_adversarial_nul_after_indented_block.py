# concern: an unparsable Python file crashes the checker because the tokenizer raises an error the fallback does not catch
"""Attack the untokenizable-Python fallback with NUL bytes after an indented block.

This is the shape an interrupted write leaves. Python 3.12 and 3.13 raise
SystemError here; versions that raise another error, or none, pass.
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

CHECKER = Path(__file__).resolve().parents[2] / "loom-code/skills/coding-style/scripts/checker_minimal.py"


def test_checker_nul_after_indented_block_completes(tmp_path):
    """The comment before the NUL bytes is reported and no traceback appears."""
    path = tmp_path / "padded.py"
    path.write_bytes(b'"""Cap the retries."""\n# fixed the retry\ndef cap():\n    return 1\n\n\x00\x00\n')
    result = subprocess.run([sys.executable, str(CHECKER), str(path)], capture_output=True, text=True, encoding="utf-8")
    assert result.stderr == ""
    assert (result.returncode, result.stdout) == (1, f"{path}:2: change-narration comment: fixed the retry\n")
