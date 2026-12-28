# concern: PR risk section misses a one-way door recorded as agent-decided after decision point one
"""Adversarial probe: the ship PR `## Risks and rollback` placeholder must send
the writer to agent-decided door answers too, not only user-decided lines.

write-plan records a one-way door that surfaces after decision point one as
`agent-decided` (task Risk lines, acceptance test report), never as a
user-decided line. A placeholder that cites only user-decided lines lets the
PR call such a change a two-way door.
"""
from __future__ import annotations

import re

from test_ship_station_text import SHIP, _procedure

AFFIRMATIVE = re.compile(r"\b(cit(e|es|ing)|nam(e|es|ing)|includ(e|es|ing)|stat(e|es|ing)|list(s|ing)?)\b", re.I)
NEGATION = re.compile(r"\b(not|never|no|without|except|exclud\w*|omit\w*|drop\w*|skip\w*|ignor\w*)\b|n't", re.I)


def _risk_placeholder(text: str) -> str:
    match = re.search(r"^## Risks and rollback\n(.*?)^## ", text, re.M | re.S)
    assert match, "Ship's PR guide has no `## Risks and rollback` block"
    return match.group(1)


def _affirms(block: str, literal: str) -> bool:
    for sentence in re.split(r"(?<=[.;])\s+", " ".join(block.split())):
        index = sentence.find(literal)
        if index < 0 or NEGATION.search(sentence):
            continue
        if AFFIRMATIVE.search(sentence[:index]):
            return True
    return False


def test_affirms_selftest_affirmative_example_accepted() -> None:
    """A sentence citing agent-decided door answers is accepted."""
    assert _affirms("<door, citing user-decided and agent-decided door lines>", "agent-decided")


def test_affirms_selftest_negated_example_rejected() -> None:
    """A sentence that cites agent-decided answers under a negation is rejected."""
    assert not _affirms("<door, citing user-decided lines, not agent-decided ones>", "agent-decided")
    assert not _affirms("<door, citing recorded lines, excluding agent-decided ones>", "agent-decided")


def test_ship_risk_placeholder_cites_agent_decided_doors() -> None:
    """The PR risk placeholder affirmatively cites agent-decided door answers
    and names the one-way-door classes that pick the one-way ones out."""
    block = _risk_placeholder(_procedure("draft"))
    assert _affirms(block, "agent-decided"), block
    assert _affirms(block, "one-way-door.md"), block
    assert "../" not in block


def _door_criteria(text: str) -> tuple[str, str]:
    """The definition sentence and the five-class section."""
    head, _, rest = text.partition("\n## The five classes\n")
    return next(s for s in head.splitlines() if s.startswith("A one-way door is")), rest.split("\n## ", 1)[0].strip()


def test_ship_bundles_current_risk_guidance():
    path = "references/one-way-door.md"
    assert f"]({path})" in SHIP.read_text(encoding="utf-8")
    ship, plan = (_door_criteria((SHIP.parents[1] / station / path).read_text(encoding="utf-8"))
                  for station in ("ship", "write-plan"))
    assert ship == plan
    assert re.findall(r"^- \*\*\((\w)\)", ship[1], re.M) == list("abcde")
