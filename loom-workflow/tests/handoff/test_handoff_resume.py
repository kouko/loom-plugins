from pathlib import Path


SKILL = Path(__file__).resolve().parents[2] / "skills" / "handoff"
PROCEDURE = SKILL / "references/resume.md"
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


def test_resume_procedure():
    entry = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    assert "[Resume mode](references/resume.md)" in entry
    text = PROCEDURE.read_text(encoding="utf-8")
    assert text.index("references/handoff-schema.md") < text.index("2. Read")
    assert not [token for token in RESUME_TOKENS if token not in text]
