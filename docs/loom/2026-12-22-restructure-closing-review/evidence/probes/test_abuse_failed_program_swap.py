# concern: a program that ran without passing escapes the failed list and is swapped away
"""A started program that times out or prints undecodable output did not pass,
so finalize-review must not attest the same content with another program."""
from __future__ import annotations

import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "loom-code/tests"), str(ROOT / "loom-code/scripts")]

from test_finalize_program_swap import FAILING, OTHER, attested, item, suite_repo  # noqa: E402
from test_selection_finalize import PASSING, commit_all, finalize, review_input  # noqa: E402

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
    (repo / FAILING).write_text(f"# concern: a defect\n{body}", encoding="utf-8")
    commit_all(repo, "a program that starts and does not pass")
    command = "python3 -m pytest " + options + "{}"
    first = finalize(repo, review_input(tmp_path, PASSING, [item(FAILING, command)]),
                     {"LOOM_PROBE_RUN_TIMEOUT": limit})
    assert first.returncode == 1, first.stderr
    assert "adversarial started" in first.stderr and "adversarial failed" in first.stderr

    swapped = finalize(repo, review_input(tmp_path, PASSING, [item(OTHER)]))

    assert swapped.returncode == 1 and not attested(repo), (
        f"swapped after: {first.stderr[:300]}")
