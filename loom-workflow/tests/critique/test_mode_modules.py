"""Actual critique procedure boundaries; shared selection policy is separate.

These modes share host description and selection policy. Removing one therefore
requires policy edits beyond deleting its file and route. The checks below prove
procedure independence and expose that limit, not arbitrary capability removal.
Tests are shared under loom-workflow/tests; no capability-owned test is bundled.
"""
from pathlib import Path
import re
import shutil

import pytest

PLUGIN = Path(__file__).resolve().parents[2]
SKILL = PLUGIN / "skills/critique"


def routes(skill):
    return dict(re.findall(r"^\| `(\w+)` \| \[[^\]]+\]\((references/[^)]+)\) \|$",
                           (skill / "SKILL.md").read_text(), re.M))


def validate_modules(skill):
    selected = routes(skill)
    assert selected
    entry = (skill / "SKILL.md").read_text()
    for mode in ("proposal", "complexity"):
        assert mode in selected or not policy_mentions(skill, mode), mode
    for path in selected.values():
        assert (skill / path).is_file(), path
    for mode, path in selected.items():
        procedure = skill / path
        text = procedure.read_text()
        assert f"## Mode: {mode}" in text
        for target in re.findall(r"\]\(([^)]+)\)", text):
            assert (procedure.parent / target).is_file(), target
        # Full mode rules belong here, never in entry policy or a sibling.
        others = [entry] + [(skill / p).read_text() for p in selected.values() if p != path]
        for paragraph in text.split("\n\n"):
            if paragraph.startswith(("#", "```")):
                continue
            rule = " ".join(paragraph.split())
            assert all(rule not in " ".join(other.split()) for other in others)


def policy_mentions(skill, mode):
    section = "frontmatter"
    found = set()
    for line in (skill / "SKILL.md").read_text().splitlines():
        if line.startswith("#"):
            section = line
        if re.search(r"`" + mode + r"`|mode: " + mode + r"\b|read and run " + mode + r"\b", line):
            found.add(section)
    return found


def retire_policy(skill, mode):
    """Clean shared policy in a retirement fixture, leaving the sibling intact."""
    entry = skill / "SKILL.md"
    text = entry.read_text()
    old_description = "Judge proposals (mode: proposal) or simplify a change (mode: complexity)."
    description = ("Simplify a change (mode: complexity)." if mode == "proposal"
                   else "Judge proposals (mode: proposal).")
    assert text.count(old_description) == 1
    text = text.replace(old_description, description)
    # Choosing rows and combined sequencing are public policy, not mode rules.
    text = "\n".join(line for line in text.split("\n") if f"| `{mode}` |" not in line)
    sequence = ("Three or more distinct proposals: run `proposal` first, then run `complexity`\n"
                "separately on each survivor. ")
    assert text.count(sequence) == 1
    text = text.replace(sequence, "")
    start = text.index("Before evaluating,")
    end = text.index("\n\n| Mode |", start)
    text = text[:start] + "Before evaluating, read the full procedure for the selected mode below." + text[end:]
    entry.write_text(text)


def copy_skill(tmp_path):
    copied = tmp_path / "critique"
    shutil.copytree(SKILL, copied)
    validate_modules(SKILL)
    validate_modules(copied)
    return copied


def route_line(skill, mode):
    lines = (skill / "SKILL.md").read_text().splitlines(keepends=True)
    matched = [line for line in lines if line.startswith(f"| `{mode}` |")]
    assert len(matched) == 1
    return matched[0]


def test_change_actual_procedure_keeps_sibling_independent(tmp_path):
    copied = copy_skill(tmp_path)
    proposal = copied / routes(copied)["proposal"]
    sibling = copied / routes(copied)["complexity"]
    sibling_before = sibling.read_bytes()
    original = proposal.read_text()
    anchor = "Do not call every item a good idea or hide unneeded work behind priorities."
    assert original.count(anchor) == 1
    proposal.write_text(original.replace(anchor, anchor + " Keep the decision explicit."))
    assert proposal.read_text() != original
    validate_modules(copied)
    assert sibling.read_bytes() == sibling_before
    leaked_rule = proposal.read_text().split("\n\n")[1]
    sibling.write_text(sibling.read_text() + "\n\n" + leaked_rule)
    assert sibling.read_bytes() != sibling_before
    with pytest.raises(AssertionError):
        validate_modules(copied)


def test_add_actual_procedure_requires_file_and_route(tmp_path):
    copied = copy_skill(tmp_path)
    entry = copied / "SKILL.md"
    row = route_line(copied, "complexity")
    procedure = copied / routes(copied)["complexity"]
    content = procedure.read_bytes()
    sibling = (copied / routes(copied)["proposal"]).read_bytes()
    entry.write_text(entry.read_text().replace(row, ""))
    procedure.unlink()
    with pytest.raises(AssertionError):
        validate_modules(copied)
    # Shared selector already names complexity: adding a new mode would also
    # require selection/host-description policy, outside procedure independence.
    assert policy_mentions(copied, "complexity") == {
        "frontmatter", "## Choosing the mode", "## Mode procedures"}
    entry.write_text(entry.read_text() + row)
    assert not procedure.exists()
    with pytest.raises(AssertionError):
        validate_modules(copied)
    procedure.write_bytes(content)
    validate_modules(copied)
    assert (copied / routes(copied)["proposal"]).read_bytes() == sibling


@pytest.mark.parametrize("mode", ["proposal", "complexity"])
def test_remove_actual_procedure_exposes_shared_policy_dependency(tmp_path, mode):
    copied = copy_skill(tmp_path)
    entry = copied / "SKILL.md"
    row = route_line(copied, mode)
    procedure = copied / routes(copied)[mode]
    procedure.unlink()
    assert not procedure.exists()
    with pytest.raises(AssertionError):
        validate_modules(copied)
    entry.write_text(entry.read_text().replace(row, ""))
    with pytest.raises(AssertionError):
        validate_modules(copied)
    assert mode not in routes(copied)
    expected_policy = {"frontmatter", "## Choosing the mode", "## Mode procedures"}
    assert policy_mentions(copied, mode) == expected_policy
    survivor = next(iter(routes(copied).values()))
    sibling_before = (copied / survivor).read_bytes()
    retire_policy(copied, mode)
    assert not policy_mentions(copied, mode)
    validate_modules(copied)
    assert (copied / survivor).read_bytes() == sibling_before
    # Actual tests live outside the skill and cover both modes; they survive
    # single-mode removal and would need their shared assertions updated.
    assert (PLUGIN / "tests/scripts/test_critique_compaction.py").is_file()
    assert (PLUGIN / "tests/critique/test_mode_modules.py").is_file()
    assert not (copied / "tests").exists()


def test_locate_actual_rule_rejects_entry_leak(tmp_path):
    copied = copy_skill(tmp_path)
    entry = copied / "SKILL.md"
    original = entry.read_text()
    rule = (copied / routes(copied)["complexity"]).read_text().split("\n\n")[1]
    assert rule not in original
    entry.write_text(original + "\n\n" + rule)
    assert entry.read_text() != original
    with pytest.raises(AssertionError):
        validate_modules(copied)
