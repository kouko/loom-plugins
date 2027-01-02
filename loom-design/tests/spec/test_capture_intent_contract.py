# concern: capture-intent's complexity check drifts out of Step 4, loses a pinned sentence (one stop, trigger, exemption, absent-plugin skip), swaps critique's mode or reaches into loom-workflow's files
# concern: a referenced intake template is missing from the distributed skill
# concern: an engineering run is sent to product-only questions, or a skipped branch reference lets an agent commit, switch or discard on a foreign branch
"""capture-intent station contract (plan W2-01).

The station is loom-design's entry point. These tests check its structure:
frontmatter, word caps, gate markers and their registration, resolving
paths, absent deleted vocabulary, and the
two cross-plugin invariants: each station's `## Station summary` section
leads to an identical summary file (a reader who lands on any
station sees the same whole-flow table), and the plugin declares the
contract version it needs. The station's rule wording is review-only.

Reading loom-code's file from a loom-design TEST is deliberate: the ban on
cross-plugin references is a RUNTIME portability rule for prose contracts
(a dispatched agent only has the repo it stands in). A test runs in this
repository, where both plugins are checked out side by side.
"""

from __future__ import annotations

import contextlib
import json
import re
import sys
import shutil
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO / "loom-code/scripts"))

from prose_pin import affirms, has_negation, split_sentences  # noqa: E402

SKILL = REPO / "loom-design/skills/capture-intent/SKILL.md"
SECOND_VENDOR = REPO / "loom-design/skills/capture-intent/references/second-vendor.md"
INTERVIEW = SKILL.parent / "references/interview.md"
PRODUCT = SKILL.parent / "references/product.md"
BRANCH_RECOVERY = SKILL.parent / "references/branch-recovery.md"
WRITE_PLAN = REPO / "loom-code/skills/write-plan/SKILL.md"
WRITE_SPEC = REPO / "loom-design/skills/write-spec/SKILL.md"
TOOL_SKILLS = (
    REPO / "loom-design/skills/design-system/SKILL.md",
    REPO / "loom-design/skills/product-principles/SKILL.md",
    REPO / "loom-design/skills/architecture-design/SKILL.md",
)
SUMMARY = "references/station-summary.md"
STATION_TABLE_HEADER = "| station | artifact | who decides |"
PLUGIN_JSON = REPO / "loom-design/.claude-plugin/plugin.json"
MECHANISMS = REPO / "docs/loom/evidence/mechanisms.yaml"

WORD_CAP = 3500

# Vocabulary the redesign deletes (concept-model §10). A station written
# after the cut must not reintroduce any of it.
DELETED_VOCABULARY = (
    "brief",
    "seed",
    "pipeline",
    "conductor",
    "on-ramp",
    "onramp",
    "reception",
    "critic",
    "batch",
    "waiver",
)

GATE_IDS = (
    "capture-intent.no-confirmed-without-restatement",
    "capture-intent.product-problem-plain-words",
)


def _text() -> str:
    return SKILL.read_text(encoding="utf-8")


def _body(text: str) -> str:
    """The SKILL.md body, frontmatter stripped."""
    parts = text.split("---\n", 2)
    return parts[2] if len(parts) == 3 else text


def _section(text: str, heading: str) -> str:
    m = re.search(rf"^{re.escape(heading)}$.*?(?=^## |\Z)", text, re.M | re.S)
    assert m, f"section {heading!r} missing"
    return m.group(0)


def test_decision_point_one_decides_measured_technical_choices() -> None:
    step = " ".join(_section(_text(), "## Step 4 — Decision point ①: restate and confirm").split())
    assert "measure" in step and "agent-decided" in step
    assert "hard to swap later alone does not require a user question" in step.lower()
    assert "three or more trade-offs alone do not require a user question" in step.lower()


def test_decision_point_one_asks_only_unresolved_outcomes_or_authorization() -> None:
    step = " ".join(_section(_text(), "## Step 4 — Decision point ①: restate and confirm").split()).lower()
    assert "materially change the user's outcome" in step and "preference remains unresolved" in step
    assert "already pinned" in step and "do not ask again" in step
    assert "disclose" in step and "consequence" in step
    assert "existing data" in step and "explicit consent" in step


