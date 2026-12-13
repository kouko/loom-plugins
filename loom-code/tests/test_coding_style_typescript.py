from pathlib import Path


def test_typescript_formatter():
    root = Path(__file__).resolve().parents[1] / "skills" / "coding-style"
    path = "references/typescript.md"
    assert f"| TypeScript | [{path}]({path}) |" in (root / "SKILL.md").read_text()
    assert "| Prettier | `prettier --check` |" in (root / path).read_text()
