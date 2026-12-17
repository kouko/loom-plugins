# concern: the coding-style file-opening check misreports a BOM-prefixed opening as missing, or lets an extensionless script with a shebang escape the check
"""File-opening edge cases for the coding-style checker, run through its CLI:
a UTF-8 byte-order mark before a real opening, and scripts named without an
extension that are identified by their shebang."""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest

CHECKER = Path(__file__).resolve().parents[1] / "skills" / "coding-style" / "scripts" / "checker_minimal.py"
BOM = b"\xef\xbb\xbf"
MISSING = "missing file-opening description"


def _run(path: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run([sys.executable, str(CHECKER), str(path)], capture_output=True, text=True)


@pytest.mark.parametrize("name, body", [
    ("tool.py", b'"""Print the greeting the deploy hook expects."""\nprint("hi")\n'),
    ("tool.ts", b"// Format the greeting the deploy hook expects.\nexport const greeting = 'hi';\n"),
    ("tool.swift", b'// Format the greeting the deploy hook expects.\nlet greeting = "hi"\n'),
    ("tool.sh", b"# Print the greeting the deploy hook expects.\necho hi\n"),
])
def test_bom_before_opening_not_reported(tmp_path, name, body):
    """Editors on Windows save a BOM; the opening after it is present, so nothing is reported."""
    p = tmp_path / name
    p.write_bytes(BOM + body)
    proc = _run(p)
    assert MISSING not in proc.stdout
    assert proc.returncode == 0, proc.stdout


@pytest.mark.parametrize("name, body", [
    ("deploy", "#!/usr/bin/env bash\nset -euo pipefail\necho hi\n"),
    ("install", "#!/bin/sh\necho hi\n"),
    ("setup", "#!/usr/bin/env zsh\necho hi\n"),
    ("release", "#!/usr/bin/env python3\nimport sys\nprint(sys.argv)\n"),
    ("bump", "#!/usr/bin/python\nimport sys\nprint(sys.argv)\n"),
])
def test_extensionless_script_missing_opening_reported(tmp_path, name, body):
    """A script installed without an extension (bin/deploy) is classified by its shebang and reported."""
    p = tmp_path / name
    p.write_text(body, encoding="utf-8")
    proc = _run(p)
    assert proc.returncode == 1, proc.stdout
    assert f"{p}:1: {MISSING}" in proc.stdout


def test_extensionless_file_without_known_shebang_not_reported(tmp_path):
    """A suffix-less file with no recognised shebang (a plain README) stays unchecked."""
    p = tmp_path / "README"
    p.write_text("Install with make.\n", encoding="utf-8")
    proc = _run(p)
    assert proc.returncode == 0, proc.stdout
