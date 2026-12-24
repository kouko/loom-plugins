# concern: External-review handoff must keep the owning review contract and its public entry.
"""Tests for loom-workflow/skills/second-opinion tri-language READMEs — Task 8.

Assertions:
  1. All 3 README files exist: README.md, README.ja.md, README.zh-TW.md
  2. Each names the skill and the sibling `critique` skill.
  3. Each documents BOTH modes (`explore` / `audit`).
  4. None claims complete / comprehensive / exhaustive coverage (absence).

The prose of the executor-not-lens distinction, the honest-framing caveats
and the native invocation phrases is left to review.
"""

import re
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parents[2] / "skills" / "second-opinion"
README_EN = SKILL_DIR / "README.md"
README_JA = SKILL_DIR / "README.ja.md"
README_ZHTW = SKILL_DIR / "README.zh-TW.md"
SKILL = SKILL_DIR / "SKILL.md"
DISPATCH = SKILL_DIR / "references" / "dispatch-protocol.md"
REPORT = SKILL_DIR / "references" / "report-contract.md"
PROMPTS = SKILL_DIR / "test-prompts.json"
CLOSING_REVIEW = SKILL_DIR.parents[2] / "loom-code/skills/closing-review/SKILL.md"


def _closing_review_contract():
    """Follow the owner's direct gate route instead of assuming its file location."""
    entry = CLOSING_REVIEW.read_text(encoding="utf-8")
    gate = entry.split("<!-- gate: review.external-dispatch -->", 1)[1].split("<!-- /gate -->", 1)[0]
    route = re.search(r"\]\((references/[^)]+)\)", gate)
    assert route is not None, "closing-review must directly route the outside procedure"
    return entry + "\n" + (CLOSING_REVIEW.parent / route.group(1)).read_text(encoding="utf-8")


READMES = [
    (README_EN, "README.md (EN)"),
    (README_JA, "README.ja.md (JA)"),
    (README_ZHTW, "README.zh-TW.md (zh-TW)"),
]

# Concept matchers — each is a list of candidate substrings; any match satisfies
# the concept. Keys are human-readable concept names used in error messages.
CONCEPT_MATCHERS = {
    "skill-name": ["second-opinion", "Second Opinion"],
    "sibling-distinction": [
        "critique",
    ],
    "mode-explore": ["explore"],
    "mode-audit": ["audit"],
}

REQUIRED_CONCEPTS = [
    "skill-name",
    "sibling-distinction",
    "mode-explore",
    "mode-audit",
]

# Overclaim words the honest framing forbids anywhere in the READMEs.
OVERCLAIM_PATTERN = re.compile(
    r"comprehensive|exhaustive|complete coverage|網羅的|完全な網羅|完整涵蓋|全面涵蓋",
    re.IGNORECASE,
)


def _check_concepts(readme_text: str, label: str) -> None:
    missing = [
        concept
        for concept in REQUIRED_CONCEPTS
        if not any(phrase in readme_text for phrase in CONCEPT_MATCHERS[concept])
    ]
    assert not missing, (
        f"{label}: missing concept(s) {missing}. Checked phrases per concept: "
        + "; ".join(f"{c}: {CONCEPT_MATCHERS[c]}" for c in missing)
    )


def test_all_three_language_readmes_exist_and_agree():
    """Three READMEs exist, name the skill, its sibling and both modes, and
    never overclaim coverage."""

    for path, label in READMES:
        assert path.exists(), f"{label} does not exist at {path}"

    texts = {label: path.read_text(encoding="utf-8") for path, label in READMES}

    for label, text in texts.items():
        _check_concepts(text, label)
        overclaim = OVERCLAIM_PATTERN.search(text)
        assert overclaim is None, (
            f"{label}: coverage overclaim {overclaim.group(0)!r} — the skill's "
            "honest framing forbids describing coverage as complete."
        )


def test_named_external_review_handoff_preserves_owning_contract():
    skill = SKILL.read_text(encoding="utf-8")
    dispatch = DISPATCH.read_text(encoding="utf-8")
    assert "code, plan, or decision" in skill
    assert "loom-code:external-review" in skill
    assert "owning review skill" in skill
    assert "incumbent" in skill
    assert "single checkpoint" in skill
    for absent in ("loom-code/scripts/", "codex exec", "readable scope", "authorized scope"):
        assert absent not in skill
    assert "owning review skill" in dispatch
    assert "loom-code:external-review" in dispatch
    assert "](../../external-review/SKILL.md)" in _closing_review_contract()


def test_readmes_and_prompts_cover_outside_reviews():
    import json

    for path, label in READMES:
        body = path.read_text(encoding="utf-8")
        assert "loom-code:external-review" in body, label
    prompts = json.loads(PROMPTS.read_text(encoding="utf-8"))["prompts"]
    cases = {case["id"]: case for case in prompts}
    for review_type in ("code", "plan", "decision"):
        assert any(review_type in case["prompt"].lower() and
                   "external-review" in case["expected_behavior"]
                   for case in prompts)
    assert len(cases) == len(prompts)


def test_explicit_review_selects_a_real_owner_before_external_execution():
    skill = SKILL.read_text(encoding="utf-8")
    dispatch = DISPATCH.read_text(encoding="utf-8")
    for owner in ("loom-code:closing-review", "loom-code:write-plan", "loom-workflow:critique"):
        assert owner in skill
    assert "assembles the review packet" in skill
    assert "validates the returned verdict" in skill
    assert "owning review skill" in dispatch


def test_coverage_disclaimer_does_not_claim_unobserved_file_access():
    report = REPORT.read_text(encoding="utf-8")
    assert "dispatch packet" in report.lower()
    assert "cannot attest which other files the CLI accessed" in report
    assert "Anything outside that list was not looked at" not in report


def test_readmes_describe_direct_request_and_nonblocking_disclosure():
    markers = {
        README_EN: "no second confirmation",
        README_JA: "二度目の確認",
        README_ZHTW: "第二次確認",
    }
    for path, label in READMES:
        body = path.read_text(encoding="utf-8")
        assert "loom-code:external-review" in body, label
        assert markers[path] in body.lower(), label


def test_prompt_cases_cover_direct_request_and_ambiguous_boundaries():
    import json

    cases = json.loads(PROMPTS.read_text(encoding="utf-8"))["prompts"]
    by_id = {case["id"]: case for case in cases}
    assert "without a second confirmation" in by_id[10]["expected_behavior"]
    assert "ambiguous target" in by_id[11]["expected_behavior"]
    assert "expanded scope" in by_id[12]["expected_behavior"]
    assert "suggestion alone" in by_id[13]["expected_behavior"]
