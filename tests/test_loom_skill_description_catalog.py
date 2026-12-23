"""Freeze Loom's description budget and the routing-evaluation corpus.

The baseline describes the 20 leaf skills before the router change.  Candidate
accounting deliberately includes every router description: counting only leaf
descriptions would make an apparent saving that a new Codex session cannot
actually receive.
"""

from __future__ import annotations

import json
import hashlib
import re
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
LOOM_PLUGINS = ("loom-code", "loom-design", "loom-workflow")
BASELINE_LEAF_COUNT = 20
BASELINE_RENDERED_DESCRIPTION_CHARS = 6_746
DESCRIPTION_BUDGET = 4_047
# The standalone project retrospective adds 229 characters. The renamed
# skill retrospective grew by 53 characters to state its source and session
# scope. Keep the 60% limit on the unchanged catalog and its 129-char baseline.
PROJECT_RETRO_DESCRIPTION_CHARS = 229
SKILL_RETRO_DESCRIPTION_CHARS = 182
SKILL_RETRO_DESCRIPTION_DELTA = 53
INTERACTIVE_DIAGRAM_DESCRIPTION_CHARS = 213
# Explicit admission for the optional counted research tool; the frozen
# catalog and its 60% limit remain unchanged.
ENGINEERING_RESEARCH_DESCRIPTION_CHARS = 238
DESIGN_RESEARCH_DESCRIPTION_CHARS = 222
# Explicit admission for the independent, optional prototype tool.
PROTOTYPE_DESCRIPTION_CHARS = 241
# Explicit admission for the shared standards and advisory assessment provider.
ENGINEERING_QUALITY_DESCRIPTION_CHARS = 281
# Explicit admission for next-action judgment, contextual pre-stop selection
# and the pre-completion moment outside a Loom change (369 before that moment
# was named); keep the frozen catalog and its 60% limit unchanged.
WHATS_NEXT_DESCRIPTION_CHARS = 422
# Explicit admission for the herdr operator skill; keep the frozen catalog.
LOOM_HERDR_DESCRIPTION_CHARS = 247
# Explicit admission for the cross-language comment doctrine skill.
CODING_STYLE_DESCRIPTION_CHARS = 185
# Explicit admission for external skill comparison and method discovery.
SKILL_ON_DEMAND_DESCRIPTION_CHARS = 196
ROUTER_NAMES = {
    "loom-code": "using-loom-code",
    "loom-design": "using-loom-design",
    "loom-workflow": "using-loom-workflow",
}
CORPUS = (
    REPO_ROOT
    / "docs/skill-dogfood/2026-09-13-compress-loom-skill-descriptions/cases.md"
)
CASE_BLOCK = re.compile(r"```json routing-cases\n(?P<body>.*?)\n```", re.DOTALL)
# Leaves renamed after the baseline was frozen. The baseline in cases.md is a
# historical record and is not re-frozen; its paths are mapped through this
# table before comparing with the on-disk set, so the hash stays pinned.
# Leaves added after the baseline was frozen; they stay outside the frozen
# hash but still count toward the rendered description budget.
ADDED_LEAVES = {
    "loom-workflow/skills/roadmap/SKILL.md",
    "loom-code/skills/external-review/SKILL.md",
    "loom-design/skills/architecture-design/SKILL.md",
    "loom-workflow/skills/project-retro/SKILL.md",
    "loom-workflow/skills/loom-interactive-diagram/SKILL.md",
    "loom-code/skills/engineering-research/SKILL.md",
    "loom-code/skills/engineering-quality/SKILL.md",
    "loom-design/skills/design-research/SKILL.md",
    "loom-design/skills/prototype/SKILL.md",
    "loom-workflow/skills/whats-next/SKILL.md",
    "loom-workflow/skills/loom-herdr/SKILL.md",
    "loom-code/skills/coding-style/SKILL.md",
    "loom-workflow/skills/skill-on-demand/SKILL.md",
}
# The old frozen corpus stays historical; roadmap replaces a retired capability
# rather than renaming the same behavior. Both sides count toward current total.
RETIRED_LEAVES = {"loom-workflow/skills/decision-map/SKILL.md"}
RENAMED_LEAVES = {
    "loom-workflow/skills/cot-explain/SKILL.md": "loom-workflow/skills/loom-visualization/SKILL.md",
    "loom-workflow/skills/distill-sessions/SKILL.md": "loom-workflow/skills/skill-retro/SKILL.md",
    "loom-workflow/skills/independent-advisor/SKILL.md": "loom-workflow/skills/second-opinion/SKILL.md",
}


