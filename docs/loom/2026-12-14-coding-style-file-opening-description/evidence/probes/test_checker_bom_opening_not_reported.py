"""Adversary probe: a UTF-8 BOM before a real file opening must not be reported as missing."""
# concern: false positive — a file whose opening is preceded by a UTF-8 byte-order mark is reported as missing its opening
import subprocess
import sys
from pathlib import Path

import pytest

CHECKER = Path(__file__).resolve().parents[5] / "loom-code/skills/coding-style/scripts/checker_minimal.py"
BOM = b"\xef\xbb\xbf"


@pytest.mark.parametrize("name, body", [
    ("tool.py", b'"""Print the greeting the deploy hook expects."""\nprint("hi")\n'),
    ("tool.ts", b"// Format the greeting the deploy hook expects.\nexport const greeting = 'hi';\n"),
    ("tool.swift", b'// Format the greeting the deploy hook expects.\nlet greeting = "hi"\n'),
])
def test_checker_bom_opening_not_reported(tmp_path, name, body):
    """A file that opens with a description after a UTF-8 BOM exits 0 with no missing-opening finding.

    Editors on Windows save a BOM; Python itself runs such a module and keeps its
    docstring, so the opening is present and acceptance 3 says it is not reported.
    """
    p = tmp_path / name
    p.write_bytes(BOM + body)
    proc = subprocess.run([sys.executable, str(CHECKER), str(p)], capture_output=True, text=True)
    assert "missing file-opening description" not in proc.stdout
    assert proc.returncode == 0, proc.stdout
