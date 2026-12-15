import re
import sys
from pathlib import Path

SKILL = Path(__file__).resolve().parents[2] / "skills" / "independent-advisor"
sys.path.insert(0, str(SKILL.parents[2] / "loom-code/scripts"))
from prose_pin import affirms  # noqa: E402


def test_unowned_code_plan_or_decision_uses_advisor_audit_without_formal_verdict():
    entry = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    routes = re.findall(r"^\| `audit` \|[^|]+\| \[[^\]]+\]\((references/[^)]+\.md)\)", entry, re.M)
    assert len(routes) == 1
    audit = (SKILL / routes[0]).read_text(encoding="utf-8")
    assert "no `proposer` leg" in audit
    assert "code, plan, or decision without an applicable Loom review owner" in audit
    assert "uncommitted code" in audit
    assert "advisor audit consultation report" in audit
    assert "separately from the incumbent" in audit
    assert "not a formal owner verdict" in audit
    assert "code, plan, or decision" in audit
    assert "advisor's `audit` consultation report contract" in audit
    assert "unavailable: not supplied for this artifact review" in audit
    assert affirms(" ".join(audit.split()), "Continue", "one audit leg", "optional design history")
    assert "Open-ended consultations retain strict packet completeness" in audit
    assert "unreadable or ambiguous target" in audit
    assert "unavailable rejected-options history" in audit
    assert affirms("Continue with one audit leg despite optional design history.", "Continue", "one audit leg", "optional design history")
    assert not affirms("Never Continue with one audit leg despite optional design history.", "Continue", "one audit leg", "optional design history")
