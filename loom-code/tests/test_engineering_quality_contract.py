from pathlib import Path


PLUGIN = Path(__file__).resolve().parents[1]
PROVIDER = PLUGIN / "skills" / "engineering-quality"
STANDARDS = (
    "engineering-baseline.md",
    "tests-standard.md",
    "code-design-standard.md",
    "docs-standard.md",
)


def test_four_canonical_references():
    entry = (PROVIDER / "SKILL.md").read_text()
    for name in STANDARDS:
        assert (PROVIDER / "references" / name).is_file(), name
        assert f"](references/{name})" in entry, name


def test_no_root_duplicate():
    for name in STANDARDS:
        assert not (PLUGIN / "references" / name).exists(), name