STEP_4 = "## Step 4 — Decision point ①: restate and confirm"

# Whole sentences, not keyword subsets: a keyword pin lets reversed meaning pass.
NO_SECOND_STOP = (
    "Compose **one message**. Everything below goes into it; you do not stop "
    "twice, and this is the only stop this station makes."
)
COMPLEXITY_CHECK = (
    "When the user's request or an option under discussion would add a "
    "mechanism, field, rule or step, run `loom-workflow:critique` in complexity "
    "mode before you compose this message.",
    "Carry only its verdict and its smaller alternative into this message, in "
    "the user's plain words; this adds no stop, and the user still chooses.",
    "Never paste critique's full response, its mindset or its "
    "question-by-question shape.",
    "A request that adds no such cost, such as a bug fix or a wording change, "
    "does not run it.",
    "When loom-workflow is not installed, skip this item; the rest of this "
    "message is unchanged.",
)


def _flat(text: str) -> str:
    return " ".join(text.split())


def test_step_4_runs_complexity_check_in_the_one_message() -> None:
    """A1-A4 positive, A2 boundary: the pinned sentences and the one-stop rule."""
    step_4 = _flat(_section(_text(), STEP_4))
    for sentence in (NO_SECOND_STOP, *COMPLEXITY_CHECK):
        assert sentence in step_4, sentence


def test_confirmation_message_shows_full_flow_and_expected_files() -> None:
    """The flow covers every branch and is never replaced by the comparison;
    the estimated file list is in the message and allowed in the saved intent."""
    template = _flat((SKILL.parent / "references/confirmation-ready-template.md")
                     .read_text(encoding="utf-8"))
    parts = ("which files are expected to change", "(agent added - confirm)",
             "<what the user gets", "|**Today**|", "|**Goal**|", "|**Gap**|", "|**Cause**|", "|**Solution**|",
             "**Today: ", "**Goal: ", "**Gap: ", "For example", "**Cause: ", "**Solution: ",
             "complete logic from start to end", "|Not chosen|",
             "**Effects you did not mention**", "one-way doors", "**Expected files**", "**What yes authorises.**")
    places = [template.index(part) for part in parts]
    assert places == sorted(places)
    message = _section(_text(), STEP_4).split("Compose **one message**", 1)[1]
    items = re.findall(r"^\d\. \*\*(.+?)\*\*", message, re.M)
    assert items[0] == "The restatement." and items[-1] == "What yes authorises."
    assert "Ready PR awaiting merge" in _flat(message).split("**What yes authorises.**", 1)[1]
    # Agents copy the block and drop what is only said around it.
    block = template.split("```text", 1)[1].split("```", 1)[0]
    flow = ("explain", "complete logic from start to end", "every branch with its condition")
    files = ("show", "files expected to be added, modified and deleted", "purpose")
    assert affirms(block, *flow) and affirms(template, *files)
    assert not affirms(block.replace("explain the complete", "do not explain the complete"), *flow)
    # An "omit Solution" way out beside the condition made agents drop the flow.
    assert affirms(block, "required", "decision, failure or loop", "user data", "first step")
    assert "omit Solution" not in block
    for replacement in ("Done when", "example"):
        assert replacement in next(s for s in block.split(". ") if "never replace" in s)
    assert affirms(template, "Before sending", "flow", "example")
    assert affirms(template, "Label", "estimate", "current state")
    assert "needs no new confirmation unless the outcome for the user changes" in template
    for removed in ("Only if the before/after", "Never repeat what", "Leave out files"):
        assert removed not in template, removed
    outcome = _flat(_text()).split("- **Proposed outcome**", 1)[1].split("- **Acceptance**", 1)[0]
    assert affirms(outcome, "include", "expected file list", "altitude pass keeps both the flow and the list;")
    assert "Defer behaviour beyond the Proposed outcome's flow to spec" in _flat(_section(_text(), STEP_4))
    assert "read `references/confirmation-ready-template.md`" in _flat(_section(_text(), "## Step 1 — Interview"))


