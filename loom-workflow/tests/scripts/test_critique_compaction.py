# concern: Extraction must not omit mode rules or break standalone procedure routes.
"""Public-entry routing, key rules and package links for critique."""
from pathlib import Path
import re
import shutil

import pytest

SKILL = Path(__file__).resolve().parents[2] / "skills/critique"
STEPS = ["apply", "count", "smallest", "deleted", "total", "reasons", "verdict", "response"]
VERDICTS = ["PROCEED", "PROCEED-WITH-CAVEAT", "RESHAPE", "REJECT"]


def routes(skill):
    return dict(re.findall(r"^\| `(\w+)` \| \[[^\]]+\]\((references/[^)]+)\) \|$",
                           (skill / "SKILL.md").read_text(), re.M))


def validate_rules(skill):
    entry = " ".join((skill / "SKILL.md").read_text().split())
    text = (skill / routes(skill)["complexity"]).read_text()
    headings = re.findall(r"^### (\d)\. (.+)$", text, re.M)
    assert [int(number) for number, _ in headings] == list(range(1, 9))
    assert all(word in title.lower() for word, (_, title) in zip(STEPS, headings))
    assert re.findall(r"^- \*\*([A-Z-]+)\*\*: ", text, re.M) == VERDICTS
    assert re.search(r"^- \*\*Code\*\*: lines, functions, files\.$", text, re.M)
    assert re.search(r"^- \*\*Guidance or process\*\*.*: rules, steps, files\.$", text, re.M)
    assert len(set(re.findall(r"^- \[[^\]]+\]\((mindset-[^)]+)\)", text, re.M))) == 4
    assert re.search(r"^Growth is RESHAPE or REJECT, or PROCEED-WITH-CAVEAT only when explicitly\s"
                     r"justified; never a silent PROCEED\.", text, re.M)
    assert "Run only the mode the caller names." in entry
    assert re.search(r"1\. `proposal`, then `complexity`: three or more[^.]*both views[^.]*whether to do"
                     r" one change at all and giving an unproven reason that would flip[^.]*\. A missing"
                     r" measurement[^.]*\. 2\. `complexity`: any other single change, whatever", entry)
    assert re.search(r"Other list items keep their `proposal` result \(DROP, or DEFER with its"
                     r" re-trigger\) and get no `complexity` verdict\.", entry)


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
    assert "mode: proposal" in text and "mode: complexity" in text
    assert text.index("## Choosing the mode") < text.index("## Shared discipline")
    assert text.index("## Shared discipline") < text.index("## Mode procedures")
    assert "## Mode:" not in text


def test_key_rules_and_missing_rule(tmp_path):
    validate_rules(SKILL)
    copied = tmp_path / "critique"
    shutil.copytree(SKILL, copied)
    for path, start in (("SKILL.md", "Run only the mode"), ("SKILL.md", "2. `complexity`: any"),
                        ("references/complexity.md", "- **RESHAPE**"),
                        ("references/complexity.md", "- **Guidance or process**"),
                        ("references/complexity.md", "### 6."),
                        ("references/complexity.md", "- [Expensive to add later]")):
        original = (copied / path).read_text()
        kept = [line for line in original.split("\n") if not line.startswith(start)]
        assert len(kept) == original.count("\n")
        (copied / path).write_text("\n".join(kept))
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
