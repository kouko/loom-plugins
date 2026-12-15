import re
from pathlib import Path


def test_explore_owns_blind_comparison_roles_and_normalization():
    skill = Path(__file__).resolve().parents[2] / "skills" / "independent-advisor"
    entry = (skill / "SKILL.md").read_text(encoding="utf-8")
    routes = re.findall(r"^\| `explore` \|[^|]+\| \[[^\]]+\]\((references/[^)]+\.md)\)", entry, re.M)
    assert len(routes) == 1
    explore = (skill / routes[0]).read_text(encoding="utf-8")
    for token in ("`proposer`", "`normalizer`", "`blind judge`", "`normalized_by_is_incumbent_author`"):
        assert token in explore