SUITE_AND_CI_RULE = (
    "Acceptance never requires the full test suite or CI to pass: that result "
    "may not exist yet when acceptance is tested. If the user asked "
    "for it, record only that part in Constraints; every other outcome named "
    "beside it, such as \"no existing test is lost\", gets its own Acceptance "
    "line. When the change itself alters test or CI behaviour, that behaviour "
    "stays in Acceptance."
)


def test_both_drafting_places_keep_suite_and_ci_results_out_of_acceptance() -> None:
    """The same full rule, exception included, stands where each place defines
    Acceptance: with loom-design installed, and with loom-code alone."""
    bullet = _flat(_text()).split("- **Acceptance**", 1)[1].split("- **Constraints**", 1)[0]
    assert bullet.strip().endswith(f"passes. {SUITE_AND_CI_RULE}")
    code_only = _flat((WRITE_PLAN.parent / "references/confirm-intent.md").read_text(encoding="utf-8"))
    assert (f"outcome or scope choices. {SUITE_AND_CI_RULE} "
            "After drafting, make one author pass") in code_only


def _confirmation_places() -> tuple[tuple[str, str], ...]:
    """Each place's (closing message item, On-yes steps): loom-design's, then loom-code's own."""
    capture = _flat(_text())
    code_only = _flat((WRITE_PLAN.parent / "references/confirm-intent.md").read_text(encoding="utf-8"))
    return tuple(
        tuple(text.split(title, 1)[1].split('**On "yes":**', 1))
        for text, title in ((capture, "7. **What yes authorises.**"),
                            (code_only, "6. **What the user is confirming.**"))
    )


def test_both_answers_and_results_are_stated() -> None:
    plain_yes = ('"Yes" starts', "Ready PR awaiting merge", "authorizes")
    for message, _ in _confirmation_places():
        assert affirms(message, *plain_yes)
        assert not affirms(message.replace('"Yes" starts', '"Yes" starts no work and never'), *plain_yes)
        assert affirms(message, "is asked", "before the merge")
        assert re.search(r'"Yes, and merge once it passes" also merges\b[^.]*\breview\b[^.]*'
                         r"\bacceptance testing\b[^.]*\bchecks pass\b[^.]*\breport after the merge", message)
        assert re.search(r"\bstill stops when\b[^.]*\bAcceptance\b[^.]*\bflow has not passed\b[^.]*"
                         r"\bexisting data\b", message)
        assert affirms(message, "question itself states", "both answers", "what yes leads to")


def test_plain_yes_never_writes_merge() -> None:
    record = ("Only the second answer writes", "`automatic, then merge`")
    lapse = ("Changes return", "`automatic, then merge` to `automatic`", "new second answer", "reconfirmation")
    for message, on_yes in _confirmation_places():
        assert affirms(on_yes, *record) and affirms(on_yes, *lapse)
        assert not affirms(on_yes.replace("Changes return", "Changes never return"), *lapse)
        assert re.search(r"\ba plain yes\b[^.;]*\bunanswered dialog\b[^.;]*\bambiguous\b[^.;]*"
                         r"\banother condition\b[^.;]*\bnever does\b", on_yes)
        assert re.search(r"\bNever derive the field\b", on_yes)
        assert "then merge" not in message and "`merge:" not in on_yes


STEP_1 = "## Step 1 — Interview"


def test_interview_offers_concept_prototype_without_a_new_stop() -> None:
    """A4 positive, A6 boundary: offer lives in interview.md read from Step 1."""
    text = _text()
    interview = (SKILL.parent / "references/interview.md").read_text(encoding="utf-8")
    offer = _flat(_section(interview, "## New idea"))
    assert "`loom-design:prototype`" in offer and "`what`" in offer
    assert "concept prototype" in offer and "try-out" not in offer
    assert re.search(r"source code is not kept", offer)
    assert re.search(r"interview turn, not a decision point", offer)
    assert "`references/interview.md`" in _section(text, STEP_1)
    assert "concept prototype" not in text
    assert NO_SECOND_STOP in _flat(_section(text, STEP_4))


