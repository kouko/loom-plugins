from pathlib import Path


def test_antigravity_workspace_and_family_constraints():
    root = Path(__file__).resolve().parents[1] / "skills" / "external-review"
    path = "references/agy.md"
    assert f"| Antigravity | `agy` | [Procedure]({path}) |" in (root / "SKILL.md").read_text()
    body = (root / path).read_text()
    assert body.startswith("# Antigravity\n")
    for field in ("`--add-dir`", "`agy models`", "`--family`",
                  "`accepted-explicit-settings`",
                  "decisions: Carbon.", "Ordinary: Neon.", "low risk: Helium.",
                  "When a name ends in an effort",
                  "user explicitly named", "report that instead of guessing"):
        assert field in body
