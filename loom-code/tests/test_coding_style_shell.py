from pathlib import Path


def test_shell_formatter():
    root = Path(__file__).resolve().parents[1] / "skills" / "coding-style"
    path = "references/shell.md"
    assert f"| Shell | [{path}]({path}) |" in (root / "SKILL.md").read_text()
    assert "| shfmt | `shfmt -d` |" in (root / path).read_text()
