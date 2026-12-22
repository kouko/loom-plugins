# concern: Preserve one canonical standards provider and public caller routing when assessment guidance changes.
from pathlib import Path


PLUGIN = Path(__file__).resolve().parents[1]
PROVIDER = PLUGIN / "skills" / "engineering-quality"
STANDARDS = (
    "engineering-baseline.md",
    "tests-standard.md",
    "code-design-standard.md",
    "docs-standard.md",
    "fixing-standard.md",
)


def test_canonical_references():
    entry = (PROVIDER / "SKILL.md").read_text()
    for name in STANDARDS:
        assert (PROVIDER / "references" / name).is_file(), name
        assert f"](references/{name})" in entry, name


def test_no_root_duplicate():
    for name in STANDARDS:
        assert not (PLUGIN / "references" / name).exists(), name


CALLERS = (
    "agents/implementer.md",
    "agents/reviewer.md",
    "agents/adversary.md",
    "skills/build/SKILL.md",
    "skills/build/references/fix.md",
    "skills/write-plan/SKILL.md",
    "skills/closing-review/references/lenses.md",
    "skills/build/references/adversarial.md",
)


def test_runtime_callers_use_public_provider():
    for name in CALLERS:
        assert "loom-code:engineering-quality" in (PLUGIN / name).read_text(), name


def test_runtime_contracts_do_not_reference_private_standards():
    for root in (PLUGIN / "agents", PLUGIN / "skills"):
        for path in root.rglob("*.md"):
            if PROVIDER in path.parents:
                continue
            content = path.read_text()
            for name in STANDARDS:
                assert f"references/{name}" not in content, (path, name)
