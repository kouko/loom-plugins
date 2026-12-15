import re
from pathlib import Path


SKILL = Path(__file__).resolve().parents[2] / "skills" / "handoff"
PROCEDURE = SKILL / "references/prepare.md"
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


def test_prepare_procedure():
    entry = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    assert "[Prepare mode](references/prepare.md)" in entry
    text = PROCEDURE.read_text(encoding="utf-8")
    assert text.index("references/handoff-schema.md") < text.index("2. Write")
    assert not [token for token in PREPARE_TOKENS if token not in text]
    assert "loom-workflow:goal-create" in text
    for path in SKILL.rglob("*.md"):
        if path != PROCEDURE and not path.name.startswith("README"):
            assert "goal-create" not in path.read_text(encoding="utf-8")


def test_resume_launcher_section_has_directive_and_example_headings() -> None:
    """
    v0.2.0 gate: the prepare procedure documents the Resume Launcher (init prompt) as a
    prepare-mode output, with a USER DIRECTIVE field, plus good/bad example
    headings.

    WHY: The launcher is the cross-session entry point. Drift here (dropping the
    thin / portable / no-stale-embeds constraints, or the USER DIRECTIVE field)
    would let prepare mode emit a context-re-dump blob that goes stale — the
    exact failure the bad example warns against.
    """
    content = PROCEDURE.read_text(encoding="utf-8")
    content_lower = content.lower()

    # --- Resume Launcher section heading present ---
    assert re.search(r"^#{2,3}\s+.*resume launcher",
                     content_lower, re.MULTILINE), (
        "Resume Launcher section heading not found.\n"
        "Prepare must document the init prompt prepare mode emits."
    )

    # --- USER DIRECTIVE field label present (the optional first-task slot) ---
    assert "USER DIRECTIVE" in content, (
        "'USER DIRECTIVE' field not found in the Resume Launcher spec.\n"
        "The launcher must end with a blank USER DIRECTIVE line."
    )

    # --- both good and bad launcher example headings present ---
    for kind in ("good", "bad"):
        assert re.search(r"^###\s+" + kind + r" example — resume launcher\s*$",
                         content_lower, re.MULTILINE), (
            f"{kind.title()} Resume Launcher example heading not found."
        )
