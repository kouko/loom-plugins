# concern: missed violation - committed nested skill content passes the package-suite flatness check (Acceptance 1)
"""Nested content that git tracks must fail the flatness check."""
from __future__ import annotations

import importlib.util
import subprocess
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[1]
# The check scopes <plugin> to marketplace names.
TRACKED_CACHE = "loom-code/skills/x/scripts/__pycache__/tool.pyc"


def _flatness_module():
    spec = importlib.util.spec_from_file_location(
        "skill_folder_flatness_under_attack",
        REPO / "tests" / "test_skill_folder_flatness.py",
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _git(root: Path, *args: str) -> None:
    subprocess.run(
        ["git", "-C", str(root), "-c", "user.name=probe",
         "-c", "user.email=probe@example.invalid", *args],
        check=True, capture_output=True,
    )


def test_flatness_committed_nested_path_fails(tmp_path):
    """A tracked __pycache__ file is reported like any other nested path."""
    _git(tmp_path, "init", "-q")
    target = tmp_path / TRACKED_CACHE
    target.parent.mkdir(parents=True)
    target.write_text("x\n", encoding="utf-8")
    _git(tmp_path, "add", "--force", ".")
    _git(tmp_path, "commit", "-q", "-m", "fixture")

    with pytest.raises(AssertionError) as failure:
        _flatness_module().assert_skill_folders_flat(tmp_path)

    assert "skill subfolders must not contain subfolders" in str(failure.value)
