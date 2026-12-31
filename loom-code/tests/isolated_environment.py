"""Give a pytest process an environment that owes nothing to its caller.

Every `conftest.py` that starts a session calls `isolate()` while it is being
imported, before any test module can copy `os.environ`. A folder with its own
`pytest.ini` needs its own call: pytest does not load a parent `conftest.py`
there.

git settings are hidden by an empty HOME and not by GIT_CONFIG_GLOBAL or
GIT_CONFIG_NOSYSTEM, because publish.py refuses to run while either is set (its
PUBLISH_REDIRECT_ENV). Ceiling: the system-wide `/etc/gitconfig` therefore stays
readable; a machine that sets commit signing or hooks there still affects tests.
A tool whose shim reads its version from HOME, such as an asdf-managed node, finds
no version here; name the version in the environment (ASDF_NODEJS_VERSION).
"""
from __future__ import annotations

import atexit
import os
import shutil
import site
import tempfile
from functools import cache
from pathlib import Path

REMOVED = {"LOOM_CODE_MODE", "XDG_CONFIG_HOME", "ZDOTDIR", "CLAUDE_CONFIG_DIR"}
# finalize-review labels a review from the running Claude Code session's logs and connection.
REMOVED_PREFIXES = ("GIT_", "CLAUDE_CODE_", "ANTHROPIC_")


@cache  # several conftests can call this in one process; they share one HOME
def isolate() -> None:
    """Point HOME at an empty temporary folder and drop the caller's settings.

    Each pytest-xdist worker imports conftest too and gets a HOME of its own.
    """
    for name in list(os.environ):
        if name.startswith(REMOVED_PREFIXES) or name in REMOVED:
            del os.environ[name]
    # Python finds `pip install --user` packages through HOME; child processes still
    # need the pytest and PyYAML this process may have come from there.
    os.environ.setdefault("PYTHONUSERBASE", site.getuserbase())
    home = Path(tempfile.mkdtemp(prefix="loom-tests-home-"))
    atexit.register(shutil.rmtree, home, ignore_errors=True)
    (home / ".gitconfig").write_text("[init]\n\tdefaultBranch = main\n", encoding="utf-8")
    os.environ["HOME"] = str(home)
    # The caller's global gitignore no longer hides `__pycache__` in repositories
    # the tests create; scripts/run_package_tests.py and CI set this too.
    os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
