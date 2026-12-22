# concern: the coding-style file-opening check misreports a BOM-prefixed opening as missing, or lets an extensionless script with a shebang escape the check
"""Test the coding-style checker on file-opening edge cases.

The cases are a UTF-8 byte-order mark before a real opening, scripts named
without an extension that are identified by their shebang, and Python that
ast.parse rejects. They run the checker's CLI, except the NUL-byte case, which
calls check_file directly so it can patch the parser.
"""
from __future__ import annotations

import importlib.util
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace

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


def test_nul_byte_python_file_does_not_crash(tmp_path, monkeypatch):
    """Older Pythons (3.9) raise ValueError, not SyntaxError, for a NUL byte; the
    opening is then read as text. ast.parse is patched so any interpreter shows it."""
    spec = importlib.util.spec_from_file_location("checker_minimal", CHECKER)
    checker = importlib.util.module_from_spec(spec)
    monkeypatch.setitem(sys.modules, "checker_minimal", checker)
    spec.loader.exec_module(checker)

    def parse_as_python_3_9(*_args):
        raise ValueError("source code string cannot contain null bytes")

    # Swap the checker's own `ast` name; patching the shared module would also
    # break pytest's failure reporting, which parses source with it.
    monkeypatch.setattr(checker, "ast", SimpleNamespace(parse=parse_as_python_3_9, get_docstring=None))
    p = tmp_path / "tool.py"
    p.write_bytes(b'"""Print the greeting the deploy hook expects."""\nx = 1\x00\n')
    assert all(f.reason != MISSING for f in checker.check_file(p))


@pytest.mark.parametrize("opening, reported", [
    ("'Print the greeting the deploy hook expects.'", False),
    ('r"Print the greeting the deploy hook expects."', False),
    ("x = 1", True),
])
def test_unparseable_single_quoted_docstring_not_reported(tmp_path, opening, reported):
    """A file that fails to parse still opens with a docstring when its first
    statement is a single-quoted string, as ast.get_docstring would accept."""
    p = tmp_path / "tool.py"
    p.write_text(f"{opening}\ndef broken(:\n", encoding="utf-8")
    assert (MISSING in _run(p).stdout) is reported


@pytest.mark.parametrize("opening", ["''", '"".join(parts)'])
def test_unparseable_empty_or_expression_string_reported(tmp_path, opening):
    """An empty single-quoted string, or an expression that starts with one, is no
    docstring, whether the file parses or not."""
    p = tmp_path / "tool.py"
    p.write_text(f"{opening}\ndef broken(:\n", encoding="utf-8")
    assert MISSING in _run(p).stdout


@pytest.mark.parametrize("body", [
    '"""Print the greeting the deploy hook expects.\nx = 1\n',
    "'''Print the greeting the deploy hook expects.\nx = 1\n",
    '"""Print the greeting the deploy hook expects.\ndef greet():\n    """Say hi."""\n',
    '"""Print the greeting the deploy hook expects.\ndef greet():\n    """`greet` says hi."""\n',
    '"""Read the config from C:\\Users\\deploy."""\nx = 1\n',
])
def test_unclosed_triple_quoted_opening_not_reported(tmp_path, body):
    """In a file that does not parse, triple quotes alone count as an opening, whether
    they never close, close only at a later docstring's quotes, or hold a bad escape."""
    p = tmp_path / "tool.py"
    p.write_text(body, encoding="utf-8")
    assert MISSING not in _run(p).stdout


def test_deep_expression_does_not_crash(tmp_path):
    """ast.parse raises RecursionError on a very deep expression; the opening is then read as text."""
    p = tmp_path / "tool.py"
    p.write_text('"""Sum the deploy counters."""\nx = ' + "+".join(["1"] * 200000) + "\n", encoding="utf-8")
    proc = _run(p)
    assert "Traceback" not in proc.stderr, proc.stderr[-300:]
    assert MISSING not in proc.stdout