def _render_description(text: str) -> str:
    """Render the frontmatter block scalar as Codex receives it."""

    lines = text.split("\n---\n", 1)[0].splitlines()
    header = re.compile(r"description:[ \t]*\|[-+]?[ \t]*")
    start = next((i for i, line in enumerate(lines) if header.fullmatch(line)), None)
    assert start is not None, "missing block-scalar description"
    body = []
    # The block runs over indented and blank lines until the next top-level key.
    for line in lines[start + 1:]:
        if line.strip() and not line[0].isspace():
            break
        body.append(line.strip())
    return " ".join(part for part in body if part)


def _description(skill_md: Path) -> str:
    return _render_description(skill_md.read_text(encoding="utf-8"))


def _baseline() -> dict[str, str]:
    match = re.search(
        r"```json description-baseline\n(.*?)\n```",
        CORPUS.read_text(encoding="utf-8"), re.DOTALL,
    )
    assert match, "missing frozen description baseline"
    return json.loads(match.group(1))


def _skills() -> dict[str, dict[str, Path]]:
    return {
        plugin: {
            skill_md.parent.name: skill_md
            for skill_md in sorted((REPO_ROOT / plugin / "skills").glob("*/SKILL.md"))
        }
        for plugin in LOOM_PLUGINS
    }


def _routing_cases() -> list[dict[str, object]]:
    text = CORPUS.read_text(encoding="utf-8")
    match = CASE_BLOCK.search(text)
    assert match, "cases.md must contain one ```json routing-cases block"
    cases = json.loads(match.group("body"))
    assert isinstance(cases, list)
    # The frozen cases keep the names of their time; read them as today's names.
    renamed = {Path(old).parent.name: Path(new).parent.name for old, new in RENAMED_LEAVES.items()}
    for case in cases:
        case["expected"] = renamed.get(case["expected"], case["expected"])
        case["forbidden"] = [renamed.get(name, name) for name in case["forbidden"]]
    return cases


def test_frozen_leaf_baseline_is_accounted_before_router_edits() -> None:
    """The W0 RED must be attributable to the candidate, not a moving baseline."""

    skills = _skills()
    leaf_paths = {
        str(skill_md.relative_to(REPO_ROOT))
        for plugin, skill_map in skills.items()
        for name, skill_md in skill_map.items()
        if name != ROUTER_NAMES[plugin]
    }

    baseline = _baseline()
    historical = {RENAMED_LEAVES.get(path, path) for path in baseline}
    assert RETIRED_LEAVES <= historical
    assert leaf_paths - ADDED_LEAVES == historical - RETIRED_LEAVES
    assert len(baseline) == BASELINE_LEAF_COUNT
    assert hashlib.sha256("\n".join(baseline.values()).encode()).hexdigest() == (
        "96d9cc72c5fa5e35e28ecd3596ff797bb430261ee209b82c5a52ceb793ffc275"
    )
    assert sum(map(len, baseline.values())) == BASELINE_RENDERED_DESCRIPTION_CHARS
    assert sum(len(value.split()) for value in baseline.values()) == 1052


def test_description_accounting_excludes_bodies_and_other_metadata() -> None:
    text = "---\nname: example\ndescription: |\n  Only this\n  is counted.\nversion: 99\n---\n"
    assert _render_description(text) == "Only this is counted."
    assert _render_description(text + "description: |\n  decoy\n" * 1000) == (
        "Only this is counted."
    )


