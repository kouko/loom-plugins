from pathlib import Path
import re
import sys

SKILL = Path(__file__).resolve().parents[2] / "skills" / "loom-herdr"
sys.path.insert(0, str(SKILL.parents[2] / "loom-code/scripts"))
from prose_pin import affirms, flat_prose  # noqa: E402


def test_inspection_verifies_session_before_using_records():
    routes = re.findall(r"^\| Inspect a selected tab \| \[[^\]]+\]\((references/[^)]+\.md)\)",
                        (SKILL / "SKILL.md").read_text(), re.M)
    assert len(routes) == 1
    body = flat_prose(SKILL / routes[0])
    pin = ("Verify", "stored session id", "agent_session id", "before using messages")
    assert affirms(body, *pin)
    sample = "Verify the stored session id against the agent_session id before using messages."
    assert affirms(sample, *pin)
    assert not affirms("Never " + sample, *pin)
    assert "mktemp" not in body and "--history" not in body
