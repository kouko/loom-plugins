from pathlib import Path


def test_shell_formatter():
    root = Path(__file__).resolve().parents[1] / "skills" / "coding-style"
    path = "references/shell.md"
    assert f"| Shell | [{path}]({path}) |" in (root / "SKILL.md").read_text()
    reference = (root / path).read_text()
    formatter = reference.partition("\n## Formatter\n")[2].partition("\n## ")[0]
    row = "| shfmt | `shfmt -d` |"
    assert row in formatter.splitlines()
    assert reference.splitlines().count(row) == 1
    assert "returns or exits with" in " ".join(reference.partition("\n## Formatter\n")[0].split())
