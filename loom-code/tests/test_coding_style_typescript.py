from pathlib import Path


def test_typescript_formatter():
    root = Path(__file__).resolve().parents[1] / "skills" / "coding-style"
    path = "references/typescript.md"
    assert f"| TypeScript | [{path}]({path}) |" in (root / "SKILL.md").read_text()
    reference = (root / path).read_text()
    formatter = reference.partition("\n## Formatter\n")[2].partition("\n## ")[0]
    row = "| Prettier | `prettier --check` |"
    assert row in formatter.splitlines()
    assert reference.splitlines().count(row) == 1
    assert "TSDoc / JSDoc" in reference.partition("\n## Formatter\n")[0]
