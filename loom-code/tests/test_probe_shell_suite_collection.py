# concern: absolute shell inventory paths must not admit unlisted or aliased programs
"""Shell inventory paths identify the listed file without resolving aliases."""
from pathlib import Path

import pytest

from loom_checker.probes import suite_collection
from test_selection_finalize import PASSING, commit_all, finalize, make_repo, review_input
from test_selection_finalize import validate, written


def shell_inventory(repo: Path, token: str) -> None:
    runner = repo / "scripts/run_package_tests.py"
    runner.parent.mkdir(parents=True, exist_ok=True)
    runner.write_text(
        f"def loom_family_commands(repo):\n    return [['bash', {token!r}]]\n",
        encoding="utf-8",
    )


@pytest.mark.parametrize("absolute", [False, True], ids=["relative", "absolute"])
@pytest.mark.parametrize("checkout", ["repo", "checkout with spaces"])
def test_shell_relative_absolute(tmp_path: Path, absolute: bool, checkout: str) -> None:
    repo = tmp_path / checkout
    artifact = "tests/test-probe.sh"
    script = repo / artifact
    script.parent.mkdir(parents=True)
    script.write_text("exit 0\n", encoding="utf-8")
    shell_inventory(repo, str(script) if absolute else artifact)
    assert suite_collection(repo, artifact) == (True, "")
    assert suite_collection(repo, str(script)) == (True, "")


def test_shell_unlisted_external_missing_and_alias(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    tests = repo / "tests"
    tests.mkdir(parents=True)
    listed = tests / "test-listed.sh"
    listed.write_text("exit 0\n", encoding="utf-8")
    (tests / "test-unlisted.sh").write_text("exit 0\n", encoding="utf-8")
    (tests / "local").mkdir()
    (tests / "local/test-local.sh").write_text("exit 0\n", encoding="utf-8")
    (tests / "test-alias.sh").symlink_to(listed)
    outside = tmp_path / "test-outside.sh"
    outside.write_text("exit 0\n", encoding="utf-8")
    shell_inventory(repo, str(listed))
    for artifact in ("tests/test-unlisted.sh", "tests/local/test-local.sh",
                     "tests/test-missing.sh", "tests/test-alias.sh", "../test-outside.sh"):
        assert suite_collection(repo, artifact) == (False, ""), artifact
    shell_inventory(repo, str(outside))
    assert suite_collection(repo, "tests/test-listed.sh") == (False, "")
    assert suite_collection(repo, "../test-outside.sh") == (False, "")


@pytest.mark.parametrize("listed", [True, False], ids=["absolute-listed", "unlisted"])
def test_finalize_absolute_shell(tmp_path: Path, listed: bool) -> None:
    repo = make_repo(tmp_path)
    artifact = "tests/test-probe.sh"
    script = repo / artifact
    script.parent.mkdir()
    script.write_text("# concern: inventory path spelling must not block graduation\nexit 0\n",
                      encoding="utf-8")
    shell_inventory(repo, str(script) if listed else "tests/test-other.sh")
    commit_all(repo, "graduate shell probe")
    result = finalize(repo, review_input(tmp_path, PASSING, [
        {"command": f"bash {artifact}", "artifact": artifact},
    ]))
    if listed:
        assert result.returncode == 0, result.stderr
        assert validate(repo, written(repo)) == []
    else:
        assert result.returncode == 1
        assert "BLOCK finalize.adversarial" in result.stderr
        assert "package suite" in result.stderr
