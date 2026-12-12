from pathlib import Path
import re
import shutil

import pytest


REPO_ROOT = Path(__file__).resolve().parents[3]
SKILL_PATH = REPO_ROOT / "loom-workflow/skills/independent-advisor/SKILL.md"
REFERENCES = (
    "references/executor-detection.md",
    "references/dispatch-protocol.md",
    "references/report-contract.md",
)
STRUCTURAL_TOKENS = [
    "name: independent-advisor",
    "version: 0.1.0",
    "`explore`",
    "`audit`",
    "`mode_basis`",
    "`mode_override`",
    "`loom-code:external-review`",
    "owning review skill",
    "incumbent",
    "consent record",
    "`review_root`",
    "`allowed_families`",
    "`filesystem_access_outside_root`",
    "`filesystem_write_not_guaranteed`",
    "`proposer`",
    "`normalizer`",
    "`blind judge`",
    "`actual_cost`",
    "`corroborated_by`",
    "`coverage_disclaimer`",
    "`degraded_legs`",
    "`early_stopped`",
    "`known_weaknesses`",
    "`leg_count`",
    "`scope_boundary`",
]
REFERENCE_TOKENS = {
    "references/executor-detection.md": [
        "`loom-code:external-review`",
        "owning review skill",
        "complete consent record",
        "`review_root`",
        "`allowed_families`",
        "`filesystem_access_outside_root`",
        "`filesystem_write_not_guaranteed`",
        "explicit model and effort",
        "evidence level",
    ],
    "references/dispatch-protocol.md": ["`normalized_by_is_incumbent_author`"],
    "references/report-contract.md": [
        "divergence_points",
        "known_weaknesses",
        "coverage_disclaimer",
        "degraded_legs",
        "`evidence_level`",
        "`refusal`",
        "`empty-output`",
        "`missing-field`",
        "`no-reasoning-trace`",
        "`restates-input`",
        "`unbacked-claim`",
    ],
}


def _report_owner(skill):
    entry = (skill / "SKILL.md").read_text(encoding="utf-8")
    routes = re.findall(r"\[[^\]]+\]\((references/report-contract\.md)\)", entry)
    assert len(routes) == 1, "one direct complete report-contract route"
    return skill / routes[0]


def _validate_report_ownership(skill):
    owner = _report_owner(skill)
    entry_report = (skill / "SKILL.md").read_text(encoding="utf-8").split("## The report\n", 1)[1]
    assert not re.search(r"\b(no-hit|blindness|coverage|divergence_points|actual_cost)\b", entry_report), (
        "report-specific rules belong to the report authority, not its loading route")
    # Fixed original obligation, independent of the candidate's presentation.
    rule = "Completeness claims **never appear in the report**"
    assert rule in owner.read_text(encoding="utf-8")
    for document in (skill / "references").glob("*.md"):
        if document != owner:
            assert rule not in document.read_text(encoding="utf-8")
    return owner


def _advisor_contract_text():
    """Follow the entry's direct report authority, including its honesty rules."""
    entry = SKILL_PATH.read_text(encoding="utf-8")
    return entry + "\n" + _report_owner(SKILL_PATH.parent).read_text(encoding="utf-8")


def test_report_rule_edit_is_confined_to_its_existing_authority(tmp_path):
    skill = tmp_path / "advisor"
    shutil.copytree(SKILL_PATH.parent, skill)
    owner = _validate_report_ownership(skill)
    before = {p.relative_to(skill): p.read_bytes() for p in skill.rglob("*") if p.is_file()}
    with owner.open("a", encoding="utf-8") as stream:
        stream.write("\nNever omit attribution from externally authored report passages.\n")
    assert _report_owner(skill).read_bytes() != before[owner.relative_to(skill)]
    _validate_report_ownership(skill)
    assert {p.relative_to(skill) for p in skill.rglob("*") if p.is_file()
            and p.read_bytes() != before[p.relative_to(skill)]} == {owner.relative_to(skill)}


def test_report_rule_leaks_to_entry_or_sibling_are_rejected(tmp_path):
    skill = tmp_path / "advisor"
    shutil.copytree(SKILL_PATH.parent, skill)
    owner = _validate_report_ownership(skill)
    rule = "Completeness claims **never appear in the report**; require a coverage disclaimer."
    sibling = next(p for p in (skill / "references").glob("*.md") if p != owner)
    for target in (skill / "SKILL.md", sibling):
        pristine = target.read_text(encoding="utf-8")
        target.write_text(pristine + "\n" + rule + "\n", encoding="utf-8")
        assert target.read_text(encoding="utf-8") != pristine
        with pytest.raises(AssertionError):
            _validate_report_ownership(skill)
        target.write_text(pristine, encoding="utf-8")


def test_entrypoint_points_to_references_that_resolve():
    """Each reference the entrypoint routes to exists. The entrypoint's and the
    references' wording is review-only."""
    assert SKILL_PATH.is_file(), f"missing entrypoint: {SKILL_PATH}"
    text = SKILL_PATH.read_text(encoding="utf-8")

    for reference in REFERENCES:
        assert reference in text, reference
        assert (SKILL_PATH.parent / reference).is_file(), reference


def test_entrypoint_and_references_keep_structural_tokens():
    """Keep consultation roles and reports alongside the named outside handoff."""
    text = _advisor_contract_text()

    missing = [token for token in STRUCTURAL_TOKENS if token not in text]
    assert not missing, f"entrypoint no longer names: {missing}"
    for reference, tokens in REFERENCE_TOKENS.items():
        reference_text = (SKILL_PATH.parent / reference).read_text(encoding="utf-8")
        missing = [token for token in tokens if token not in reference_text]
        assert not missing, f"{reference} no longer names: {missing}"


def test_advisor_does_not_reintroduce_its_retired_cli_probe():
    """The shared executor owns CLI-specific commands and credential checks."""
    entrypoint = _advisor_contract_text()
    detection = (SKILL_PATH.parent / REFERENCES[0]).read_text(encoding="utf-8")
    for stale_token in (
        "`credential-missing`",
        "`credential-unusable`",
        "codex exec",
        "model_reasoning_effort=",
        "--skip-git-repo-check",
    ):
        assert stale_token not in entrypoint
        assert stale_token not in detection


def test_skill_body_stays_under_the_repo_word_cap():
    # mirrors WORD_HARD_CAP in scripts/check-skill-structure.py (CHK-SKL-010)
    assert SKILL_PATH.is_file(), f"missing entrypoint: {SKILL_PATH}"
    word_hard_cap = 4500
    word_count = len(SKILL_PATH.read_text(encoding="utf-8").split())
    assert word_count <= word_hard_cap, (
        f"SKILL.md is {word_count} words, over the {word_hard_cap}-word hard cap"
    )