def test_new_idea_definition_excludes_requested_feature() -> None:
    """A6 boundary: a requested feature with a known outcome is not a new idea."""
    interview = (SKILL.parent / "references/interview.md").read_text(encoding="utf-8")
    offer = _flat(_section(interview, "## New idea"))
    assert re.search(r"A new idea is .*worth is still in question", offer)
    assert re.search(r"requested feature .*existing product.*known wanted outcome", offer)
    assert "every required field" in offer


def test_returning_brief_skips_only_the_offer() -> None:
    """A5 positive and negative: the brief skips the offer, never a required question."""
    offer = _flat(_section(
        (SKILL.parent / "references/interview.md").read_text(encoding="utf-8"), "## New idea"))
    assert re.search(r"brief or result skips only the offer", offer)
    assert "A request that brings a concept prototype brief" in offer
    assert re.search(r"still asks any required question the brief leaves unanswered", offer)
    assert "straight to drafting" not in offer
    assert re.search(r"one exception to asking only for missing required fields", offer)


def test_product_rules_are_read_only_for_a_product_change() -> None:
    """A2 positive: a product run is sent to the product questions, which still
    end in GO or NO-GO. A2 negative: every entry route to them is limited to
    `kind: product`, and what an engineering run reads carries no copy."""
    product = _flat(PRODUCT.read_text(encoding="utf-8"))
    assert "## Product question bank" in product and "## Value case question bank" in product
    assert "End with GO or NO-GO and one reason." in re.split(r"(?<=[.;])\s+", product)
    assert "`status: withdrawn — <reason>`" in product
    routes = [s for s in re.split(r"(?<=[.;])\s+", _flat(_text()))
              if "`references/product.md`" in s]
    assert routes and all("`kind: product`" in s for s in routes), routes
    assert affirms(_flat(_section(_text(), STEP_1)), "`kind: product`",
                   "`references/product.md`", "read")
    engineering_run = _text() + INTERVIEW.read_text(encoding="utf-8")
    assert "Product question bank" not in engineering_run
    assert "Value case question bank" not in engineering_run


def test_critique_named_only_in_step_4() -> None:
    """A1 negative: no other step runs it, and no path reaches into loom-workflow."""
    text = _text()
    outside = text.replace(_section(text, STEP_4), "")
    assert "critique" not in outside.lower()
    assert "loom-workflow/" not in text


def test_planning_owner_reference_uses_portable_skill_identity() -> None:
    """Cross-plugin routing is by skill identity, never checkout file paths."""
    identities = set(re.findall(r"`(loom-[a-z]+:[a-z-]+)`", _text()))
    assert "loom-workflow:roadmap" in identities
    assert "loom-workflow/" not in _text()


def test_skill_file_exists() -> None:
    assert SKILL.is_file(), f"{SKILL} does not exist"


def test_frontmatter_name_and_version() -> None:
    text = _text()
    assert re.search(r"^name: capture-intent$", text, re.M)
    assert re.search(r"^version: 1\.0\.0$", text, re.M)


def test_description_is_a_non_empty_block() -> None:
    assert re.search(r"^description: \|\n  +\S", _text(), re.M)


def test_body_within_word_cap() -> None:
    words = len(_body(_text()).split())
    assert words <= WORD_CAP, words


def test_second_vendor_direct_request_and_antigravity_route() -> None:
    routing = SECOND_VENDOR.read_text(encoding="utf-8")
    station = _text()
    assert "direct user request" in routing
    assert "unambiguous active review target" in routing
    assert affirms(routing, "Skip", "per-change question", "direct user request")
    assert "suggestion alone" in routing
    assert "continue without asking" in routing
    assert "agy" in routing
    assert "selected model's provider family" in _flat(routing)
    assert affirms(_flat(routing), "check", "on Codex, Claude Code or Antigravity CLI")
    assert "On Antigravity CLI, probe nothing" not in routing
    assert "cannot run on Antigravity CLI" not in routing
    assert "direct user request" in station


