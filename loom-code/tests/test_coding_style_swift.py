from pathlib import Path


def test_swift_formatter():
    root = Path(__file__).resolve().parents[1] / "skills" / "coding-style"
    path = "references/swift.md"
    assert f"| Swift | [{path}]({path}) |" in (root / "SKILL.md").read_text()
    reference = (root / path).read_text()
    formatter = reference.partition("\n## Formatter\n")[2].partition("\n## ")[0]
    row = "| swift-format | `swift-format lint` |"
    assert row in formatter.splitlines()
    assert reference.splitlines().count(row) == 1
    assert "`///`" in reference.partition("\n## Formatter\n")[0]
