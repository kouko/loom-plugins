from pathlib import Path

import re

from prose_pin import affirms
from test_ship_station_text import _ship_text


ROOT = Path(__file__).resolve().parents[2]
REVIEW = (ROOT / "loom-code/skills/closing-review/SKILL.md").read_text(encoding="utf-8")
SHIP = _ship_text()
MAINTAIN = (ROOT / "loom-code/skills/maintain/SKILL.md").read_text(encoding="utf-8")
BUILD = (ROOT / "loom-code/skills/build/SKILL.md").read_text(encoding="utf-8")
BUILD_GUIDES = ROOT / "loom-code/skills/build/references"
REVIEW_GUIDES = ROOT / "loom-code/skills/closing-review/references"
IMPLEMENTATION = (BUILD_GUIDES / "implementation.md").read_text(encoding="utf-8")
DISPATCH = (REVIEW_GUIDES / "reviewer-dispatch.md").read_text(encoding="utf-8")
CONVERGENCE = " ".join((REVIEW_GUIDES / "convergence.md").read_text(encoding="utf-8").split())
PRINCIPLES = (ROOT / "PRINCIPLES.md").read_text(encoding="utf-8")
SHIP_PROSE = " ".join(SHIP.split())
# write-plan's own intent confirmation (step 3) lives in this reference.
PLAN_CONFIRM = (
    ROOT / "loom-code/skills/write-plan/references/confirm-intent.md"
).read_text(encoding="utf-8")
PLAN_MESSAGE = (
    ROOT / "loom-code/skills/write-plan/references/confirmation-message.md"
).read_text(encoding="utf-8")
CONTRACT_MANIFEST = (ROOT / "loom-code/contract/manifest.yaml").read_text(encoding="utf-8")


def test_review_uses_one_computed_reviewer_floor_without_prose_allowlist() -> None:
    for text in (REVIEW, DISPATCH):
        review_prose = " ".join(text.split())
        assert "Every change: two fresh-context reviewers" not in review_prose
        assert "tests only" not in review_prose
        assert "docs only" not in review_prose


def _station_skill(entry: Path) -> str:
    summary = entry.parent / "references/station-summary.md"
    return entry.read_text(encoding="utf-8") + (
        summary.read_text(encoding="utf-8") if summary.is_file() else "")


def _design_skill(name: str) -> str:
    return _station_skill(ROOT / "loom-design/skills" / name / "SKILL.md")


CAPTURE = _design_skill("capture-intent")
PLAN = _station_skill(ROOT / "loom-code/skills/write-plan/SKILL.md")


# The station summary table lives in the three stations only; the three
# loom-design tools (product-principles, design-system, architecture) carry none.
TOOL_SKILLS = ("product-principles", "design-system", "architecture-design")


def test_station_summaries_do_not_duplicate_reviewer_counts() -> None:
    stations = [CAPTURE, PLAN, _design_skill("write-spec")]
    for station in stations:
        flat = " ".join(station.split())
        assert "one in the small lane, two or more in the full lane" not in flat
    for tool in TOOL_SKILLS:
        flat = " ".join(_design_skill(tool).split())
        assert "one in the small lane, two or more in the full lane" not in flat


def test_principles_require_the_mechanically_computed_reviewer_floor() -> None:
    principles = " ".join(PRINCIPLES.split())
    assert "zero reviewers" not in principles


def test_review_generates_attestation_without_ledger_ceremony() -> None:
    assert "review.json" not in REVIEW
    assert "review.json" not in (REVIEW_GUIDES / "finalization.md").read_text(encoding="utf-8")


def test_ci_failure_continues_without_new_recovery_machinery() -> None:
    assert "Use for CI failures" not in MAINTAIN
    for forbidden in ("recovery script", "failure classifier", "recovery state"):
        assert forbidden not in SHIP_PROSE


