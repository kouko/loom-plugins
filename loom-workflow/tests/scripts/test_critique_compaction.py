# concern: Extraction must not omit mode rules or break standalone procedure routes.
"""Public-entry routing, key rules and package links for critique."""
from pathlib import Path
import re
import shutil

import pytest

SKILL = Path(__file__).resolve().parents[2] / "skills/critique"
STEPS = ["apply", "count", "smallest", "deleted", "total", "reasons", "verdict", "response"]
VERDICTS = ["PROCEED", "PROCEED-WITH-CAVEAT", "RESHAPE", "REJECT"]
GATE = ["ENUMERATE-OR-DECOMPOSE", "GROUND", "ESSENTIAL?", "TRIAGE", "PRESENT"]
# Matched with whitespace normalised; each starts at a sentence, bullet or clause boundary.
KEY_RULES = {
    "entry": [
        r"1\. `proposal`, then `complexity`: three or more[^.]*both views[^.]*whether to do one change"
        r" at all and giving an unproven reason that would flip[^.]*\. A missing measurement[^.]*\."
        r" 2\. `complexity`: any other single change, whatever[^.]*\. 3\. `proposal`: any other list,",
        r"\. Each gets one combined conclusion in the four `complexity` verdict words;",
        r"\. Other list items keep their `proposal` result \(DROP, or DEFER with its re-trigger\)"
        r" and get no `complexity` verdict\."],
    "proposal": [
        r"\| \*\*GROUNDED\*\* \| KEEP \| DEFER \| \| \*\*HEURISTIC-OK\*\* \| KEEP-WITH-CAVEAT \| DEFER \|"
        r" \| \*\*SPECULATIVE\*\* \| KEEP-WITH-CAVEAT \| DROP \|",
        r"\. If none exists, \*\*fall through DEFER to DROP\*\*\."],
    "complexity": [
        r"- \*\*Code\*\*: lines, functions, files\. - \*\*Guidance or process\*\*[^:]*: rules, steps, files\.",
        r"\. Apply the principles that fit; open a full file only when its short form does not settle"
        r" the case\.",
        r" - Deletion must be real and in the proposal, not promised",
        r"\. Growth is RESHAPE or REJECT, or PROCEED-WITH-CAVEAT only when explicitly justified; never a"
        r" silent PROCEED\.",
        r"- \*\*RESHAPE\*\*: the goal is valid but the proposed form is not;",
        r"- \*\*REJECT\*\*: the addition lacks sufficient end-state justification to pursue now;"],
}
ENTRY, PROPOSAL, COMPLEXITY = "SKILL.md", "references/proposal.md", "references/complexity.md"
MUTATIONS = [
    (ENTRY, "Run only the mode", "Never do this: Run only the mode"),
    (ENTRY, "2. `complexity`: any other single change", "2. `proposal`: any other single change"),
    (ENTRY, "3. `proposal`: any other list, plan, or P0/P1/P2 backlog.", ""),
    (ENTRY, "Each gets one", "Only a single change gets one"),
    (ENTRY, "Other list items keep", "Other list items lose"),
    (PROPOSAL, "4. **TRIAGE.**", "4. **PRESENT.**"),
    (PROPOSAL, "| **GROUNDED** | KEEP | DEFER |\n", ""),
    (PROPOSAL, "| **HEURISTIC-OK** | KEEP-WITH-CAVEAT |", "| **HEURISTIC-OK** | KEEP |"),
    (PROPOSAL, "| **SPECULATIVE** | KEEP-WITH-CAVEAT | DROP |\n", ""),
    (PROPOSAL, "fall through DEFER to DROP", "keep DEFER"),
    (COMPLEXITY, "### 6. Reasons", ""),
    (COMPLEXITY, "- **Guidance or process**", "- **Guidance**"),
    (COMPLEXITY, "open a full file only when", "open a full file even when"),
    (COMPLEXITY, "(mindset-expensive-to-add-later.md)", ""),
    (COMPLEXITY, "- Deletion must be real", "- Deletion need not be real"),
    (COMPLEXITY, "Growth is RESHAPE or REJECT", "Growth is PROCEED"),
    (COMPLEXITY, "the goal is valid but", "the goal is not valid and"),
    (COMPLEXITY, "the addition lacks sufficient", "the addition has sufficient"),
]


def routes(skill):
    return dict(re.findall(r"^\| `(\w+)` \| \[[^\]]+\]\((references/[^)]+)\) \|$",
                           (skill / "SKILL.md").read_text(), re.M))


def validate_rules(skill):
    raw = {"entry": (skill / "SKILL.md").read_text(),
           **{mode: (skill / path).read_text() for mode, path in routes(skill).items()}}
    text = raw["complexity"]
    headings = re.findall(r"^### (\d)\. (.+)$", text, re.M)
    assert [int(number) for number, _ in headings] == list(range(1, 9))
    assert all(word in title.lower() for word, (_, title) in zip(STEPS, headings))
    assert re.findall(r"^- \*\*([A-Z-]+)\*\*: ", text, re.M) == VERDICTS
    assert len(set(re.findall(r"^- \[[^\]]+\]\((mindset-[^)]+)\)", text, re.M))) == 4
    assert re.findall(r"^\d\. \*\*([A-Z?-]+)\.?\*\*", raw["proposal"], re.M) == GATE
    assert re.search(r"^Run only the mode the caller names\.", raw["entry"], re.M)
    for source, rules in KEY_RULES.items():
        normalised = " ".join(raw[source].split())
        assert not [rule for rule in rules if not re.search(rule, normalised)]


def validate_package(skill):
    assert set(routes(skill)) == {"proposal", "complexity"}
    for path in routes(skill).values():
        procedure = skill / path
        assert procedure.is_file()
        for target in re.findall(r"\]\(([^)]+)\)", procedure.read_text()):
            assert (procedure.parent / target).is_file(), target
    assert len(list((skill / "references").glob("mindset-*.md"))) == 4


def test_mode_routing_is_declared_before_either_lens():
    text = (SKILL / "SKILL.md").read_text()
    description = text.split("---", 2)[1]
    assert "proposal" in description and "complexity" in description
    assert text.index("## Choosing the mode") < text.index("## Shared discipline")
    assert text.index("## Shared discipline") < text.index("## Mode procedures")
    assert "## Mode:" not in text


def test_key_rules_and_missing_rule(tmp_path):
    validate_rules(SKILL)
    copied = tmp_path / "critique"
    shutil.copytree(SKILL, copied)
    for path, old, new in MUTATIONS:
        original = (copied / path).read_text()
        assert original.count(old) == 1, old
        (copied / path).write_text(original.replace(old, new))
        with pytest.raises(AssertionError):
            validate_rules(copied)
        (copied / path).write_text(original)


def test_isolated_package_and_dangling_route(tmp_path):
    copied = tmp_path / "critique"
    shutil.copytree(SKILL, copied)
    validate_package(copied)
    (copied / routes(copied)["proposal"]).unlink()
    with pytest.raises(AssertionError):
        validate_package(copied)
