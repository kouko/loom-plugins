from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[3]
SKILL_PATH = REPO_ROOT / "loom-workflow/skills/handoff/SKILL.md"
SCHEMA_PATH = (
    REPO_ROOT / "loom-workflow/skills/handoff/references/handoff-schema.md"
)


def test_entrypoint_and_shared_tier_contract():
    text = SKILL_PATH.read_text(encoding="utf-8")
    assert "recap-state" in text
    assert "references/handoff-schema.md" in text
    assert SCHEMA_PATH.is_file()
    schema = SCHEMA_PATH.read_text(encoding="utf-8")
    for token in ("[T1 load-bearing]", "[T2 advisory]", "untagged command", "fail safe"):
        assert token in schema