def test_ship_owns_one_self_contained_contextual_pr_body() -> None:
    for heading in (
        "## Context",
        "## Intended outcome",
        "## Scope",
        "## Decisions",
        "## Implementation",
        "## Behaviour change",
        "## Verification",
        "## Risks and rollback",
        "## Follow-ups",
    ):
        assert SHIP.count(heading) == 1


def test_current_surfaces_do_not_restore_legacy_publication_ledgers() -> None:
    assert "review.json" not in SHIP
    assert "probe ledger" not in SHIP


def test_host_specific_skill_guidance_uses_each_native_contract() -> None:
    assert "injected loom-code plugin root" not in PLAN


def test_build_has_no_evidence_accounting() -> None:
    assert "review.json" not in BUILD
    for guide in BUILD_GUIDES.glob("*.md"):
        assert "review.json" not in guide.read_text(encoding="utf-8"), guide


def test_build_and_plan_require_implementer_dispatch_without_requiring_parallelism() -> None:
    for station in (BUILD, IMPLEMENTATION, PLAN):
        assert "Parallel work is optional" not in station
    assert "Implementer dispatch is mandatory for every implementation task" not in PLAN
    for station in (BUILD, IMPLEMENTATION):
        assert "The main agent must not substitute itself as implementer" not in " ".join(station.split())


def test_shared_intent_contract_names_altitude_without_new_schema() -> None:
    assert "source-id" not in CONTRACT_MANIFEST
    assert "question-id" not in CONTRACT_MANIFEST


def test_code_only_confirmation_shows_full_flow_and_expected_files() -> None:
    """Without loom-design the message keeps the same flow and file rules."""
    prose = " ".join(PLAN_CONFIRM.split())
    message = " ".join(PLAN_MESSAGE.split())
    # The form is read right before composing, so its pointer sits in item 1.
    parts = ("**Earlier decisions.**", "**Expected file list.**", "make it per `confirmation-message.md`",
             "Proposed outcome holds",
             "(agent added - confirm)", "existing visualization skill", "Compose **one message**",
             "**The restatement.**", "Read `confirmation-message.md` now and copy its form",
             "**The engineering one-way doors", "**Expected files.**",
             "**The carried details", "**What the user is confirming.**")
    form = ("<what the user gets", "|**Today**|", "|**Goal**|", "|**Gap**|", "|**Cause**|", "|**Solution**|",
            "**Today: ", "**Goal: ", "**Gap: ", "For example", "**Cause: ", "**Solution: ",
            "complete logic from start to end", "|Not chosen|",
            "**Effects you did not mention**", "one-way doors", "**Expected files**",
            "<remaining items, in order>")
    # Agents copy the block and drop what is only said around it.
    block = message.split("```text", 1)[1].split("```", 1)[0]
    for text, wanted in ((prose, parts), (block, form)):
        places = [text.index(part) for part in wanted]
        assert places == sorted(places)
    assert "|**Today**|" not in prose, "the form has one home"
    flow = ("explain", "complete logic from start to end", "every branch with its condition")
    files = ("list", "files expected to be added, modified and deleted", "purpose")
    assert affirms(block, *flow) and affirms(message, *files)
    assert not affirms(block.replace("explain the complete", "do not explain the complete"), *flow)
    # An "omit Solution" way out beside the condition made agents drop the flow.
    assert affirms(block, "required", "decision, failure or loop", "user data", "first step")
    assert "omit Solution" not in block
    for replacement in ("Done when", "example"):
        assert replacement in next(s for s in block.split(". ") if "never replace" in s)
    assert affirms(message, "Before sending", "flow", "example")
    assert affirms(message, "Label", "estimate", "current state")
    assert affirms(prose, "Mark", "you added rather than the user", "user's language", "flowchart")
    assert "never present an inference as the user's words" in prose
    assert "needs no new confirmation unless the outcome for the user changes" in message
    assert affirms(prose, "Proposed outcome holds", "how the result behaves",
                   "every branch with its condition, result and reason", "Mermaid `flowchart`",
                   "expected file list", "author pass keeps all of these")
    assert "Behaviour beyond the Proposed outcome's flow defers to spec" in prose
    for removed in ("useful or requested flow", "loom-design", "confirmation-ready-template"):
        assert removed not in prose + message, removed


