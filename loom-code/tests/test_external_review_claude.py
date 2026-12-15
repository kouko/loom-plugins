import re
from pathlib import Path

from prose_pin import affirms


def test_execute_section_relay_safe_claude_failure_and_recovery():
    root = Path(__file__).resolve().parents[1] / "skills" / "external-review"
    entry = (root / "SKILL.md").read_text()
    route = re.search(r"^\| Claude Code \| `claude` \| \[[^\]]+\]\((references/[^)]+\.md)\)",
                      entry, re.M)
    assert route, "Missing Claude Code procedure"
    section = " ".join((root / route[1]).read_text().lower().split())
    assert affirms(section, "relay", "reason", "next_action", "user")
    assert affirms(section, "run", "claude doctor", "locally", "unknown cause")
    assert affirms(section, "relay", "fixed", "diagnostic")
    assert affirms(section, "keep", "raw cli output", "user-facing report")
    assert "privately" in section
    assert affirms("relay the bounded reason and next_action to the user.",
                   "relay", "reason", "next_action", "user")
    assert not affirms("do not relay the bounded reason and next_action to the user.",
                       "relay", "reason", "next_action", "user")
