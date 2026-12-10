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
    assert {"references/logic.md", "references/ui.md", "references/concept.md"} <= references
    for reference in references:
        target = (PACKAGE / reference).resolve()
        assert target.is_relative_to(PACKAGE.resolve())
        assert target.is_file(), reference


def test_concept_prototype_pins_verdict_time_box_and_authority_boundary():
    text = (PACKAGE / "references/concept.md").read_text()
    assert re.search(r"Verdict:.*holds.*unclear.*does not hold", text)
    assert re.search(r"\b15 minutes\b", text) and re.search(r"\b30 minutes\b", text)
    assert "capture-intent" in text and "faked" in text
    assert re.search(r"[Ss]ource is not carried into production", text)


def test_concept_prototype_tracks_its_own_elapsed_time():
    """A3 positive and boundary: start time recorded, checked, stop unprompted."""
    text = " ".join((PACKAGE / "references/concept.md").read_text().split())
    assert re.search(r"[Rr]ecord the start time", text) and "`date`" in text
    assert re.search(r"check elapsed time before each substantial step", text)
    assert re.search(r"without waiting to be told", text)
