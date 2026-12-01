"""Reject unqualified Swift Testing output when two declarations share a line."""
# concern: Counting matching source lines hides duplicate Swift test declarations.
import sys
from pathlib import Path
import pytest

ROOT = next(parent for parent in Path(__file__).resolve().parents
            if (parent / "loom-code" / "tests").is_dir())
sys.path[:0] = [str(ROOT / "loom-code" / "tests"), str(ROOT / "loom-code" / "scripts")]

from test_probe_confirmation_finalize import confirmation
from test_selection_finalize import PASSING, commit_all, finalize, make_repo, review_input


@pytest.mark.parametrize("separator", [" ", "\n"])
def test_swift_ambiguousformatting_refused(tmp_path: Path, separator: str) -> None:
    """An unqualified passing name cannot identify one of two declarations."""
    repo = make_repo(tmp_path, package="bash verify.sh")
    artifact = "checks/Boundary.swift"
    path = repo / artifact
    path.parent.mkdir()
    path.write_text(
        "// concern: unqualified output binds to another suite\n"
        "struct CancelChecks { @Test func cancellation() {} }; "
        f"struct OtherChecks {{ @Test func{separator}cancellation() {{}} }}\n", encoding="utf-8")
    output = ("✔ Test cancellation() passed after 0.01 seconds.\n"
              "✔ Suite CancelChecks passed after 0.02 seconds.")
    (repo / "verify.sh").write_text("printf '%s\\n' '" + output + "'\n", encoding="utf-8")
    commit_all(repo, "ambiguous Swift declarations")
    item = {"command": "bash verify.sh", "artifact": artifact,
            "confirmation": {**confirmation(repo, quote=output),
                             "source_to_test": {"suite": "CancelChecks", "test": "cancellation"}}}
    result = finalize(repo, review_input(tmp_path, PASSING, [item]))
    assert result.returncode == 1, result.stdout + result.stderr