def test_intent_charter_allows_one_estimated_file_list() -> None:
    rows = [line for line in CONTRACT_MANIFEST.splitlines() if "task split" in line]
    assert len(rows) == 1 and "goes_to: plan" in rows[0]
    assert "per-task files" in rows[0]
    assert "one estimated file list for the whole change is allowed" in rows[0]


def test_build_obligations_yield_to_a_bound_selection() -> None:
    assert "For every behavior change:" not in BUILD
    assert "For every behavior change:" not in IMPLEMENTATION


def test_review_dispatches_nothing_for_skipped_steps() -> None:
    assert "## 3. Run blind and adversarial checks" not in REVIEW
    assert "## 3. Run blind and adversarial checks" not in (REVIEW_GUIDES / "acceptance.md").read_text()


def test_ship_explains_a_skipped_acceptance_test_in_plain_words() -> None:
    rule = ("write", "`acceptance-test` as `acceptance-test (independent acceptance testing)`",
            "`Skipped by instruction:`")
    sample = f"In the {rule[2]} line, {rule[0]} {rule[1]}."
    assert affirms(sample, *rule)
    assert not affirms(sample.replace("write", "never write"), *rule)
    assert affirms(SHIP_PROSE, *rule)


def test_ship_renders_selection_disclosure_and_skipped_intent_decision() -> None:
    assert "render_selection_disclosure" not in SHIP
    assert "In `<steps>`, write" not in SHIP_PROSE
    assert "lists the intent as skipped" not in SHIP_PROSE


def _station_summary_rows(station: str) -> tuple[list[str], list[str]]:
    rows = [line for line in station.splitlines() if line.startswith("| ")]
    build = [row for row in rows if row.startswith("| build |")]
    review = [row for row in rows if row.startswith("| closing-review |")]
    return build, review


def test_station_summary_has_one_build_and_one_review_row_in_stations_only() -> None:
    for tool in TOOL_SKILLS:
        assert _station_summary_rows(_design_skill(tool)) == ([], []), tool
    stations = [CAPTURE, PLAN, _design_skill("write-spec")]
    for station in stations:
        build, review = _station_summary_rows(station)
        assert len(build) == 1 and len(review) == 1


def test_build_runs_the_suite_through_the_checker_and_review_reruns_on_change() -> None:
    assert "package-tests <change-id>" in (BUILD_GUIDES / "integration.md").read_text(encoding="utf-8")
    assert "runs the package suite again when functional content" in (REVIEW_GUIDES / "finalization.md").read_text(encoding="utf-8")


INTEGRATION = " ".join((BUILD_GUIDES / "integration.md").read_text(encoding="utf-8").split())


def test_build_order_starts_the_suite_last_and_overlaps_only_acceptance() -> None:
    steps = ("sync-trunk`", "`loom-code:adversary`", "Fix its findings", "then run each committed adversarial program",
             "package-tests <change-id>", "call `loom-code:closing-review` while the suite runs", "When the suite ends")
    places = [INTEGRATION.index(step) for step in steps]
    assert places == sorted(places)
    assert "Meanwhile write nothing in the worktree, make no commit and keep HEAD" in INTEGRATION


def test_build_hands_nothing_to_review_before_the_suite_passes() -> None:
    verify = " ".join(BUILD.split("## 3. Verify integration", 1)[1].split())
    assert ("does not hand off content for review until every adversarial program, every kept case and "
            "the complete package suite have passed, unless the user skipped that check") in verify
    assert "Acceptance testing alone may start while that suite still runs" in verify
    assert "plain-words" not in verify


