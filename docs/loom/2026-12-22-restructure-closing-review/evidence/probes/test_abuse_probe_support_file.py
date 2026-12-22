# concern: a support file beside a probe makes a valid change impossible to finalize
"""A probe's conftest.py holds no test, so it can never be supplied and pass;
finalize-review must not demand it as a missing adversarial program."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path[:0] = [str(ROOT / "loom-code/tests"), str(ROOT / "loom-code/scripts")]

from test_finalize_program_swap import PROBES, item  # noqa: E402
from test_selection_finalize import PASSING, commit_all, finalize  # noqa: E402
from test_selection_finalize import make_repo, review_input  # noqa: E402


def test_finalize_probe_with_conftest_passes(tmp_path: Path) -> None:
    """Every runnable program is supplied and passes, so the change is attested."""
    repo = make_repo(tmp_path)
    store = repo / PROBES
    store.mkdir(parents=True)
    (store / "conftest.py").write_text(
        "# concern: shared fixture of the probe\nimport pytest\n\n"
        "@pytest.fixture\ndef value():\n    return 1\n", encoding="utf-8")
    (store / "test_one.py").write_text(
        "# concern: a defect\ndef test_it(value):\n    assert value == 1\n", encoding="utf-8")
    commit_all(repo, "a probe and its fixture")

    result = finalize(repo, review_input(tmp_path, PASSING, [item(f"{PROBES}/test_one.py")]))

    assert result.returncode == 0, result.stderr
