"""capture-intent places each rule at the moment the agent must apply it.

Short anchors only: the wording itself is pinned or reviewed elsewhere.
"""

from __future__ import annotations

import re
from pathlib import Path

SKILL = Path(__file__).resolve().parents[2] / "skills/capture-intent/SKILL.md"


def _step(number: int) -> str:
    text = SKILL.read_text(encoding="utf-8")
    m = re.search(rf"^## Step {number} — .*?(?=^## |\Z)", text, re.M | re.S)
    assert m, f"Step {number} missing"
    return " ".join(m.group(0).split())


def test_rules_sit_where_the_agent_applies_them() -> None:
    """A1: both lists are kept from the interview on, and only stated there.
    A2: Step 4 runs complexity check, draft check, message, then the answer;
    the fork rule follows everything that can raise a fork."""
    interview, confirm = _step(1), _step(4)
    for anchor in ("**Every question you asked**", "**Carried details**:"):
        assert anchor in interview, anchor
        assert anchor not in confirm, anchor

    order = (
        "`loom-workflow:critique`",
        "altitude pass",
        "Compose **one message**",
        "**The restatement.**",
        "A fork with materially different outcomes",
        "without the restatement being answered",
    )
    for anchor in order:
        assert confirm.count(anchor) == 1, anchor
    positions = [confirm.index(anchor) for anchor in order]
    assert positions == sorted(positions), dict(zip(order, positions))
