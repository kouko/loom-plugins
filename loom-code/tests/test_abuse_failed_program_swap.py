# concern: a program that ran without passing escapes the failed list and is swapped away
"""A started program that times out or prints undecodable output did not pass,
so finalize-review must not attest the same content with another program."""
from __future__ import annotations

from pathlib import Path

import pytest

from test_finalize_program_swap import FAILING, OTHER, attested, item, suite_repo
from test_selection_finalize import PASSING, commit_all, finalize, review_input

HANGS = "import time\ndef test_defect():\n    time.sleep(60)\n"
UNDECODABLE = ("import os\ndef test_defect():\n"
               "    os.write(2, b'\\xff\\n')\n    os._exit(1)\n")


@pytest.mark.parametrize("body, options, limit", [
    (HANGS, "", "5"), (UNDECODABLE, "-s ", "600"),
], ids=["timeout", "undecodable-output"])
def test_finalize_started_program_not_passed_swap_refused(
    tmp_path: Path, body: str, options: str, limit: str,
) -> None:
    """The first run starts the program and refuses; a swap must refuse too."""
    repo = suite_repo(tmp_path)
    with (repo / "docs/loom/KICKOFF-DEFAULTS.md").open("a", encoding="utf-8") as handle:
        handle.write(f"- test-timeout: {limit} — fixture (2026-12-30)\n")
    (repo / FAILING).write_text(f"# concern: a defect\n{body}", encoding="utf-8")
    commit_all(repo, "a program that starts and does not pass")
    command = "python3 -m pytest " + options + "{}"
    first = finalize(repo, review_input(tmp_path, PASSING, [item(FAILING, command)]))
    assert first.returncode == 1, first.stderr
    assert "adversarial started" in first.stderr and "adversarial failed" in first.stderr

    swapped = finalize(repo, review_input(tmp_path, PASSING, [item(OTHER)]))

    assert swapped.returncode == 1 and not attested(repo), (
        f"swapped after: {first.stderr[:300]}")