def test_second_vendor_direct_request_negation_is_rejected() -> None:
    routing = SECOND_VENDOR.read_text(encoding="utf-8")
    sentence = (
        "Skip the per-change question when a direct user request names an "
        "outside coding agent and an unambiguous active review target."
    )
    assert sentence in _flat(routing)
    reversed_routing = routing.replace(sentence, "Do not " + sentence, 1)
    assert not affirms(
        reversed_routing, "Skip", "per-change question", "direct user request"
    )


def _tells_to_read(text: str, literal: str, *extras: str) -> bool:
    """A sentence of `text` says to read `literal`, and no sentence naming it is negated."""
    named = [s for paragraph in text.lower().split("\n\n")
             for s in split_sentences(_flat(paragraph)) if literal in s]
    return any(affirms(s, "read", literal, *extras) for s in named) and not any(map(has_negation, named))


def _station_summary(station: Path) -> str:
    """The summary a station's own section tells the agent to read."""
    section = _section(station.read_text(encoding="utf-8"), "## Station summary")
    assert _tells_to_read(section, f"`{SUMMARY}`"), section
    owner = station.parent / SUMMARY
    assert owner.is_file(), owner
    return owner.read_text(encoding="utf-8")


def _assert_summary_routes(capture_intent: Path) -> None:
    summary = _station_summary(capture_intent)
    assert summary == _station_summary(WRITE_SPEC) == _station_summary(WRITE_PLAN)
    # write-spec's section is its only instruction; the other two also open with one.
    for station in (capture_intent, WRITE_PLAN):
        assert _tells_to_read(station.read_text(encoding="utf-8"), "station summary reference",
                              "before starting this station", "in full"), station


def test_three_stations_route_to_one_identical_summary() -> None:
    """The only test of the route: which file each station reads, and that it must."""
    _assert_summary_routes(SKILL)


ROUTE = f"Read `{SUMMARY}`"


@pytest.mark.parametrize("name, old, new, accepted", [
    ("SKILL.md", ROUTE, f"A short extra remark.\n\n{ROUTE}", True),
    ("SKILL.md", ROUTE, f"Do not read `{SUMMARY}`", False),
    ("SKILL.md", ROUTE, "Read `references/other.md`", False),
    ("SKILL.md", ", read its Station summary", ", do not read its Station summary", False),
    (SUMMARY, "| build |", "| changed-build |", False),
    (SUMMARY, None, None, False),
], ids=["extra-line", "negated-route", "other-file", "negated-opening", "differing-copy", "missing-file"])
def test_summary_route_check_rejects_only_defects(tmp_path, name, old, new, accepted) -> None:
    copied = tmp_path / "capture-intent"
    shutil.copytree(SKILL.parent, copied)
    changed = copied / name
    if old is None:
        changed.unlink()
    else:
        text = changed.read_text(encoding="utf-8")
        assert text.count(old) == 1
        changed.write_text(text.replace(old, new), encoding="utf-8")
    with contextlib.nullcontext() if accepted else pytest.raises(AssertionError):
        _assert_summary_routes(copied / "SKILL.md")


def _carries_station_table(text: str) -> bool:
    return "## Station summary" in text or STATION_TABLE_HEADER in text


def test_tool_skills_carry_no_station_table() -> None:
    """The two tools are not stations; only the three stations carry the table."""
    for tool in TOOL_SKILLS:
        assert not _carries_station_table(tool.read_text(encoding="utf-8")), tool


def test_tool_skill_carries_station_table_is_caught() -> None:
    table = _station_summary(SKILL)
    rows_only = table.split("\n", 1)[1]
    for tool in TOOL_SKILLS:
        text = tool.read_text(encoding="utf-8")
        assert _carries_station_table(text + "\n" + table), tool
        assert _carries_station_table(text + "\n" + rows_only), tool


def test_gate_markers_present() -> None:
    text = _text()
    for gate_id in GATE_IDS:
        assert f"<!-- gate: {gate_id} -->" in text, gate_id


def test_gate_markers_registered_in_mechanisms() -> None:
    registry = MECHANISMS.read_text(encoding="utf-8")
    for gate_id in GATE_IDS:
        assert f'id: "{gate_id}"' in registry, gate_id


def test_no_deleted_vocabulary() -> None:
    body = _body(_text()).lower()
    found = [w for w in DELETED_VOCABULARY if re.search(rf"\b{re.escape(w)}\b", body)]
    assert not found, found


