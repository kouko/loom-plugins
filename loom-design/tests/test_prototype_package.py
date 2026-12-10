# concern: The independent prototype skill cannot be discovered or its required bundled references cannot be resolved.
"""Verify the standalone skill entry and its bundled references are portable."""

from pathlib import Path
import re

import yaml


PACKAGE = Path(__file__).resolve().parents[1] / "skills/prototype"


def test_prototype_is_discoverable_and_self_contained():
    entry = PACKAGE / "SKILL.md"
    assert entry.is_file()
    text = entry.read_text()
    metadata = yaml.safe_load(text.split("---", 2)[1])
    assert metadata["name"] == "prototype"
    assert 0 < len(metadata["description"]) <= 250
    references = set(re.findall(r"`(references/[^\s`]+)`", text))
    assert {"references/logic.md", "references/ui.md", "references/idea.md"} <= references
    for reference in references:
        target = (PACKAGE / reference).resolve()
        assert target.is_relative_to(PACKAGE.resolve())
        assert target.is_file(), reference


def test_idea_tryout_pins_verdict_time_box_and_authority_boundary():
    text = (PACKAGE / "references/idea.md").read_text()
    for obligation in (
        "holds", "unclear", "does not hold", "what was faked", "capture-intent",
        "about 15 minutes", "Stop at 30 minutes", "report what blocked",
        "does not confirm intent", "source is not carried into production",
    ):
        assert obligation in text, obligation
