# concern: a copy-drift guard that only compares a fixed file list lets a file added to dbt-model-style go missing from coding-style while the guard stays green.
"""Adversary probe for 2026-12-13-merge-dbt-model-style-into-coding-style.

The identity guard in tests/test_coding_style_dbt_copy_identity.py is the
check the intent's user-decided constraint relies on to keep the two dbt
copies identical. It compares a hard-coded list of paths, so a rule file
that exists only in loom-workflow's dbt-model-style is never noticed.
"""
from __future__ import annotations

import shutil
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(REPO / "tests"))

from test_coding_style_dbt_copy_identity import (  # noqa: E402
    CODING_STYLE,
    DBT_SKILL,
    copy_differences,
)


def test_copy_identity_new_source_file_reported(tmp_path: Path) -> None:
    """A rule file present only in dbt-model-style must make the identity guard report a difference."""
    source = tmp_path / "dbt-model-style"
    copy = tmp_path / "coding-style"
    shutil.copytree(DBT_SKILL, source)
    shutil.copytree(CODING_STYLE, copy)
    assert copy_differences(source, copy) == []

    (source / "references" / "new-rule.md").write_text(
        "# New rule\n\nEvery staging model MUST declare a grain.\n", encoding="utf-8"
    )

    assert copy_differences(source, copy) != []
