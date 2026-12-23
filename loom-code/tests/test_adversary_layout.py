"""Each artifact kind owns its attack recipe file beside the shared protocol.

Acceptance 1, 2 and 8 of `docs/loom/intent/2026-09-18-modular-adversary-recipes.md`.

Two standing structural rules, checked against the working tree:

1. every recipe file sits beside the protocol in the same skill reference
   folder, the folder stays flat, and the protocol keeps no recipe body;
2. a rule that belongs to one kind of artifact lives in that kind's file and in
   neither the protocol nor another kind's file.

Which recipe files exist is read from the routing table in the protocol, which
is the one place a kind is given a recipe or has it taken away.
"""
from __future__ import annotations

import re
from pathlib import Path

from test_adversary_routing import recipe_kind, routed_recipe_files


ROOT = Path(__file__).resolve().parents[2]
REFERENCES = ROOT / "loom-code/skills/build/references"
PROTOCOL = REFERENCES / "adversarial.md"
# Which recipe files exist is read from the routing table, never hand-listed:
# the table is the one place a kind is given a recipe or has it taken away, so
# a list here would be a second place to maintain and, after a removal, a path
# that is no longer there.
RECIPES = {recipe_kind(p.name): p for p in routed_recipe_files()}

# The H2 the split moves into each recipe file, exactly as the pre-split
# document spells it.
KIND_HEADINGS = {"code": "Code", "spec": "Spec", "skill-gate": "Skill and gate"}

# Rule text that belongs to exactly one kind of artifact. Each fragment is
# quoted from the pre-split document and occurs in one section of it only,
# so finding it anywhere but that kind's file is a split that leaked.
KIND_MARKERS = {
    # How many cases a change needs left this list when it left the code
    # recipe: the floor and the ceiling are stated once, in the protocol, for
    # every artifact type, so finding them there is the rule rather than a
    # leak. `test_adversary_protocol.py` is where they are pinned now.
    "code": (
        "a surviving mutant is a test that asserts nothing",
        "path traversal",
        "Prefer cases that live as real tests afterwards.",
    ),
    "spec": (
        "Red-team it",
        "name a behaviour the requirement permits",
        "the migration from what exists today",
    ),
    "skill-gate": (
        "Read the instruction as an agent under time pressure",
        "Attempt the prose temptations verbatim",
        "the same input one character different",
    ),
}


def _flat(text: str) -> str:
    return " ".join(text.split())


def _sections(text: str) -> dict[str, str]:
    """Map each `## ` heading to its flattened body, heading line excluded."""
    sections: dict[str, str] = {}
    heading: str | None = None
    body: list[str] = []
    for line in text.splitlines():
        if line.startswith("## "):
            if heading is not None:
                sections[heading] = _flat(" ".join(body))
            heading, body = line[3:].strip(), []
        elif heading is not None:
            body.append(line)
    if heading is not None:
        sections[heading] = _flat(" ".join(body))
    return sections


def _markers_found(text: str, markers: tuple[str, ...]) -> list[str]:
    """Which of `markers` the text states. Whitespace is flattened first, so
    prose may rewrap freely; the fragments themselves are matched literally."""
    flat = _flat(text)
    return [m for m in markers if m in flat]


# --- helper self-tests -----------------------------------------------------

_SYNTHETIC = (
    "# Title\n\nOpening line.\n\n## Code\n\nWrite **at least three** cases.\n\n"
    "## Recording\n\nRecord every attempt.\n"
)


def test_section_helper_synthetic() -> None:
    assert _sections(_SYNTHETIC) == {
        "Code": "Write **at least three** cases.",
        "Recording": "Record every attempt.",
    }
    assert _sections("# Title\n\nNo headings here.\n") == {}


def test_marker_helper_synthetic() -> None:
    """A recipe body left behind is detected; the shared protocol is not."""
    leaked = "## Code\n\nFeed it a path traversal; a surviving mutant is a test that asserts nothing.\n"
    assert _markers_found(leaked, KIND_MARKERS["code"]) == [
        "a surviving mutant is a test that asserts nothing", "path traversal",
    ]
    protocol_only = "## Reuse first, update with evidence\n\nReuse a program that covers a case.\n"
    assert _markers_found(protocol_only, KIND_MARKERS["code"]) == []
    assert _markers_found(protocol_only, KIND_MARKERS["spec"]) == []
    assert _markers_found(protocol_only, KIND_MARKERS["skill-gate"]) == []


# --- A1: each recipe file sits beside the protocol, and the folder is flat ---

def test_recipe_files_sit_beside_the_protocol() -> None:
    assert PROTOCOL.is_file(), PROTOCOL
    for kind, path in RECIPES.items():
        assert path.is_file(), (kind, path)
        assert path.parent == PROTOCOL.parent, (kind, path)
    assert PROTOCOL.parent.parent.name == "build", PROTOCOL
    assert [p.name for p in REFERENCES.iterdir() if p.is_dir()] == [], (
        "the repository forbids a subfolder inside a skill subfolder"
    )


def test_protocol_keeps_no_recipe_body() -> None:
    """The protocol carries no kind's section.

    That no kind's *rules* are in it either is one assertion below, made for
    the protocol and for every sibling recipe at once; repeating the protocol
    half here would be a second place to keep right.
    """
    headings = _sections(PROTOCOL.read_text(encoding="utf-8"))
    for kind, heading in KIND_HEADINGS.items():
        assert heading not in headings, (kind, heading)


# --- A2: a kind's rule lives in that kind's file and nowhere else -----------

def test_each_kind_section_lives_in_its_own_file() -> None:
    """Standing: the kind's section is in the kind's file, in the tree.

    Only the kinds this module names a heading for: a recipe added later
    states its own shape in its own test file, and one taken away is not in
    the routing table any more, so it is not among the files read here.
    """
    kinds = [kind for kind in RECIPES if kind in KIND_HEADINGS]
    assert kinds, sorted(RECIPES)
    for kind in kinds:
        text = RECIPES[kind].read_text(encoding="utf-8")
        assert KIND_HEADINGS[kind] in _sections(text), kind


def test_no_kind_rule_appears_outside_its_own_file() -> None:
    files = {"protocol": PROTOCOL, **RECIPES}
    for kind, markers in KIND_MARKERS.items():
        for name, path in files.items():
            if name == kind:
                continue
            found = _markers_found(path.read_text(encoding="utf-8"), markers)
            assert found == [], (kind, name, found)
