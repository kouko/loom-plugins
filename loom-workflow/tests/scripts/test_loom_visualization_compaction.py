from pathlib import Path
import re
import shutil

import pytest


REPO_ROOT = Path(__file__).resolve().parents[3]
SKILL_DIR = REPO_ROOT / "loom-workflow/skills/loom-visualization"
SKILL_PATH = SKILL_DIR / "SKILL.md"
PAGE_MODE_PATH = SKILL_DIR / "references/page-mode.md"
WORD_CAP = 4_500
# All Markdown in the skill folder before the 2026-12-22 trim.
TOTAL_WORDS_BEFORE_TRIM = 28_217

TEMPLATES = (
    "01-option-comparison",
    "02-linear-steps",
    "03-branching-decision",
    "04-reasoning-chain",
    "05-state-lifecycle",
    "06-actor-sequence",
    "07-hierarchy",
    "08-system-architecture",
    "09-data-model",
    "10-timeline",
    "11-quantity",
)
POINTERS = (
    *(f"templates/{name}.md" for name in TEMPLATES),
    "scripts/detect_client.py",
    "scripts/generate.py",
    "scripts/align.py",
    "references/client-matrix.md",
    "references/page-mode.md",
    "references/plain-language.md",
    "references/tables-chat.md",
    "references/fidelity-check.md",
    "assets/cot-report-template.md",
)
STRUCTURAL_TOKENS = (
    "scripts/detect_client.py --target",
    "obsidian:obsidian-mermaid-visualizer",
)
PAGE_MODE_TOKENS = (
    "think-orbit:thinking-session",
    "think-orbit:break-assumption",
    "File mode",
    "Conversation mode",
    "Rejected options",
    "Assumptions",
    "Open questions",
    "Co-premises",
    "r1 -->|",
    "<name>.fidelity.md",
    "reviewed_md_sha256:",
    "${TMPDIR:-/tmp}/loom-visualization/",
)


def _ascii_owner(skill):
    entry = (skill / "SKILL.md").read_text(encoding="utf-8")
    routes = re.findall(r"\[[^\]]+\]\((references/ascii-execution\.md)\)", entry)
    assert len(routes) == 1, "one direct complete ASCII-execution route"
    return skill / routes[0]


def _validate_ascii_ownership(skill):
    owner = _ascii_owner(skill)
    # Original generator failure rule, independent of the candidate's layout.
    rule = "Change the JSON input and regenerate."
    assert rule in owner.read_text(encoding="utf-8")
    for document in [skill / "SKILL.md", *(skill / "references").glob("*.md")]:
        if document != owner:
            assert rule not in document.read_text(encoding="utf-8")
    return owner


def test_ascii_execution_edit_is_confined_to_its_owner(tmp_path):
    skill = tmp_path / "loom-visualization"
    shutil.copytree(SKILL_DIR, skill)
    owner = _validate_ascii_ownership(skill)
    before = {p.relative_to(skill): p.read_bytes() for p in skill.rglob("*") if p.is_file()}
    with owner.open("a", encoding="utf-8") as stream:
        stream.write("\nKeep alignment diagnostics with the generated artifact.\n")
    assert _ascii_owner(skill).read_bytes() != before[owner.relative_to(skill)]
    _validate_ascii_ownership(skill)
    assert {p.relative_to(skill) for p in skill.rglob("*") if p.is_file()
            and p.read_bytes() != before[p.relative_to(skill)]} == {owner.relative_to(skill)}


def test_ascii_rule_leaks_to_prose_entry_or_sibling_are_rejected(tmp_path):
    skill = tmp_path / "loom-visualization"
    shutil.copytree(SKILL_DIR, skill)
    owner = _validate_ascii_ownership(skill)
    rule = "Change the JSON input and regenerate."
    sibling = next(p for p in (skill / "references").glob("*.md") if p != owner)
    for target in (skill / "SKILL.md", sibling):
        pristine = target.read_text(encoding="utf-8")
        target.write_text(pristine + "\n" + rule + "\n", encoding="utf-8")
        assert target.read_text(encoding="utf-8") != pristine
        with pytest.raises(AssertionError):
            _validate_ascii_ownership(skill)
        target.write_text(pristine, encoding="utf-8")


def test_entrypoint_has_required_sections_and_routes():
    """Headings and the files the entrypoint routes to, each of which exists.
    The entrypoint's wording is review-only."""
    text = SKILL_PATH.read_text(encoding="utf-8") + "\n" + _ascii_owner(SKILL_DIR).read_text(encoding="utf-8")

    assert text.startswith("---\nname: loom-visualization\n")
    for heading in (
        "## Boundary",
        "## Step 1",
        "## Step 2",
        "## Step 3",
        "## Step 4",
        "## Page mode",
        "## Failure modes to refuse",
    ):
        assert heading in text, heading

    for pointer in POINTERS:
        assert pointer in text, pointer
        assert (SKILL_DIR / pointer).is_file(), pointer
    missing = [token for token in STRUCTURAL_TOKENS if token not in text]
    assert not missing, f"entrypoint no longer names: {missing}"


def test_entrypoint_within_word_cap():
    assert len(SKILL_PATH.read_text(encoding="utf-8").split()) <= WORD_CAP


def test_skill_folder_words_stay_below_the_pre_trim_total():
    total = sum(len(p.read_text(encoding="utf-8").split()) for p in SKILL_DIR.rglob("*.md"))
    assert total < TOTAL_WORDS_BEFORE_TRIM


def test_client_script_runs_only_for_a_file_target():
    """No client detection before a chat diagram; the vault check keeps --target."""
    text = SKILL_PATH.read_text(encoding="utf-8")
    runs = re.findall(r"scripts/detect_client\.py(.{0,10})", text)
    assert runs and all(run.startswith(" --target") for run in runs), runs
    for document in (SKILL_PATH, *(SKILL_DIR / "templates").glob("*.md")):
        assert "client check" not in " ".join(document.read_text(encoding="utf-8").split()), document.name


def test_page_mode_keeps_structural_tokens_and_render_verify_commands():
    """Skill ids, mode and extraction labels, layout, path and field tokens,
    and the render and verify commands in order; page mode's prose wording is
    review-only."""
    text = SKILL_PATH.read_text(encoding="utf-8") + PAGE_MODE_PATH.read_text(
        encoding="utf-8"
    )

    missing = [token for token in PAGE_MODE_TOKENS if token not in text]
    assert not missing, f"page mode no longer names: {missing}"

    commands = "\n".join(
        [
            "python3 <skill-dir>/scripts/render_cot_html.py <file>.md",
            "python3 <skill-dir>/scripts/verify_cot_html.py --render --stamp <file>.html",
            "python3 <skill-dir>/scripts/render_cot_html.py <file>.md",
        ]
    )
    assert commands in text
    assert "cot-explain" not in text