def test_description_block_scalar_keeps_text_after_blank_line() -> None:
    text = "---\nname: example\ndescription: |\n  First part.\n\n  Hidden part.\n\nversion: 1\n---\n"
    assert _render_description(text) == "First part. Hidden part."
    # The same when the description is the last frontmatter key.
    assert _render_description(text.replace("\nversion: 1\n", "")) == "First part. Hidden part."


def test_candidate_has_exactly_one_router_per_loom_plugin() -> None:
    """Routers are a bounded addition, not a hidden expansion of the surface."""

    skills = _skills()
    missing = [
        f"{plugin}/skills/{router}/SKILL.md"
        for plugin, router in ROUTER_NAMES.items()
        if router not in skills[plugin]
    ]
    assert not missing, f"missing Loom routers: {', '.join(missing)}"

    assert sum(len(skill_map) for skill_map in skills.values()) == (
        BASELINE_LEAF_COUNT - len(RETIRED_LEAVES) + len(ADDED_LEAVES) + len(ROUTER_NAMES)
    )


def test_candidate_rendered_description_total_counts_router_overhead() -> None:
    """All exposed descriptions, including router metadata, fit the net budget."""

    descriptions = [
        _description(skill_md)
        for skill_map in _skills().values()
        for skill_md in skill_map.values()
    ]
    candidate = sum(map(len, descriptions))
    project_retro = _description(_skills()["loom-workflow"]["project-retro"])
    skill_retro = _description(_skills()["loom-workflow"]["skill-retro"])
    interactive_diagram = _description(_skills()["loom-workflow"]["loom-interactive-diagram"])
    assert len(project_retro) == PROJECT_RETRO_DESCRIPTION_CHARS
    assert len(skill_retro) == SKILL_RETRO_DESCRIPTION_CHARS
    assert len(interactive_diagram) == INTERACTIVE_DIAGRAM_DESCRIPTION_CHARS
    research = _description(_skills()["loom-code"]["engineering-research"])
    assert len(research) == ENGINEERING_RESEARCH_DESCRIPTION_CHARS
    design_research = _description(_skills()["loom-design"]["design-research"])
    assert len(design_research) == DESIGN_RESEARCH_DESCRIPTION_CHARS
    prototype = _description(_skills()["loom-design"]["prototype"])
    assert len(prototype) == PROTOTYPE_DESCRIPTION_CHARS
    engineering_quality = _description(_skills()["loom-code"]["engineering-quality"])
    assert len(engineering_quality) == ENGINEERING_QUALITY_DESCRIPTION_CHARS
    whats_next = _description(_skills()["loom-workflow"]["whats-next"])
    assert len(whats_next) == WHATS_NEXT_DESCRIPTION_CHARS
    loom_herdr = _description(_skills()["loom-workflow"]["loom-herdr"])
    assert len(loom_herdr) == LOOM_HERDR_DESCRIPTION_CHARS
    coding_style = _description(_skills()["loom-code"]["coding-style"])
    assert len(coding_style) == CODING_STYLE_DESCRIPTION_CHARS
    skill_on_demand = _description(_skills()["loom-workflow"]["skill-on-demand"])
    assert len(skill_on_demand) == SKILL_ON_DEMAND_DESCRIPTION_CHARS
    exception = (PROJECT_RETRO_DESCRIPTION_CHARS + SKILL_RETRO_DESCRIPTION_DELTA
                 + INTERACTIVE_DIAGRAM_DESCRIPTION_CHARS + ENGINEERING_RESEARCH_DESCRIPTION_CHARS
                 + DESIGN_RESEARCH_DESCRIPTION_CHARS + PROTOTYPE_DESCRIPTION_CHARS
                 + ENGINEERING_QUALITY_DESCRIPTION_CHARS
                 + WHATS_NEXT_DESCRIPTION_CHARS
                 + LOOM_HERDR_DESCRIPTION_CHARS
                 + CODING_STYLE_DESCRIPTION_CHARS
                 + SKILL_ON_DEMAND_DESCRIPTION_CHARS)
    assert candidate <= DESCRIPTION_BUDGET + exception
    assert (candidate - exception) * 100 <= BASELINE_RENDERED_DESCRIPTION_CHARS * 60


