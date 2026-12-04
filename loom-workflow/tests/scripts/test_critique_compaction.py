# concern: Extraction must not omit mode rules or break standalone procedure routes.
"""Public-entry routing and full baseline preservation for critique."""
from pathlib import Path
import re
import shutil

ROOT = Path(__file__).resolve().parents[3]
SKILL = ROOT / "loom-workflow/skills/critique"
BASE = ROOT / "docs/loom/2026-12-04-critique-mode-extraction/evidence/baseline-skill.md"


def routes(skill):
    return dict(re.findall(r"^\| `(\w+)` \| \[[^\]]+\]\((references/[^)]+)\) \|$",
                           (skill / "SKILL.md").read_text(), re.M))


def section(text, mode):
    return text.split("## Mode: " + mode + "\n", 1)[1].split("\n---\n", 1)[0].rstrip()


def test_mode_routing_is_declared_before_either_lens():
    text = (SKILL / "SKILL.md").read_text()
    assert "mode: proposal" in text and "mode: complexity" in text
    assert text.index("## Choosing the mode") < text.index("## Shared discipline")
    assert set(routes(SKILL)) == {"proposal", "complexity"}
    assert "## Mode:" not in text


def test_routing_boundaries_survive_the_merge():
    text = (SKILL / "SKILL.md").read_text()
    for gone in ("proposal-critique", "complexity-critique", "brief-before-asking"):
        assert gone not in text


def test_baseline_equivalence_and_missing_rule():
    baseline = BASE.read_text()
    entry = (SKILL / "SKILL.md").read_text()
    assert entry.startswith(baseline.split("\n---\n\n## Mode: proposal")[0])
    for mode, path in routes(SKILL).items():
        expected = section(baseline, mode).replace("(references/mindset-", "(mindset-")
        expected = expected.replace("List the four files under this skill's `references/` directory.",
                                    "List the four `mindset-*.md` files under this skill's `references/` directory.")
        actual = section((SKILL / path).read_text(), mode)
        assert actual == expected
        lines = actual.splitlines()
        removed = next(i for i, line in enumerate(lines) if "Do not" in line)
        assert "\n".join(lines[:removed] + lines[removed + 1:]) != expected


def test_isolated_package_and_dangling_route(tmp_path):
    copied = tmp_path / "critique"
    shutil.copytree(SKILL, copied)
    selected = routes(copied)
    for path in selected.values():
        procedure = copied / path
        assert procedure.is_file()
        for target in re.findall(r"\]\(([^)]+)\)", procedure.read_text()):
            assert (procedure.parent / target).is_file(), target
    assert len(list((copied / "references").glob("mindset-*.md"))) == 4
    (copied / selected["proposal"]).unlink()
    assert not (copied / selected["proposal"]).exists()


def test_accounted_loads_relocation_is_not_total_saving():
    baseline = BASE.read_text()
    entry = (SKILL / "SKILL.md").read_text()
    words = lambda text: len(text.split())
    assert words(entry) < words(baseline)
    mode_words = sum(words((SKILL / p).read_text()) for p in routes(SKILL).values())
    assert words(entry) + mode_words >= words(baseline)
    for path in routes(SKILL).values():
        assert words(entry) + words((SKILL / path).read_text()) < words(entry) + mode_words
