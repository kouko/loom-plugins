from pathlib import Path


def test_python_formatter():
    root = Path(__file__).resolve().parents[1] / "skills" / "coding-style"
    path = "references/python.md"
    assert f"| Python | [{path}]({path}) |" in (root / "SKILL.md").read_text()
    assert "| Black | `black --check` |" in (root / path).read_text()
