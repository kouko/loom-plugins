# concern: Missing named boundary programs must be rejected.
"""Executable attacks against boundary existence."""
from pathlib import Path

import pytest

from loom_checker.helpers import load_manifest
from loom_checker.rule_checks.plan_boundary_tests import check_plan_boundary_tests
from test_verification_status import CHANGE, write


@pytest.mark.parametrize("filename", ["tests/test_missing.py", "tests/test_missing.pY"])
def test_boundary_absent_rejected(tmp_path: Path, filename: str) -> None:
    """A plan naming a missing boundary test must fail, including a near miss."""
    repo = tmp_path
    write(repo, f"docs/loom/{CHANGE}/plan.md", f"""# Plan
charter: 1.1

## Task DAG
**W1-01 Exercise boundary** boundary test after: none acceptance: 1
- Files: `{filename}`
- Test: A1 positive: accepted; boundary: `{filename}`
- Risk: empty input

## Risks
1. Empty input; boundary test W1-01 in `{filename}`
""")
    assert not (repo / filename).exists()
    assert check_plan_boundary_tests(load_manifest(), repo, CHANGE, {}, {})
