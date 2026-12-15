"""Adversary probe: an extensionless Shell or Python script without an opening must be reported."""
# concern: false negative — a Shell or Python script named without a file extension (identified by its shebang) escapes the missing-opening check
import subprocess
import sys
from pathlib import Path

import pytest

CHECKER = Path(__file__).resolve().parents[5] / "loom-code/skills/coding-style/scripts/checker_minimal.py"


@pytest.mark.parametrize("name, body", [
    ("deploy", "#!/usr/bin/env bash\nset -euo pipefail\necho hi\n"),
    ("release", "#!/usr/bin/env python3\nimport sys\nprint(sys.argv)\n"),
])
def test_checker_extensionless_script_missing_opening_reported(tmp_path, name, body):
    """An executable script with no extension and no opening exits 1 with the missing-opening finding.

    Executable scripts are commonly installed without an extension (bin/deploy);
    the skill rule covers every Shell and Python file, and acceptance 3 says a
    missing opening in any of them is reported once.
    """
    p = tmp_path / name
    p.write_text(body, encoding="utf-8")
    proc = subprocess.run([sys.executable, str(CHECKER), str(p)], capture_output=True, text=True)
    assert proc.returncode == 1, proc.stdout
    assert f"{p}:1: missing file-opening description" in proc.stdout
