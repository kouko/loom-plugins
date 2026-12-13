from pathlib import Path


def test_swift_formatter():
    root = Path(__file__).resolve().parents[1] / "skills" / "coding-style"
    path = "references/swift.md"
    assert f"| Swift | [{path}]({path}) |" in (root / "SKILL.md").read_text()
    assert "| swift-format | `swift-format lint` |" in (root / path).read_text()