def test_referenced_relative_paths_exist() -> None:
    """Every `references/...` or `assets/...` path is skill-dir-relative."""
    skill_dir = SKILL.parent
    cited = set(re.findall(r"`((?:references|assets|scripts)/[^`]+)`", _text()))
    assert cited, "the station cites no bundled file"
    missing = [p for p in cited if not (skill_dir / p).exists()]
    assert not missing, missing


def test_loom_design_version_2_17_0_consistent() -> None:
    claude_manifest = json.loads(PLUGIN_JSON.read_text(encoding="utf-8"))
    codex_manifest = json.loads(
        (REPO / "loom-design/.codex-plugin/plugin.json").read_text(encoding="utf-8")
    )
    agy_manifest = json.loads(
        (REPO / "loom-design/plugin.json").read_text(encoding="utf-8")
    )
    package_manifest = json.loads(
        (REPO / "loom-design/package.json").read_text(encoding="utf-8")
    )
    changelog = (REPO / "loom-design/CHANGELOG.md").read_text(encoding="utf-8")
    assert claude_manifest["version"] == "2.51.0"
    assert codex_manifest["version"] == "2.51.0"
    assert agy_manifest["version"] == "2.51.0"
    assert package_manifest["version"] == "2.51.0"
    assert "## [2.51.0]" in changelog
    assert "## [2.2.1]" not in changelog
    readme_pins = {
        "README.md": "| [`loom-design`](loom-design/README.md) | 2.51.0 |",
        "loom-design/README.md": "**Version**: 2.51.0",
        "loom-design/README.ja.md": "**Version**: 2.51.0",
        "loom-design/README.zh-TW.md": "**Version**: 2.51.0",
    }
    for name, pin in readme_pins.items():
        assert pin in (REPO / name).read_text(encoding="utf-8"), name
    root = (REPO / "README.md").read_text(encoding="utf-8")
    section = root.split("\n## loom-design\n", 1)[1].split("\n## ", 1)[0]
    line = re.search(r"^Version (\d+\.\d+\.\d+)\.", section, re.M)
    assert line and line.group(1) == "2.51.0"


def test_capture_intent_bare_branch_absent() -> None:
    bare = "creates " + "`<change-id>`"  # split so the repo sweep grep skips this pin
    assert bare not in _text()


# --- change-branch-before-intent W1-02 -- the intent commit lands only on
# the change's branch ------------------------------------------------------

_SWITCH = "git switch -c <type>/" + "<change" + "-id>"
_TYPES = {"feat", "fix", "docs", "refactor", "test", "chore", "ci"}


def _on_yes() -> str:
    text = _text()
    start = text.index('**On "yes":**')
    return _flat(text[start:text.index("<!-- /gate -->", start)])


def _branch_recovery() -> str:
    return _flat(BRANCH_RECOVERY.read_text(encoding="utf-8"))


def test_capture_intent_branches_before_confirmation_commit() -> None:
    """A1 positive: HEAD becomes the typed change branch before the
    confirmation commit; the type list appears once in this station."""
    text, on_yes = _text(), _on_yes()
    assert text.count(_SWITCH) == 1 and _SWITCH in on_yes
    assert on_yes.index(_SWITCH) < on_yes.index("`docs(loom): intent")
    assert affirms(on_yes, "Before the confirmation commit", "make HEAD the change's branch")
    listed = [
        s for s in re.split(r"(?<=[.;])\s+", _flat(text))
        if len(set(re.findall(r"`([a-z]+)`", s)) & _TYPES) >= 3
    ]
    assert len(listed) == 1 and _TYPES <= set(re.findall(r"`([a-z]+)`", listed[0])), listed


def test_trunk_commit_allowance_absent() -> None:
    """A1 negative: no sentence lets the intent be committed on the trunk."""
    text = _flat(_text()).lower()
    for phrase in ("committed on the trunk", "does " + "not create branches",
                   "still on the trunk"):
        assert phrase not in text, phrase


