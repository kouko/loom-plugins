"""Isolate the session and put `loom-code/scripts/` on the import path.

loom-code's tests live here, apart from the scripts they test, and many import
those scripts by bare module name (`import repo_files`, `from loom_checker ...`).
"""
from __future__ import annotations

import sys
from pathlib import Path

TESTS = Path(__file__).resolve().parent
sys.path.insert(0, str(TESTS.parent / "scripts"))
# pytest adds this folder itself, except in the importlib mode that a session
# also naming loom-design's tests takes from their `pytest.ini`.
sys.path.append(str(TESTS))

from isolated_environment import isolate  # noqa: E402

isolate()
