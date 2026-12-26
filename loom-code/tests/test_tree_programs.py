"""`helpers.tree_programs`: which files of a commit are programs, and at what cost."""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "loom-code" / "scripts"))

from loom_checker.helpers import tree_programs  # noqa: E402

ABSENT_ID = "1" * 40

# path -> (mode, content); None content records ABSENT_ID, an object the
# repository does not hold.
TREE = {
    "by_name.py": ("100644", b"print(1)\n"),
    "by_mode": ("100755", b"plain\n"),
    "marker": ("100644", b"#!/bin/sh\n"),
    "marker with space": ("100644", b"#!/bin/sh\n"),
    "marker_no_newline": ("100644", b"#!"),
    "leading_ascii_space": ("100644", b" \t\r\n\x1c#!/bin/sh\n"),
    "leading_unicode_space": ("100644", "\u3000\u00a0#!/bin/sh\n".encode()),
    "marker_then_binary": ("100644", b"#!\x00\xff\xfe\n\n"),
    "link_to_marker_text": ("120000", b"#!target"),
    "byte_order_mark": ("100644", b"\xef\xbb\xbf#!/bin/sh\n"),
    "undecodable_first": ("100644", b"\xff#!/bin/sh\n"),
    "empty": ("100644", b""),
    "blank": ("100644", b" \n\n"),
    # Content shaped like a batch reply must not shift the files after it.
    "looks_like_reply": ("100644", ABSENT_ID.encode() + b" blob 2\n#!\n"),
    "second_line_marker": ("100644", b"text\n#!/bin/sh\n"),
    "link": ("120000", b"marker"),
    "submodule": ("160000", None),
    "absent_blob": ("100644", None),
    # git quotes these two names; the quoted spelling names no file, so only
    # the mode, never the marker, reports them.
    "caf\u00e9_marker": ("100644", b"#!/bin/sh\n"),
    "caf\u00e9_mode": ("100755", b"plain\n"),
    # git's listing is stripped, so the last name loses its trailing space.
    "zz_trailing ": ("100644", b"#!/bin/sh\n"),
}


def _git(repo: Path, *args: str, data: bytes | None = None) -> str:
    return subprocess.run(
        ["git", "-C", str(repo), *args], input=data, check=True, capture_output=True
    ).stdout.decode().strip()


def _commit(repo: Path, tree: dict[str, tuple[str, bytes | None]]) -> str:
    """A commit built without a checkout, so any mode or name is portable."""
    _git(repo, "init", "-q")
    _git(repo, "config", "core.quotePath", "true")
    entries = b""
    for name, (mode, content) in tree.items():
        blob = ABSENT_ID if content is None else _git(
            repo, "hash-object", "-w", "--stdin", data=content)
        entries += f"{mode} {blob}\t{name}".encode() + b"\0"
    _git(repo, "update-index", "-z", "--index-info", data=entries)
    written = _git(repo, "write-tree", "--missing-ok")
    return _git(repo, "-c", "user.name=t", "-c", "user.email=t@example.invalid",
                "commit-tree", written, "-m", "x")


def test_the_same_programs_are_found_for_every_kind_of_file(tmp_path) -> None:
    head = _commit(tmp_path, TREE)

    assert tree_programs(tmp_path, head, list(TREE)) == {
        "by_name.py",
        "by_mode",
        "marker",
        "marker with space",
        "marker_no_newline",
        "leading_ascii_space",
        "leading_unicode_space",
        "marker_then_binary",
        "link_to_marker_text",
        '"caf\\303\\251_mode"',
    }
    # A commit git cannot read leaves only what the names answer.
    assert tree_programs(tmp_path, "0" * 40, list(TREE)) == {"by_name.py"}


def test_git_processes_do_not_grow_with_the_number_of_files(tmp_path, monkeypatch) -> None:
    names = [f"note_{index}" for index in range(30)]
    head = _commit(tmp_path, {name: ("100644", b"#!/bin/sh\n") for name in names})

    def processes(paths: list[str]) -> int:
        trace = tmp_path / f"trace-{len(paths)}"
        monkeypatch.setenv("GIT_TRACE", str(trace))
        assert tree_programs(tmp_path, head, paths) == set(paths)
        return trace.read_text(encoding="utf-8").count("trace: built-in: git ")

    few = processes(names[:2])
    assert few > 0
    assert processes(names) == few