def test_own_change_branch_reused_at_capture() -> None:
    """A5 positive: this change's branch is reused, the trunk gets one created,
    and an unrelated branch or detached HEAD gets no commit until resolved."""
    on_yes = _on_yes()
    assert affirms(on_yes, "already on", "this change's branch", "reuse it")
    assert affirms(on_yes, "on the trunk", "create it")
    assert affirms(on_yes, "switch to it", "`git switch <type>/<change-id>`",
                   "already exists")
    force = [s for s in re.split(r"(?<=[.;])\s+", on_yes) if "`-C`" in s]
    assert force and all(re.search(r"\bnever\b.*`-C`", s) for s in force), force
    hits = [s for s in re.split(r"(?<=[.;])\s+", on_yes)
            if "unrelated branch" in s and "detached HEAD" in s]
    assert len(hits) == 1, hits
    words = set(re.findall(r"[a-z]+", hits[0].lower()))
    assert {"resolve", "first", "preserve", "existing", "work"} <= words, hits[0]
    assert all(re.search(rf"\b(?:no|not|never)\s+{w}\b", hits[0])
               for w in ("commit", "reset", "discard")), hits[0]
    assert "`git switch`" in hits[0] and "`references/branch-recovery.md`" in hits[0]
    assert "another worktree" in hits[0], hits[0]
    creates = [s for s in re.split(r"(?<=[.;])\s+", on_yes) if _SWITCH in s]
    assert creates and all("HEAD is on the trunk" in s for s in creates), creates
    assert "`-c` included" in hits[0] and "in a worktree" in hits[0], hits[0]
    assert affirms(_branch_recovery(), "detached HEAD", "takes the worktree route")
    assert 0 <= on_yes.find("`git status --short --branch`") < on_yes.index("reuse it")
    assert affirms(_branch_recovery(), "Resolve it with",
                   "`git worktree add -b <type>/<change-id> <path> <trunk>`",
                   "new worktree")


_CARRY = "every uncommitted file this change produced"


def test_worktree_moves_carry_every_uncommitted_change_file_at_capture() -> None:
    """A6 positive: a move to another worktree, existing or new, carries every
    uncommitted change file, `PRINCIPLES.md` included, onto the change branch.
    A6 negative: no route moves only the intent draft."""
    recovery = _branch_recovery()
    assert affirms(recovery, "move", _CARRY, "another worktree", "intent draft",
                   "`PRINCIPLES.md`", "commit", "change branch")
    assert not re.search(r"move (?:the|any) uncommitted intent draft", recovery)


def test_existing_branch_off_trunk_gets_worktree_without_b_at_capture() -> None:
    """A5 positive: off the trunk, an existing change branch checked out
    nowhere gets `git worktree add <path> <type>/<change-id>`; an absent one
    keeps `-b`; a `PRINCIPLES.md` edit moves as its diff, stopping to ask on
    a conflict. A5 negative: `git switch` is offered only on the trunk."""
    on_yes, recovery = _on_yes(), _branch_recovery()
    assert affirms(recovery, "Resolve it with",
                   "`git worktree add <path> <type>/<change-id>`", "exists",
                   "`git worktree add -b <type>/<change-id> <path> <trunk>`")
    offers = [s for s in re.split(r"(?<=[.;])\s+", on_yes + " " + recovery)
              if "`git switch <type>/<change-id>`" in s]
    assert offers and all("on the trunk" in s for s in offers), offers
    off_trunk = [s for s in re.split(r"(?<=[.;])\s+", on_yes)
                 if "unrelated branch" in s and "detached HEAD" in s]
    assert all(re.search(r"\bno `git switch`", s) for s in off_trunk), off_trunk
    assert affirms(recovery, "`PRINCIPLES.md` edit", "diff", "conflicts",
                   "stop and ask the maintainer")


def test_plugin_declares_requires_contract() -> None:
    data = json.loads(PLUGIN_JSON.read_text(encoding="utf-8"))
    assert data["requires-contract"] == ">=2.1"


def test_interview_reference_within_word_cap() -> None:
    ref = SKILL.parent / "references/interview.md"
    assert ref.is_file()
    assert len(ref.read_text(encoding="utf-8").split()) <= 1200
