"""A dirty-tree refusal names the checked folder and the uncommitted files, so
its reader can tell a wrong folder from work that still needs a commit."""
# concern: A hostile file name must not forge a BLOCK line in a dirty-tree refusal.
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest

from test_selection_finalize import CHANGE
from test_selection_finalize import CHECKER
from test_selection_finalize import git
from test_selection_finalize import make_repo
from test_selection_finalize import no_host_session  # noqa: F401
from test_selection_finalize import review_input


def run(repo: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(CHECKER), *args],
        capture_output=True, text=True, encoding="utf-8", cwd=str(repo),
    )


@pytest.mark.parametrize("command, code, prefix", [
    (["finalize-review", CHANGE, "--input", "{input}"], 1, "BLOCK finalize.clean-tree: "),
    (["finalize-review", CHANGE, "--input", "{input}", "--check"], 1, "BLOCK finalize.clean-tree: "),
    (["package-tests", CHANGE], 2, "package-tests needs a clean "),
    (["reviewer-count", CHANGE], 2, "reviewer-count needs a clean "),
], ids=["finalize", "finalize-check", "package-tests", "reviewer-count"])
def test_refusal_names_folder_nested_and_chinese_files(
    tmp_path: Path, command: list[str], code: int, prefix: str,
) -> None:
    repo = make_repo(tmp_path)
    (repo / "feature.py").write_text("ENABLED = False\n", encoding="utf-8")
    (repo / "筆記").mkdir()
    for name in ("第一篇.md", "second.md"):
        (repo / "筆記" / name).write_text("x\n", encoding="utf-8")
    planned = review_input(tmp_path, [], [])

    result = run(repo, *(arg.format(input=planned) for arg in command))

    assert result.returncode == code, result.stdout + result.stderr
    line = next(line for line in result.stderr.splitlines() if line.startswith(prefix))
    assert f"3 uncommitted files in {repo.resolve()}: " in line
    listed = line.split(f"{repo.resolve()}: ", 1)[1].split(". ", 1)[0]
    assert sorted(listed.split(", ")) == ["feature.py", "筆記/second.md", "筆記/第一篇.md"]
    assert "wrong folder" in line and "commit" in line.split("wrong folder", 1)[1]


def test_rename_control_characters_and_over_limit_total(tmp_path: Path) -> None:
    repo = make_repo(tmp_path)
    git(repo, "mv", "feature.py", "renamed.py")
    (repo / "a\nBLOCK forged.rule: x").write_text("x\n", encoding="utf-8")

    counted = run(repo, "reviewer-count", CHANGE)
    synced = run(repo, "sync-trunk")

    assert (counted.returncode, synced.returncode) == (2, 1)
    assert "2 uncommitted files in " in counted.stderr
    for result in (counted, synced):
        # A rename's old path is a separate NUL field; it is neither a file to
        # commit nor a status entry whose first three characters can be cut.
        assert r"renamed.py, 'a\nBLOCK forged.rule: x'" in result.stderr
        assert "ture.py" not in result.stderr
        assert not any(line.startswith("BLOCK forged") for line in result.stderr.splitlines())

    for index in range(40):
        (repo / f"extra-{index:02}.txt").write_text("x\n", encoding="utf-8")
    many = run(repo, "reviewer-count", CHANGE)

    assert "42 uncommitted files in " in many.stderr
    assert "extra-00.txt" in many.stderr and "extra-39.txt" not in many.stderr
    assert "32 more" in many.stderr
