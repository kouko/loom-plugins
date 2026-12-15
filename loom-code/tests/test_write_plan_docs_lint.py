from pathlib import Path


def test_missing_docs_lint_uses_none_without_discovery():
    root = Path(__file__).resolve().parents[1] / "skills" / "write-plan"
    assert "| docs-lint | [Documentation checks](references/docs-lint.md) |" in (root / "SKILL.md").read_text()
    policy = " ".join((root / "references/docs-lint.md").read_text().split())
    assert "never installs a docs linter" in policy
    assert "never asks about one" in policy
    assert "line is absent, treat it as `none`" in policy
    assert "no detection step" in policy
    assert "style findings capped at `nit`" in policy
