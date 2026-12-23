from pathlib import Path


def test_antigravity_workspace_and_family_constraints():
    root = Path(__file__).resolve().parents[1] / "skills" / "external-review"
    path = "references/agy.md"
    assert f"| Antigravity | `agy` | [Procedure]({path}) |" in (root / "SKILL.md").read_text()
    body = (root / path).read_text()
    assert body.startswith("# Antigravity\n")
    for field in ("`--add-dir`", "`agy models`", '"allowed_families"', "`--family`",
                  "`accepted-explicit-settings`",
                  "- High risk, such as security, data migration or hard-to-reverse decisions: Carbon.",
                  "- Ordinary: Neon.", "- Small and low risk: Helium.",
                  "effort suffix must equal\n`--effort`", "explicitly named wins"):
        assert field in body
