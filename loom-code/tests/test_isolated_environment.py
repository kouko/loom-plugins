# concern: a test that passes while it writes to the caller's own repository
"""Every pytest session ignores the caller's git, Loom and zsh settings.

pytest does not load a parent `conftest.py` for a folder that has its own
`pytest.ini`, so each folder holding either file is started as its own session.
A probe test runs there, in a copy that holds only those files and the shared
module, under settings that would break it or redirect its commit. One session
names every folder at once: it takes loom-design's `pytest.ini`, whose importlib
mode does not put a conftest's own folder on the import path.
"""
from __future__ import annotations

import os
import shutil
import site
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
TEST_ROOTS = ("tests", "loom-code/tests", "loom-design/tests", "loom-workflow/tests")
SETUP_FILES = sorted(
    path.relative_to(ROOT)
    for root in TEST_ROOTS for name in ("conftest.py", "pytest.ini")
    for path in (ROOT / root).rglob(name) if "node_modules" not in path.parts
)
SESSION_FOLDERS = sorted({path.parent.as_posix() for path in SETUP_FILES} | set(TEST_ROOTS))

PROBE = '''
import os
import subprocess
import sys


def test_probe(tmp_path):
    def git(*args):
        return subprocess.run(["git", *args], cwd=tmp_path, check=True,
                              capture_output=True, text=True).stdout.strip()

    git("init")
    git("config", "user.name", "Probe")
    git("config", "user.email", "probe@example.invalid")
    git("commit", "--allow-empty", "-m", "probe")
    assert git("branch", "--show-current") == "main"
    zsh_or_loom = {"LOOM_CODE_MODE", "XDG_CONFIG_HOME", "ZDOTDIR"}
    assert not [k for k in os.environ if k.startswith("GIT_") or k in zsh_or_loom]
    assert os.listdir(os.environ["HOME"]) == [".gitconfig"]
    # A child Python still finds packages installed with `pip install --user`.
    user_base = subprocess.run([sys.executable, "-m", "site", "--user-base"],
                               capture_output=True, text=True).stdout.strip()
    assert user_base.startswith(os.environ["CALLER_HOME"] + os.sep)
'''


def _files(folder: Path) -> dict[str, bytes]:
    return {str(p.relative_to(folder)): p.read_bytes() for p in folder.rglob("*") if p.is_file()}


@pytest.mark.parametrize(
    "folders", [*([folder] for folder in SESSION_FOLDERS), SESSION_FOLDERS],
    ids=[*SESSION_FOLDERS, "all-in-one-session"])
def test_session_ignores_and_never_writes_to_the_callers_setup(
    folders: list[str], tmp_path: Path
) -> None:
    copy = tmp_path / "copy"
    for relative in [*SETUP_FILES, Path("loom-code/tests/isolated_environment.py")]:
        (copy / relative).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / relative, copy / relative)
    probes = [f"{folder}/test_probe.py" for folder in folders]
    for probe in probes:
        (copy / probe).write_text(PROBE, encoding="utf-8")

    other = tmp_path / "other"
    subprocess.run(["git", "init", "-q", str(other)], check=True)
    before = _files(other)

    home = tmp_path / "home"
    (home / "hooks").mkdir(parents=True)
    hook = home / "hooks" / "pre-commit"
    hook.write_text("#!/bin/sh\nexit 1\n", encoding="utf-8")
    hook.chmod(0o755)
    settings = home / ".gitconfig"
    settings.write_text(
        "[init]\n\tdefaultBranch = other\n[commit]\n\tgpgSign = true\n"
        f"[gpg]\n\tprogram = /usr/bin/false\n[core]\n\thooksPath = {hook.parent}\n",
        encoding="utf-8")

    caller = {k: v for k, v in os.environ.items() if k != "PYTHONUSERBASE"}
    caller["HOME"] = str(home)
    # Link this HOME's Python user folder to the real one: pytest may be installed there.
    user_base = Path(subprocess.run([sys.executable, "-m", "site", "--user-base"],
                                    env=caller, capture_output=True, text=True).stdout.strip())
    user_base.parent.mkdir(parents=True, exist_ok=True)
    user_base.symlink_to(site.getuserbase())

    run = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", *probes],
        cwd=copy, capture_output=True, text=True, timeout=120,
        env={**caller, "CALLER_HOME": str(home),
             "XDG_CONFIG_HOME": str(home), "ZDOTDIR": str(home),
             "GIT_CONFIG_GLOBAL": str(settings), "GIT_DIR": str(other / ".git"),
             "LOOM_CODE_MODE": "off"},
    )
    assert run.returncode == 0, run.stdout + run.stderr
    assert _files(other) == before


def test_agySkillFolderShellTest_gitDirOutsideDotGit_leavesCallerRepoUnchanged(tmp_path: Path) -> None:
    """`git init` marks a GIT_DIR not named `.git` as bare; a linked worktree's hooks set one."""
    other = tmp_path / "other.git"
    subprocess.run(["git", "init", "-q", f"--separate-git-dir={other}", str(tmp_path / "tree")], check=True)
    before = _files(other)
    run = subprocess.run(
        ["bash", str(ROOT / "loom-workflow/tests/test-agy-validate-skill-folder.sh")],
        capture_output=True, text=True, timeout=120, env={**os.environ, "GIT_DIR": str(other)})
    assert run.returncode == 0, run.stdout + run.stderr
    assert _files(other) == before