def test_interactive_diagram_description_names_default_format_and_readback() -> None:
    description = _description(_skills()["loom-workflow"]["loom-interactive-diagram"])
    assert "agent needs to create a diagram" in description
    assert "read back saved changes" in description
    assert "draw.io is the default format" in description
    assert "including draw.io files" not in description


def test_entry_descriptions_claim_unnamed_feature_and_bug_fix_requests() -> None:
    """capture-intent is the entry for unbranded work; write-plan needs an intent."""
    skills = _skills()
    entry = _description(skills["loom-design"]["capture-intent"]).lower()
    for phrase in ("feature", "fix a bug", "before editing", "loom is not named",
                   "typo", "rename", "non-software"):
        assert phrase in entry, phrase
    plan = _description(skills["loom-code"]["write-plan"]).lower()
    assert "starting work without a plan" not in plan
    assert "confirmed intent" in plan
    assert "bug report" not in _description(skills["loom-code"]["maintain"]).lower()


def test_router_tables_preserve_direct_leaf_targets() -> None:
    """Check executable links, not an inferred model verdict."""
    for plugin, skills in _skills().items():
        router_name = ROUTER_NAMES[plugin]
        router = skills[router_name].read_text(encoding="utf-8")
        targets = re.findall(r"\]\(\.\./([^/]+)/SKILL\.md\)", router)
        assert len(targets) == len(set(targets))
        # Prototype is discovered independently; the existing router still
        # preserves every previously routable leaf and does not call it.
        independent = {"prototype"} if plugin == "loom-design" else set()
        assert set(targets) == set(skills) - {router_name} - independent


def test_routing_corpus_covers_positive_boundary_and_non_trigger_cases() -> None:
    """Keep W2 dogfooding honest about routing, not merely byte reduction."""

    cases = _routing_cases()
    by_id = {case["id"]: case for case in cases}
    assert set(by_id) == {
        "plugin-umbrella",
        "direct-leaf",
        "adjacent-skill-collision",
        "ordinary-request",
        "multilingual-request",
        "explicit-only-goal-create",
        "held-out-design-specific",
        "held-out-workflow-specific",
        "held-out-unnamed-goal",
        "held-out-design-umbrella",
        "held-out-workflow-umbrella",
    }

    assert len(cases) == len(by_id), "duplicate routing case id"
    available = {name for skills in _skills().values() for name in skills} | {"none"}
    for case in cases:
        assert case["expected"] in available
        assert set(case["forbidden"]) <= available
        assert case["expected"] not in case["forbidden"]
        assert case["request"].strip()

    assert by_id["plugin-umbrella"]["expected"] == "using-loom-code"
    assert by_id["direct-leaf"]["expected"] == "write-plan"
    assert by_id["adjacent-skill-collision"]["expected"] == "write-plan"
    assert "capture-intent" in by_id["adjacent-skill-collision"]["forbidden"]
    assert by_id["ordinary-request"]["expected"] == "none"
    assert by_id["multilingual-request"]["expected"] == "write-spec"
    assert by_id["explicit-only-goal-create"]["expected"] == "goal-create"
    assert by_id["explicit-only-goal-create"]["invocation"] == "explicit-only"
    assert by_id["held-out-design-specific"]["expected"] == "design-system"
    assert by_id["held-out-workflow-specific"]["expected"] == "critique"
    assert by_id["held-out-design-umbrella"]["expected"] == "using-loom-design"
    assert by_id["held-out-workflow-umbrella"]["expected"] == "using-loom-workflow"
    assert by_id["held-out-unnamed-goal"]["expected"] == "none"
    assert "goal-create" in by_id["held-out-unnamed-goal"]["forbidden"]
