"""Isolate the git-memory test session from the caller's environment.

This folder has its own `pytest.ini`, so the parent `conftest.py` is not loaded.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[3] / "loom-code" / "tests"))

from isolated_environment import isolate  # noqa: E402

isolate()