WRITE_SPEC = (ROOT / "loom-design/skills/write-spec/SKILL.md").read_text(encoding="utf-8")
ACCEPTANCE_TESTER = (ROOT / "loom-code/agents/acceptance-tester.md").read_text(encoding="utf-8")


def test_spec_review_names_the_spec_commits_parent_as_reviewed_sha() -> None:
    """A1 follow-up: cold reader found "the commit before the spec" ambiguous."""
    for station in (PLAN, WRITE_SPEC):
        prose = " ".join(station.split())
        assert "the commit before the spec" not in prose


def test_closing_review_scope_spec_rejected() -> None:
    """A1 negative: no station hands a pre-build spec to closing-review."""
    for station in (PLAN, WRITE_SPEC):
        flat = " ".join(station.split())
        assert "scope `spec`" not in flat
        assert "hand the spec to the **closing-review** station" not in flat
        assert "hand it to **`loom-code:closing-review`**" not in flat


def test_plan_questions_asked_claims_no_reader_or_design_record() -> None:
    for text in (PLAN, PLAN_CONFIRM):
        flat = " ".join(text.split())
        assert "questions[]" not in text
        assert "§11" not in text
        assert "review record" not in flat


def test_acceptance_tester_names_current_artifacts_and_package_suite_owners() -> None:
    flat = " ".join(ACCEPTANCE_TESTER.split())
    assert "review record" not in flat
    assert "package-tests probe" not in flat


ROUTER = (ROOT / "loom-code/skills/using-loom-code/SKILL.md").read_text(encoding="utf-8")
SKIP_STATIONS = {"build": BUILD, "closing-review": REVIEW, "ship": SHIP, "using-loom-code": ROUTER,
                 "write-plan": PLAN}
# Acceptance 3 of 2026-10-01-remove-expert-mode: no current surface offers
# expert-mode, a selection command or a typed skip code.
REMOVED_OFFERS = re.compile(r"expert[- ]mode|selection (show|record-failure|propose)"
                            r"|Skipped steps:|valid \(skipped|generated code", re.I)


def test_no_current_surface_offers_expert_mode() -> None:
    surfaces = [*(ROOT / "loom-code").glob("skills/**/*.md"),
                *(ROOT / "loom-design").glob("skills/**/*.md"),
                *(ROOT / "loom-code").glob("README*.md"), ROOT / "README.md"]
    hits = [str(p.relative_to(ROOT)) for p in surfaces
            if REMOVED_OFFERS.search(p.read_text(encoding="utf-8"))]
    assert hits == []


def test_each_station_keeps_the_plain_words_skip_rule() -> None:
    for name, text in SKIP_STATIONS.items():
        prose = " ".join(text.split())
        assert "skip a step only when the user tells you to in plain words" in prose, name


def test_review_floor_mismatch_surfaces_as_stale() -> None:
    for text in (REVIEW, DISPATCH):
        assert "publication validation recompute" not in " ".join(text.split())


def test_attestation_readers_name_the_pr_floor_check() -> None:
    assert 'readers: ["ship", "land", "the PR-floor check"]' in CONTRACT_MANIFEST
    assert '"the publication gate"' not in CONTRACT_MANIFEST


def test_readmes_name_the_hook_a_push_reminder() -> None:
    root = (ROOT / "README.md").read_text(encoding="utf-8")
    for name in ("loom-code/README.md", "loom-code/README.ja.md", "loom-code/README.zh-TW.md"):
        text = (ROOT / name).read_text(encoding="utf-8")
        assert "publication gate" not in text, name
        assert "publication reminder" not in text, name
    assert "push gate" not in root and "fast publication gate" not in root
    assert "publication reminder" not in root and "push reminder" in root


_NO_USER_MESSAGE_CLAUSE = (
    "even on a turn with no new user message, such as a background agent's "
    "completion or a resume after compaction."
)


