"""Guard for design-system's lookup guidance (`references/knowledge-triage.md`):
where a question goes when neither PRINCIPLES.md nor the user settles it.
"""
from __future__ import annotations

import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO_ROOT / "loom-code/scripts"))
from prose_pin import affirms, flat_prose, pins_exact_sentence  # noqa: E402

SKILL_ROOT = REPO_ROOT / "loom-design/skills/design-system"
TRIAGE = SKILL_ROOT / "references/knowledge-triage.md"

OUTSIDE_EVIDENCE_ROUTE = (
    "Send", "`loom-design:design-research`", "`domain-convention`", "`craft`",
)
WEB_SEARCH_BAN = "This skill never searches the web and never guesses the answer."
RETIRED_TERMS = (
    "Axis 4", "SHAPING", "DEFERRABLE", "evidence_needed", "NEEDS_REVISION",
    "write-spec", "closing-review",
)


def test_skill_mounts_the_reference():
    assert "`references/knowledge-triage.md`" in flat_prose(SKILL_ROOT / "SKILL.md")


def test_references_dir_stays_flat():
    assert [child for child in TRIAGE.parent.iterdir() if child.is_dir()] == []


def test_three_question_kinds_are_named():
    text = flat_prose(TRIAGE)
    for kind in ("project-local", "domain-convention", "craft"):
        assert f"**`{kind}`**" in text, kind


def test_outside_evidence_questions_go_to_design_research():
    example = (
        "Send `domain-convention` and `craft` questions to "
        "`loom-design:design-research`."
    )
    assert affirms(example, *OUTSIDE_EVIDENCE_ROUTE)
    assert not affirms(f"Never {example}", *OUTSIDE_EVIDENCE_ROUTE)
    assert affirms(flat_prose(TRIAGE), *OUTSIDE_EVIDENCE_ROUTE)


def test_web_search_ban_stands():
    assert pins_exact_sentence(flat_prose(TRIAGE), WEB_SEARCH_BAN)


def test_retired_terms_are_absent():
    text = flat_prose(TRIAGE).lower()
    assert [term for term in RETIRED_TERMS if term.lower() in text] == []
