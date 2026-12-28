# concern: Preserve one canonical standards provider and public caller routing when assessment guidance changes.
import re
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
    for sentence in (
        "Before dispatching a wave or batch, identify which tasks have genuinely independent file sets or "
        "independent read-only research scopes, and default to dispatching them in parallel in the same turn.",
        "Keep tasks with overlapping files, shared symbols, mirrored code/docs, or producer/consumer "
        "dependencies sequential.",
        "Parallel implementers sharing one worktree must not commit concurrently;",
        "use isolated worktrees or serialize commits via the orchestrator.",
    ):
        assert pins_exact_sentence(implementation, sentence), sentence

    acceptance = rule_prose(PLUGIN / "skills" / "closing-review" / "references" / "acceptance.md")
    for sentence in (
        "When multiple Acceptance lines are independent, default to splitting them across parallel fresh-context "
        "`acceptance-tester` subagents in the same turn, instructing each per-line tester to return its results or "
        "write to a distinct temporary file rather than writing directly to "
        "`docs/loom/<change-id>/acceptance-test-report.md` or "
        "`docs/loom/<change-id>/evidence/acceptance-test-evidence.md`.",
        "Only one final assembler—either a fresh-context tester or the orchestrator—writes those two canonical files;",
        "when the orchestrator assembles, it transcribes per-line verdicts and evidence verbatim without altering verdicts.",
    ):
        assert pins_exact_sentence(acceptance, sentence), sentence
    assert "Tried on ... at <sha>" in acceptance
    assert "never an agent that touched any part of the change" in acceptance

    reviewer_dispatch = rule_prose(
        PLUGIN / "skills" / "closing-review" / "references" / "reviewer-dispatch.md"
    )
    assert pins_exact_sentence(
        reviewer_dispatch,
        "Once `finalize-review --check` exits 0, dispatch all `data.reviewer_floor` distinct reviewers "
        "concurrently in the same turn, unless the host lacks concurrent execution support.",
    )


def test_acceptance_rows_reuse_covering_tests_and_shared_operations():
    tester = rule_prose(PLUGIN / "agents" / "acceptance-tester.md")
    coverage = "Before you try a row, read the tests that may cover it and compare them with every part the row names."
    once = "When several rows need the same operation, do it once per run."
    rules = (
        "As one tester of a split, your rows are the ones the station gave you, and you judge only your share of each: "
        "parts outside your share do not count as untried.",
        "never invent a stub and report success.",
        coverage,
        "A skipped test covers nothing: treat its part as uncovered.",
        "If any part of a row was neither tested nor tried, the row is `not verified` with the reason, never `works`, "
        "unless something failed;",
        "Evidence files you capture and the probe docstrings you read are in English, and each probe is named "
        "`test_<unit>_<state>_<expected>`.",
        "- All parts covered: run only those tests, and do not check the same thing again by hand or with a script.",
        "- Some parts covered: run the tests for those parts, and try only the uncovered parts as a user would.",
        "All pass is `works`, any failure is `fails`, none run is `not verified`.",
        "The row is `works` only when those tests pass and every uncovered part was tried and works;",
        "any test failure is still `fails`.",
        "- No part covered: try your whole share of the row as a user would.",
        once,
        "Judge its result separately for each row, against what that row expects.",
        "Each row still has its own report row, verdict and evidence section;",
    )
    for sentence in rules:
        assert pins_exact_sentence(tester, sentence), sentence
    negated = tester.replace("do it once per run", "do not do it once per run")
    assert negated != tester
    assert not pins_exact_sentence(negated, once)
    walk = tester.index("**Walk your rows in order**")
    assert all(tester.index(sentence) < walk for sentence in rules)

    acceptance = rule_prose(PLUGIN / "skills" / "closing-review" / "references" / "acceptance.md")
    owner = (
        "When rows split across testers need the same operation (a manual action or a test run), name one of those "
        "testers to do it and give it the text of every row that needs it;"
    )
    assert pins_exact_sentence(acceptance, owner)
    order = [acceptance.index(text) for text in (
        "Settle the split and the shared operations before you dispatch anyone.",
        "When multiple Acceptance lines are independent",
        owner,
        "Dispatch the `loom-code:acceptance-tester` agent",
        "Only one final assembler",
    )]
    assert order == sorted(order)
    for sentence in (
        "it then counts as assigned to each of those rows.",
        "for each of the others it returns a normal acceptance entry (verdict and evidence), judged only against "
        "what that row expects from the operation.",
        "The one exception, whoever assembles: a row with entries from more than one tester takes the lowest "
        "verdict (lowest first: `fails`, `not verified`, `partly`, `works`) and keeps the evidence of each.",
        "If a tester assigned to a row returns neither an entry for it nor word that nothing was left to judge, "
        "the row is `not verified`, unless another entry is `fails`.",
    ):
        assert pins_exact_sentence(acceptance, sentence), sentence


# An agent, not the checker or the user, deciding that acceptance testing is unneeded.
AGENT_OMISSION = re.compile(
    r"acceptance[^.|]{0,90}(?:settled|checked|is) mechanical|lines settled mechanically"
    r"|acceptance test(?:ing| report) (?:as|when) needed|mechanical verification requires no"
    r"|無法機械判定|機械的に判定|視需要先做 acceptance|必要に応じて acceptance"
    # A condition attached to the testing itself, before or after it.
    r"|\bonly (?:when|if|where|for)\b[^.;|]{0,60}acceptance testing"
    r"|\b(?:when|if|where)\b[^.;|,]{0,60}, (?:run |dispatch )?(?:independent )?acceptance testing"
    r"|acceptance testing,? (?:only )?(?:when|if|where)\b", re.I)


def test_only_the_user_or_the_checker_exempts_acceptance_testing():
    repo = PLUGIN.parent
    acceptance = rule_prose(PLUGIN / "skills/closing-review/references/acceptance.md")
    assert pins_exact_sentence(
        acceptance, "Run acceptance testing on every change, with two exceptions: the user's recorded skip and the "
                    "checker's narrow-change rule.")
    assert affirms(acceptance, "It lists", "`finalize.acceptance`: run acceptance testing.")

    for omission in (
        "Test only when an Acceptance line cannot be settled mechanically.",
        "review and, only when behavior changes, independent acceptance testing;",
        "When behavior changes, run acceptance testing.",
        "Run acceptance testing if behavior changes.",
    ):
        assert AGENT_OMISSION.search(omission), omission
    permitted = ("fresh-context review and, unless the user skipped it or the checker exempts the change, "
                 "independent acceptance testing;")
    assert permitted in rule_prose(PLUGIN / "skills/closing-review/references/lenses.md")
    assert not AGENT_OMISSION.search(permitted)
    surfaces = [repo / name for name in ("README.md", "PRINCIPLES.md", "AGENTS.md", "docs/loom/README.md")]
    for plugin in ("loom-code", "loom-design", "loom-workflow"):
        surfaces += (repo / plugin).glob("README*.md")
        for folder in ("skills", "agents", "contract"):
            surfaces += (path for path in (repo / plugin / folder).rglob("*") if path.suffix in {".md", ".yaml"})
    offenders = [str(path.relative_to(repo)) for path in surfaces
                 if AGENT_OMISSION.search(" ".join(path.read_text(encoding="utf-8").split()))]
    assert offenders == []
