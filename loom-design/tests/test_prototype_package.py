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
    assert {"references/logic.md", "references/ui.md"} <= references
    for reference in references:
        target = (PACKAGE / reference).resolve()
        assert target.is_relative_to(PACKAGE.resolve())
        assert target.is_file(), reference
