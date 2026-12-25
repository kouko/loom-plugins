# concern: Preserve one canonical standards provider and public caller routing when assessment guidance changes.
from pathlib import Path

from prose_pin import affirms, pins_exact_sentence, rule_prose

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


def test_external_review_without_choice_sends_nothing():
    external = rule_prose(PLUGIN / "skills" / "external-review" / "SKILL.md")
    for sentence in (
        "Without a choice, send nothing and run no model discovery;",
        "a suggestion alone is not a choice.",
    ):
        assert pins_exact_sentence(external, sentence), sentence


def test_fixing_standard_always_ask_excludes_subscription():
    fixing = rule_prose(PROVIDER / "references" / "fixing-standard.md")
    assert affirms(
        fixing,
        "Always ask before",
        "spending money (outside an existing flat-rate subscription),",
        "irreversible actions on their data,",
        "changing Requirements or other behaviour they see,",
        "leaving their reported bug,",
        "or rolling back.",
    )


def test_fix_guide_requires_fix_level_record():
    fix = rule_prose(PLUGIN / "skills" / "build" / "references" / "fix.md")
    assert affirms(
        fix,
        "it and the fix's commit message state",
        "fix level",
        "1 Requirements",
        "2 High-level design",
        "3 Detailed design and construction",
        "fixing-standard.md",
    )


def test_parallel_dispatch_defaults_and_boundaries():
    implementation = rule_prose(PLUGIN / "skills" / "build" / "references" / "implementation.md")
    assert affirms(
        implementation,
        "default to dispatching",
        "in parallel in the same turn",
        "independent file sets",
        "independent read-only research scopes",
    )
    assert affirms(
        implementation,
        "Keep tasks with",
        "sequential",
        "overlapping files",
        "shared symbols",
        "producer/consumer dependencies",
    )

    acceptance = rule_prose(PLUGIN / "skills" / "closing-review" / "references" / "acceptance.md")
    assert affirms(
        acceptance,
        "default to splitting",
        "parallel fresh-context `acceptance-tester` subagents",
        "independent",
        "single canonical report and evidence file",
        "final fresh-context tester or the orchestrator",
    )
    assert "Tried on ... at <sha>" in acceptance
    assert "never an agent that touched any part of the change" in acceptance

    reviewer_dispatch = rule_prose(
        PLUGIN / "skills" / "closing-review" / "references" / "reviewer-dispatch.md"
    )
    assert affirms(
        reviewer_dispatch,
        "dispatch all `data.reviewer_floor` distinct reviewers",
        "in parallel in the same turn",
        "`finalize-review --check` exits 0",
        "unless the host lacks concurrent execution support",
    )
