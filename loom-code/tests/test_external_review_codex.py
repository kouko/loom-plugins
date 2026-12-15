from pathlib import Path


def test_codex_discovery_and_stderr_evidence():
    root = Path(__file__).resolve().parents[1] / "skills" / "external-review"
    path = "references/codex.md"
    assert f"| Codex | `codex` | [Procedure]({path}) |" in (root / "SKILL.md").read_text()
    body = (root / path).read_text()
    assert body.startswith("# Codex\n")
    assert "`model/list`" in body
    assert "stderr" in body and "`observed-model-and-effort`" in body
