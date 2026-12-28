"""Isolate loom-workflow test sessions from the caller's environment.

A subfolder with its own `pytest.ini` does not load this file, so its own
`conftest.py` makes the same call.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[2] / "loom-code" / "tests"))

from isolated_environment import isolate  # noqa: E402

isolate()