def test_build_and_review_relay_results_in_the_users_language() -> None:
    build = (
        "Every message to the user, including a relayed implementer, adversary "
        "or reviewer result, is written in the user's conversation language, "
        + _NO_USER_MESSAGE_CLAUSE
    )
    review = (
        "Every message to the user, including a relayed reviewer or "
        "acceptance-tester result, is written in the user's conversation "
        "language, " + _NO_USER_MESSAGE_CLAUSE
    )
    assert build in " ".join(BUILD.split())
    assert review in " ".join(REVIEW.split())


def test_ship_language_sentence_covers_every_user_message() -> None:
    widened = (
        "Write the PR body and every message to the user, including the "
        "decision point ③ result and acceptance question, in the user's "
        "conversation language when the host can establish it from the "
        "confirmed intent or active conversation."
    )
    assert widened in SHIP_PROSE
    assert "Write the PR body in the user's conversation language" not in SHIP_PROSE


def test_english_artifact_sentences_unchanged() -> None:
    assert ("Internal plans, commits, and verification evidence are written "
            "in English.") in " ".join(BUILD.split())
    assert "Reviewer findings and generated evidence are written in English." in REVIEW
    assert ("Repository conventions still govern committed artifacts. Internal "
            "PR-opening reports remain English.") in SHIP_PROSE


def test_conforming_defect_verdict_completes_review_assignment() -> None:
    sentence = (
        "Treat a conforming `NEEDS_REVISION` as a successful review assignment "
        "that consumes the current review round."
    )
    assert affirms(sentence, "Treat", "successful review assignment", "current review round")
    assert not affirms(sentence.replace("Treat", "Do not treat"), "treat",
                       "successful review assignment", "current review round")
    assert affirms(CONVERGENCE, "Treat", "successful review assignment",
                   "conforming `NEEDS_REVISION`", "current review round")


def test_excluded_execution_preserves_failure_classification_and_retry_bound() -> None:
    flat = CONVERGENCE
    assert "An execution-boundary result remains excluded" in flat
    assert "does not automatically become `malformed-response`" in flat
    assert "That retry is not a review round" in flat
    assert "A second failed attempt before a conforming verdict ends the episode" in flat


def test_substantive_reconfirmation_assigns_continuation_to_main_agent() -> None:
    flat = " ".join(BUILD.split())
    sentence = "The main agent must record the substantive difference in retained spec, plan and evidence."
    assert affirms(sentence, "must record", "substantive difference", "spec, plan and evidence")
    assert not affirms(sentence.replace("must record", "must not record"), "record",
                       "substantive difference", "spec, plan and evidence")
    assert affirms(flat, "must record", "substantive difference", "affected obligations")
    assert affirms(flat, "must obtain", "renewed intent confirmation")
    assert affirms(flat, "must preserve", "applicable implementation")
    for station in (BUILD, CAPTURE, PLAN_CONFIRM):
        assert "review.bounded-episode" in station
    assert "Only a substantive requirements change with renewed intent confirmation" in CONVERGENCE


def test_reconfirmation_keeps_rounds_and_same_failed_task_counts() -> None:
    flat = CONVERGENCE
    sentence = "The main agent must retain the retry count for the same failed task."
    assert affirms(sentence, "must retain", "retry count", "same failed task")
    assert not affirms(sentence.replace("must retain", "must never retain"), "retain",
                       "retry count", "same failed task")
    assert affirms(flat, "must retain", "retry count", "same failed task")
    assert affirms(flat, "must record", "concrete changed obligation", "new task")
    assert affirms(flat, "must preserve", "existing review rounds", "Wording-only reconfirmation")
    for station in (CAPTURE, PLAN_CONFIRM):
        prose = " ".join(station.split())
        assert "byte-based confirmation" in prose
        assert "does not establish a substantive requirements change" in prose
    assert "Only a newly confirmed intent starts another episode" not in flat
