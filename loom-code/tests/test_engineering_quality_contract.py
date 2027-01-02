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
    "skill-standard.md",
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


SKILL_FILES = "a file in a skill's folder that the agent is sent to read"


def _routes_skill_work(text: str, verb: str) -> bool:
    return affirms(text, verb, SKILL_FILES, "`skill`", "SKILL.md")


def test_skill_standard_is_read_for_skill_work_only():
    entry = rule_prose(PROVIDER / "SKILL.md")
    lenses = rule_prose(PLUGIN / "skills/closing-review/references/lenses.md")
    assert _routes_skill_work(entry, "depend on `skill` when the work writes, changes or judges")
    assert _routes_skill_work(rule_prose(PLUGIN / "agents/implementer.md"), "`skill` only when it writes or changes")
    assert _routes_skill_work(lenses, "consult the `skill` standard")
    assert affirms(lenses, "arrives under", "the `docs` lens", "reference file")
    for text, sentence in (
        (entry, "work on other docs does not read it."),
        (lenses, "When the delta changes no such file, do not load that standard."),
    ):
        assert pins_exact_sentence(text, sentence), sentence


def test_skill_routing_matcher_rejects_negated():
    text = f"Also consult the `skill` standard for a SKILL.md or {SKILL_FILES}."
    assert _routes_skill_work(text, "consult")
    assert not _routes_skill_work(text.replace("Also", "Do not"), "consult")


def _places_trial_results(text: str) -> bool:
    return any(affirms(text, verb, place, "results") for verb in ("ut ", "ecord", "rite ", "ave ", "tate ", "ommit ")
               for place in ("commit message", "evidence", "plan", "intent"))


def test_skill_standard_trial_results_name_a_place_the_review_reads():
    """Live trial: the writer ran the trials, reported them only in its reply, and the reviewer, who never
    receives that reply, returned the missing results as an important finding."""
    assert _places_trial_results("Put the results in the commit message.")
    assert not _places_trial_results("Do not put the results in the commit message.")
    assert not _places_trial_results("Compare the results with the text before the change, and report both.")
    assert _places_trial_results(rule_prose(PROVIDER / "references/skill-standard.md"))


def test_reviewer_reads_commit_messages_for_trial_results():
    assert pins_exact_sentence(
        rule_prose(PROVIDER / "references/skill-standard.md"),
        'The reviewer reads the full commit messages of the change before recording "neither" below.')


def _current_guidance() -> list[Path]:
    repo = PLUGIN.parent
    paths = [repo / name for name in ("README.md", "PRINCIPLES.md", "AGENTS.md", "docs/loom/README.md")]
    for plugin in ("loom-code", "loom-design", "loom-workflow"):
        paths += (repo / plugin).glob("README*.md")
        for folder in ("skills", "agents", "contract"):
            paths += (path for path in (repo / plugin / folder).rglob("*") if path.suffix in {".md", ".yaml"})
    return paths


def _agents_points_to_standard(text: str) -> bool:
    sentence = ("撰寫或修改任何 `SKILL.md` 或它的 reference 之前，先讀 "
                "`loom-code/skills/engineering-quality/references/skill-standard.md`，並照它寫。")
    return any(line.startswith(sentence) for line in text.splitlines())


def test_agents_points_to_skill_standard():
    agents = (PLUGIN.parent / "AGENTS.md").read_text(encoding="utf-8")
    assert _agents_points_to_standard(agents)
    assert not _agents_points_to_standard(agents.replace("之前，先讀", "之前，不要讀"))


def test_skill_standard_text_has_one_copy():
    standard = PROVIDER / "references/skill-standard.md"
    # Eight words or more: shorter passages, such as a good example, may recur as ordinary wording.
    passages = [part for part in re.split(r"[.:;]\s|`", " ".join(standard.read_text(encoding="utf-8").split()))
                if len(part.split()) >= 8]
    assert passages
    copies = [(str(path), part) for path in _current_guidance() if path != standard
              for text in [" ".join(path.read_text(encoding="utf-8").split())]
              for part in passages if part in text]
    assert copies == []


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
    assert affirms(acceptance, "Split", "across parallel testers in the same turn", "by default")
    assert affirms(acceptance, "One writer produces", "acceptance-test-report.md`", "acceptance-test-evidence.md`")
    assert affirms(acceptance, "copies", "every verdict and its evidence verbatim")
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
    for safeguard in (
        "You had no part in making the change.",
        "Never run the full package suite;",
        "**Report, never repair.**",
        "Reading the code, a skipped test or a test run still to come is not.",
        "If other testers share the work, write neither file:",
    ):
        assert safeguard in tester, safeguard
    assert affirms(tester, "names", "the exact HEAD you tested")
    assert affirms(tester, "Try it in", "a clean copy")
    shared = ("serve", "several rows", "judged against what that row expects")
    assert affirms(tester, *shared)
    assert not affirms(tester.replace("can serve", "cannot serve"), *shared)
    assert re.search(r"the first that applies: .*failed[^|]*\| `fails` .*has no evidence \| `not verified`.* \| `works` \|", tester)

    acceptance = rule_prose(PLUGIN / "skills" / "closing-review" / "references" / "acceptance.md")
    assert affirms(acceptance, "Give", "each row to exactly one tester")
    assert affirms(acceptance, "go to", "the same tester", "need the same operation")
    assert "A row nobody returned is `not verified`." in acceptance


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
    assert affirms(acceptance, "lists", "`finalize.acceptance` | Run acceptance testing.")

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
    offenders = [str(path.relative_to(repo)) for path in _current_guidance()
                 if AGENT_OMISSION.search(" ".join(path.read_text(encoding="utf-8").split()))]
    assert offenders == []
