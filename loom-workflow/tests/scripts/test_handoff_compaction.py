from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[3]
SKILL_PATH = REPO_ROOT / "loom-workflow/skills/handoff/SKILL.md"
SCHEMA_PATH = (
    REPO_ROOT / "loom-workflow/skills/handoff/references/handoff-schema.md"
)
PREPARE_TOKENS = (
    "git rev-parse HEAD",
    "git rev-parse --abbrev-ref HEAD",
    "git status --short",
    "git log --oneline -5",
    "claude --version",
    "Recent decisions",
    "Verification commands",
    "Confidence flags",
    "Resume Launcher",
    "USER DIRECTIVE:",
    "conversation_language",
    "[T1]",
    "[T2]",
    "Synthesis-check",
)
RESUME_TOKENS = (
    "conversation_language",
    "Expected:",
    "Actual:",
    "REFUSE TO CONTINUE",
    "fail closed",
    "ls -t .claude/handoffs/ | head -1",
    "[T1]",
    "[T2]",
    "Synthesis-check",
)


def test_entrypoint_structure_and_schema_before_artifact_steps():
    """The mode names, state commands, block labels, launcher labels and tier
    tags stay, and both modes point to the schema before they write or read a
    HANDOFF. The entrypoint's prose wording is review-only."""
    text = SKILL_PATH.read_text(encoding="utf-8")

    assert "recap-state" in text
    assert SCHEMA_PATH.is_file()
    for mode, tokens, action in (
        ("Prepare", PREPARE_TOKENS, "2. Write"),
        ("Resume", RESUME_TOKENS, "2. Read"),
    ):
        path = f"references/{mode.lower()}.md"
        assert f"[{mode} mode]({path})" in text
        procedure = (SKILL_PATH.parent / path).read_text(encoding="utf-8")
        missing = [token for token in tokens if token not in procedure]
        assert not missing, f"{mode} no longer names: {missing}"
        assert procedure.index("references/handoff-schema.md") < procedure.index(action)
    schema = SCHEMA_PATH.read_text(encoding="utf-8")
    for token in ("[T1 load-bearing]", "[T2 advisory]", "untagged command", "fail safe"):
        assert token in schema


def test_prepare_mode_names_goal_create():
    """Only Prepare mode names goal-create. The disclaimer's wording, that the
    user invokes it and Prepare mode never does, is review-only."""
    text = SKILL_PATH.read_text(encoding="utf-8")

    prepare = (SCHEMA_PATH.parent / "prepare.md").read_text(encoding="utf-8")
    resume = (SCHEMA_PATH.parent / "resume.md").read_text(encoding="utf-8")
    assert "loom-workflow:goal-create" in prepare
    assert "goal-create" not in text + resume + SCHEMA_PATH.read_text(encoding="utf-8")
