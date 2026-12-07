"""Adversarial probe: a suite-run record whose `mac` holds non-ASCII text.

Intent Acceptance 2 says finalize-review runs the full package suite when it
finds no valid checker-run record, and Acceptance 3 names an edited record as
one that must not count. A record edited so that its `mac` holds non-ASCII
characters is such a record. It must count as absent, and the suite must run.
"""
# concern: An edited suite-run record must fall back to a full suite run, not crash finalize-review with an internal error.
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT / "loom-code/scripts"))
sys.path.insert(0, str(ROOT / "loom-code/tests"))

from test_suite_run_reuse import (  # noqa: E402
    executions, finalize, make_walk_repo, package_tests, records,
)


def test_finalize_review_nonascii_mac_record_runs_suite(tmp_path: Path, monkeypatch) -> None:
    """A record edited to a non-ASCII mac is not reused; the suite runs again."""
    repo, counter = make_walk_repo(tmp_path, monkeypatch)
    assert package_tests(repo).returncode == 0
    [path] = records(repo)
    genuine = json.loads(path.read_text(encoding="utf-8"))
    path.write_text(json.dumps(dict(genuine, mac="é" * 64)), encoding="utf-8")

    result = finalize(repo, tmp_path)

    assert result.returncode == 0, result.stderr
    assert executions(counter) == 2
    assert "reused" not in result.stderr
