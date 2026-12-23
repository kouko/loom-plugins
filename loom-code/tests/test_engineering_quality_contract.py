# concern: Preserve one canonical standards provider and public caller routing when assessment guidance changes.
from pathlib import Path

from prose_pin import pins_exact_sentence, rule_prose

PLUGIN = Path(__file__).resolve().parents[1]
PROVIDER = PLUGIN / "skills" / "engineering-quality"
STANDARDS = (
    "engineering-baseline.md",
    "tests-standard.md",
    "code-design-standard.md",
    "docs-standard.md",
    "fixing-standard.md",
    "backfill-rules.md",
    "existing-code-assessment.md",
)


def test_canonical_references():
    entry = (PROVIDER / "SKILL.md").read_text()
    for name in STANDARDS:
        assert (PROVIDER / "references" / name).is_file(), name
        assert f"](references/{name})" in entry, name


def test_references_are_read_by_need():
    entry, baseline = rule_prose(PROVIDER / "SKILL.md"), rule_prose(PROVIDER / "references/engineering-baseline.md")
    for text, sentence in (
        (entry, "`baseline` depends on `tests` and `code-design`, and on `docs` when the work writes docs, a "
                "SKILL.md, an agent contract, a reference or rule text;"),
        (entry, "If a required reference or requested topic is unavailable, report what is missing and that "
                "consultation is incomplete, and stop;"),
        (entry, "Keep the project read-only."),
        (baseline, "Advisory, not a gate: every `loom-code:implementer` works under it, and the reviewer judges the "
                   "work against it and each standard it names."),
        (baseline, "**Code without tests, or older than its tests.** Read [`backfill-rules.md`](backfill-rules.md) before "
                   "changing or judging such code, and before counting a compile or import failure as RED: it covers "
                   "Legacy backfill, Code-first backfill and what such a failure proves."),
    ):
        assert pins_exact_sentence(text, sentence), sentence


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
