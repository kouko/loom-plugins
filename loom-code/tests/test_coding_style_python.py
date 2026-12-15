from pathlib import Path


def test_python_formatter():
    root = Path(__file__).resolve().parents[1] / "skills" / "coding-style"
    path = "references/python.md"
    assert f"| Python | [{path}]({path}) |" in (root / "SKILL.md").read_text()
    reference = (root / path).read_text()
    formatter = reference.partition("\n## Formatter\n")[2].partition("\n## ")[0]
    row = "| Black | `black --check` |"
    assert row in formatter.splitlines()
    assert reference.splitlines().count(row) == 1
    assert "`uvx black --check`" in formatter
    assert "PEP 257" in reference.partition("\n## Formatter\n")[0]
