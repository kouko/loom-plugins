from pathlib import Path
import re


def _conversation():
    skill = Path(__file__).resolve().parents[2] / "skills" / "loom-herdr"
    routes = re.findall(r"^\| Lead a multi-turn conversation \| \[[^\]]+\]\((references/[^)]+\.md)\)",
                        (skill / "SKILL.md").read_text(), re.M)
    assert len(routes) == 1
    return (skill / routes[0]).read_text()


def test_full_reply_read_beyond_screen():
    body = _conversation()
    assert "mktemp -d" in body
    assert re.search(r"outside the repo", body)
    assert re.search(r"delete", body, re.I)
    assert re.search(r"delete the directory whenever the conversation ends", body)


def test_timeout_or_blocked_ends_with_report():
    body = _conversation()
    assert "--timeout 300000" in body
    assert re.search(r"timeout.*blocked.*report", body, re.S | re.I)
    assert re.search(r"never resend|no resend|do not resend", body, re.I)
    assert "$HERDR_PANE_ID" in body and "--current" in body
