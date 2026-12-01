# concern: malformed native timestamps must be refused without crashing evidence validation
"""Reject JSON-valid native timestamps beyond the floating-point range."""
from pathlib import Path
import sys

ROOT = next(parent for parent in Path(__file__).resolve().parents
            if (parent / "loom-code/scripts/loom_checker").is_dir())
sys.path.insert(0, str(ROOT / "loom-code/scripts"))
from loom_checker.xcresult import native_result_failure, snapshot_digest


def test_xcresult_oversizedtime_refused():
    """Untrusted native timestamp integers cannot escape the refusal boundary."""
    snapshot = {
        "schema": "xcresult-0.4.0", "run_id": "oversized-time",
        "summary": {"result": "Passed", "totalTestCount": 1, "passedTests": 1,
                    "failedTests": 0, "skippedTests": 0, "expectedFailures": 0,
                    "startTime": 10 ** 400, "finishTime": 10 ** 400 + 1},
        "tests": {"testNodes": []},
    }
    native = {"bundle": "run.xcresult", "target": "AppTests", "test_id": "Suite/test()",
              "snapshot": snapshot, "snapshot_digest": snapshot_digest(snapshot)}
    failure = native_result_failure(Path.cwd(), "HEAD", "2026-12-01-swift-test-reuse",
                                    {}, "tests/Boundary.swift", native, {}, set())
    assert failure and "refused" in failure
