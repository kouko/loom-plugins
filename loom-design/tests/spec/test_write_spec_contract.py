# concern: terminology clarification must not reopen settled user outcomes or create another confirmation gate
# concern: extracting the station summary must retain its direct portable route and unchanged station obligations
"""write-spec station contract (plan W2-02).

write-spec turns a confirmed intent into `docs/loom/<change-id>/spec.md`
(concept-model §2c), runs decision point ② for product changes, and hands
the spec to loom-code's review station under the spec lens before a plan
exists. These tests pin the cross-plugin invariants a cold reader depends
on and the shapes the contract package owns.

The REQ identifier grammar is READ from `loom-code/contract/manifest.yaml`
rather than restated here: the manifest is the single declaration of the
spec schema (concept-model §11), and a second copy of the grammar in a
loom-design test would be a second drift surface.

Reading loom-code's files from a loom-design TEST is deliberate, exactly
as in `test_capture_intent_contract.py`: the ban on cross-plugin
references is a RUNTIME portability rule for prose contracts. A test runs
in this repository, where both plugins are checked out side by side.
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
from functools import lru_cache
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO / "loom-code/scripts"))
from loom_checker.rule_checks.intake import check_req_grammar  # noqa: E402
from prose_pin import affirms, pins_exact_sentence  # noqa: E402

SKILL = REPO / "loom-design/skills/write-spec/SKILL.md"
CAPTURE_INTENT = REPO / "loom-design/skills/capture-intent/SKILL.md"
WRITE_PLAN = REPO / "loom-code/skills/write-plan/SKILL.md"
MANIFEST = REPO / "loom-code/contract/manifest.yaml"
CHECKER = REPO / "loom-code/scripts/loom_checker.py"
MECHANISMS = REPO / "docs/loom/evidence/mechanisms.yaml"

WORD_CAP = 3500
DESCRIPTION_CAP = 400
SPEC_FORMS_CAP = 900
UI_FLOWS_CAP = 700

# Vocabulary the redesign deletes (concept-model §10) plus the two terms
# this station's own predecessors carried (`expansion`, and the critic
# provenance tags). A station written after the cut reintroduces none.
DELETED_VOCABULARY = (
    "brief",
    "seed",
    "pipeline",
    "conductor",
    "batch",
    "waiver",
    "critic",
    "critic-found",
    "provenance-tagged",
    "expansion",
)

GATE_IDS = (
    "write-spec.product-visible-behaviour-confirmed-before-review",
    "write-spec.no-design-decision-shown-to-user",
)

def _text() -> str:
    return SKILL.read_text(encoding="utf-8")


def _confirmation() -> str:
    """The product-only decision point ② procedure Step 3 routes to."""
    return (SKILL.parent / "references/product-confirmation.md").read_text(encoding="utf-8")


def _gated(text: str, gate_id: str) -> str:
    """Everything `text` holds inside blocks marked with `gate_id`, flattened."""
    blocks = re.findall(rf"<!-- gate: {re.escape(gate_id)} -->(.*?)<!-- /gate -->", text, re.S)
    assert blocks, gate_id
    return " ".join(" ".join(blocks).split())


def _body(text: str) -> str:
    """The SKILL.md body, frontmatter stripped."""
    parts = text.split("---\n", 2)
    return parts[2] if len(parts) == 3 else text


def _section(text: str, heading: str) -> str:
    m = re.search(rf"^{re.escape(heading)}$.*?(?=^## |\Z)", text, re.M | re.S)
    assert m, f"section {heading!r} missing"
    return m.group(0)


@lru_cache(maxsize=1)
def _checker_rule_ids() -> frozenset[str]:
    proc = subprocess.run(
        [sys.executable, str(CHECKER), "--list-rules"],
        capture_output=True,
        text=True,
        cwd=REPO,
    )
    assert proc.returncode == 0, proc.stderr
    return frozenset(
        line.split("\t", 1)[0].strip()
        for line in proc.stdout.splitlines()
        if line.strip()
    )


def _requirements_grammar() -> str:
    manifest = yaml.safe_load(MANIFEST.read_text(encoding="utf-8"))
    fields = manifest["artifacts"]["spec"]["fields"]
    for field in fields:
        if field["name"] == "Requirements":
            return field["grammar"]
    raise AssertionError("manifest declares no Requirements grammar for spec")


def _grammar_to_regex(grammar: str) -> re.Pattern[str]:
    """Turn the manifest's grammar string into a matcher.

    `<n>` is a number, `<name>` and `…` are free text; everything else —
    the literal `REQ-`, the em dash, the arrow, `Acceptance #` — is
    matched character for character, so a station that writes `REQ1` or
    drops the back-reference fails here.
    """
    pattern = ""
    for token in re.split(r"(<n>|<name>|…)", grammar):
        if token == "<n>":
            pattern += r"\d+"
        elif token == "<name>":
            pattern += r"[^\n]+?"
        elif token == "…":
            pattern += r"[\s\S]+?"
        else:
            pattern += re.escape(token)
    return re.compile(pattern)


def test_skill_file_exists() -> None:
    assert SKILL.is_file(), f"{SKILL} does not exist"


def test_frontmatter_name_and_version() -> None:
    text = _text()
    assert re.search(r"^name: write-spec$", text, re.M)
    assert re.search(r"^version: 1\.0\.0$", text, re.M)


def test_description_within_cap() -> None:
    m = re.search(r"^description: \|\n((?:  .*\n)+)", _text(), re.M)
    assert m, "description must be a block scalar"
    description = " ".join(line.strip() for line in m.group(1).splitlines())
    assert len(description) <= DESCRIPTION_CAP, len(description)


def test_body_within_word_cap() -> None:
    words = len(_body(_text()).split())
    assert words <= WORD_CAP, words
    # Intent acceptance 2 and 3: at least 35% below the 2944 words an
    # engineering change used to read, and a product change reads fewer too.
    entry = len(_text().split())
    assert entry <= 1913, entry
    assert entry + len(_confirmation().split()) < 2944


def _station_summary(station):
    route = _section(station.read_text(encoding="utf-8"), "## Station summary")
    reference = re.fullmatch(r"## Station summary\n\nRead `([^`]+)` for the station summary\.\n\n", route)
    assert reference, route
    return (station.parent / reference.group(1)).read_text(encoding="utf-8")


def test_station_summary_is_byte_identical_to_write_plan() -> None:
    route = _section(_text(), "## Station summary")
    reference = re.fullmatch(r"## Station summary\n\nRead `([^`]+)` for the station summary\.\n\n", route)
    assert reference, route
    ours = (SKILL.parent / reference.group(1)).read_text(encoding="utf-8")
    theirs = _station_summary(WRITE_PLAN)
    assert ours == theirs


def test_station_summary_is_byte_identical_to_capture_intent() -> None:
    route = _section(_text(), "## Station summary")
    reference = re.fullmatch(r"## Station summary\n\nRead `([^`]+)` for the station summary\.\n\n", route)
    assert reference, route
    ours = (SKILL.parent / reference.group(1)).read_text(encoding="utf-8")
    theirs = _station_summary(CAPTURE_INTENT)
    assert ours == theirs


def test_requirement_grammar_follows_the_manifest() -> None:
    """The station shows a REQ line that matches the manifest's grammar."""
    matcher = _grammar_to_regex(_requirements_grammar())
    assert matcher.search(_text()), matcher.pattern


def test_requirement_near_misses_are_not_shown_as_the_form() -> None:
    body = _body(_text()) + _confirmation()
    for near_miss in (r"\bREQ\d", r"\breq-\d", r"\bR-\d"):
        assert not re.search(near_miss, body), near_miss


def test_principles_constrain_content_and_preserve_acceptance_order() -> None:
    intake = _flat(_section(_text(), "## Step 1 — Intake"))
    rules = (
        ("Use", "constrain requirement content", "Design decisions"),
        ("Preserve", "confirmed Acceptance order", "mapping"),
    )
    examples = (
        "Use non-negotiables to constrain requirement content and Design decisions.",
        "Preserve confirmed Acceptance order and mapping when applying those constraints.",
    )
    for rule, example in zip(rules, examples):
        assert affirms(example, *rule)
        assert not affirms("Do not " + example, *rule)
        assert affirms(intake, *rule), rule
    assert "They order the Requirements" not in intake
    assert "non-negotiable comes first" not in intake
    assert "any design decision that would breach one is not a fork you get to pick" in intake.lower()
    assert "One requirement per Acceptance line, in that order; do not merge two." in _flat(_text())
    assert "Preserve the exact count, order, and `→ Acceptance #<n>` mapping" in _gated(
        _section(_text(), "## Step 2 — Write the spec"), GATE_IDS[0]
    )


def test_gate_markers_present() -> None:
    for gate_id in GATE_IDS:
        assert _gated(_confirmation(), gate_id), gate_id
    for heading in ("## Step 2 — Write the spec", _STEP3):
        assert _gated(_section(_text(), heading), GATE_IDS[0]), heading
    hidden = _gated(_confirmation(), GATE_IDS[1])
    assert "**Nothing from `## Design decision` down is ever shown to the user.**" in hidden


def test_gate_markers_registered_in_mechanisms() -> None:
    registry = MECHANISMS.read_text(encoding="utf-8")
    for gate_id in GATE_IDS:
        assert f'id: "{gate_id}"' in registry, gate_id


def test_no_deleted_vocabulary() -> None:
    body = (_body(_text()) + _confirmation()).lower()
    found = [w for w in DELETED_VOCABULARY if re.search(rf"\b{re.escape(w)}\b", body)]
    assert not found, found


def test_referenced_relative_paths_exist() -> None:
    """Every bundled path the station cites is skill-dir-relative."""
    skill_dir = SKILL.parent
    cited = set(re.findall(r"`((?:references|assets|scripts|templates)/[^`]+)`", _text() + _confirmation()))
    assert cited, "the station cites no bundled file"
    missing = [p for p in cited if not (skill_dir / p).exists()]
    assert not missing, missing


def test_checker_rules_named_exist() -> None:
    rules = _checker_rule_ids()
    route = _section(_text(), "## Station summary")
    reference = re.fullmatch(r"## Station summary\n\nRead `([^`]+)` for the station summary\.\n\n", route)
    assert reference, route
    summary = (SKILL.parent / reference.group(1)).read_text(encoding="utf-8")
    named = set(re.findall(r"`((?:intake|intent|push|standing|contract)\.[a-z-]+)`", _text() + _confirmation() + summary))
    assert {"intake.confirmed", "standing.product-principles-reject"} <= named, named
    unknown = sorted(named - rules)
    assert not unknown, unknown


def test_risk_triggered_spec_review_contract() -> None:
    assert "loom-code:closing-review" not in _text() + _confirmation()


def test_reference_files_exist_within_caps() -> None:
    forms = SKILL.parent / "references/spec-forms.md"
    flows = SKILL.parent / "references/ui-flows.md"
    assert forms.is_file() and flows.is_file()
    assert len(forms.read_text(encoding="utf-8").split()) <= SPEC_FORMS_CAP
    assert len(flows.read_text(encoding="utf-8").split()) <= UI_FLOWS_CAP


_STEP3 = "## Step 3 — Decision point ②, product changes only"


def _flat(text: str) -> str:
    return " ".join(text.split())


def _flows() -> str:
    return (SKILL.parent / "references/ui-flows.md").read_text(encoding="utf-8")


def test_chat_readback_has_no_mermaid() -> None:
    """A3 negative: Mermaid never appears in the chat read-back."""
    step3 = _section(_text(), _STEP3) + _confirmation()
    back = _section(_flows(), "## Reading it back")
    for text in (step3, back):
        assert "```mermaid" not in text


def test_no_lane_wording() -> None:
    """A2 positive: write-spec station text names no lane (intent Acceptance 2)."""
    flat = _flat(_text() + _confirmation())
    assert not re.search(r"(?i)\b(small|full)[- ]lanes?\b|\blanes?\b", flat)


def test_one_way_door_asked_at_decision_point_one_is_not_asked_again() -> None:
    """A4: a decision or consent already obtained at ① is not re-asked at ②."""
    exception = "already answered at decision point ①, because no spec was going to be written then, is not asked again at ②"
    step3 = _flat(_confirmation())
    flows = _flat(_flows())
    assert exception in step3
    assert "A one-way door, class (e) included, already answered at decision point ①" in step3
    assert "only an unresolved user outcome or missing authorization is asked at ②" in step3
    assert "One already asked when the intent was confirmed is not asked again." in step3
    assert "explicit consent even when there is no fork at all" in step3
    assert (
        "At ②, disclose the consequence and request explicit consent if absent, "
        "even without alternatives." in flows
    )
    assert "Consent given at ① is not requested again." in flows
    forms = _flat((SKILL.parent / "references/spec-forms.md").read_text(encoding="utf-8"))
    assert (
        "a one-way door is measured in before the agent decides the technical choice "
        "or asks about an unresolved user outcome." in forms
    )


def test_decision_point_two_decides_measured_technical_choices() -> None:
    step = _flat(_confirmation()).lower()
    assert "measure" in step and "agent-decided" in step
    assert "hard to swap later alone does not require a user question" in step
    assert "three or more trade-offs alone do not require a user question" in step


def test_decision_point_two_asks_only_unresolved_outcomes_or_authorization() -> None:
    step = _flat(_confirmation()).lower()
    assert "materially change the user's outcome" in step and "preference remains unresolved" in step
    assert "already pinned" in step and "do not ask again" in step
    assert "disclose" in step and "consequence" in step
    assert "existing data" in step and "explicit consent" in step


def test_late_choice_uses_evidence_and_only_stops_dependent_work() -> None:
    step = _flat(_confirmation())
    assert "A technical choice that surfaces **after** this message" in step
    late = step.split("A technical choice that surfaces **after** this message", 1)[1]
    assert "decide from evidence" in late and "agent-decided" in late
    rule = ("Ask", "unresolved user outcome", "missing authorization")
    assert affirms("Ask for an unresolved user outcome or missing authorization when needed.", *rule)
    assert not affirms("Do not ask for an unresolved user outcome or missing authorization.", *rule)
    assert affirms(late, *rule)
    assert "continue independent work while awaiting the answer" in late
    assert "if it meets the user's outcome" in late
    assert "A committing option needs prior authorization" in late
    assert "consequence form for an unresolved user outcome or authorization" in step


def test_write_spec_settles_branch_in_intake_before_writing() -> None:
    """A6 positive: Step 1 settles this change's branch, carrying every
    uncommitted change file on a worktree move, before Step 2 writes the spec.
    A6 negative: Step 4 is not the first branch instruction.
    Boundary: the branch is settled once, in Step 1; Step 4 restates no guard
    and the file carries no second branch type list."""
    text = _text()
    step1 = _flat(_section(text, "## Step 1 — Intake"))
    assert affirms(step1, "Before Step 2 writes the spec", "this change's branch",
                   "`loom-design:capture-intent`",
                   "every uncommitted file this change produced")
    flat = _flat(text)
    first = flat.index("this change's branch")
    assert flat.index("## Step 1 — Intake") < first < flat.index("## Step 2 — Write the spec")
    step4 = _flat(_section(text, "## Step 4 — Commit, conditionally review, hand off"))
    assert "Commit only on this change's branch" not in step4
    types = {"feat", "fix", "docs", "refactor", "test", "chore", "ci"}
    assert len(set(re.findall(r"`([a-z]+)`", flat)) & types) < 3


def test_plugin_declares_requires_contract() -> None:
    data = json.loads(
        (REPO / "loom-design/.claude-plugin/plugin.json").read_text(encoding="utf-8")
    )
    assert data["requires-contract"] == ">=2.1"


def test_handoff_reports_confirmation_according_to_change_kind() -> None:
    handoff = _flat(_section(_text(), "## Step 4 — Commit, conditionally review, hand off"))
    for kind, outcome in (
        ("product", "the user's confirmation"),
        ("engineering", "the engineering exemption"),
    ):
        example = f"For `kind: {kind}`, report {outcome} at decision point ②."
        rule = ("report", outcome, f"For `kind: {kind}`", "decision point ②")
        assert affirms(example, *rule)
        assert not affirms(example.replace("report", "do not report"), *rule)
        assert affirms(handoff, *rule), kind
    assert "Say that decision point ② has happened" not in handoff
    assert "decision point ② is not to be run again" in handoff
    step3 = _flat(_section(_text(), _STEP3))
    assert "Engineering changes skip this step entirely: no stop" in step3
    # The hold is in the entry, so it binds an agent that never opens the reference.
    assert "A product spec does not reach a required review or planning before the user has confirmed its visible behaviour." in _gated(step3, GATE_IDS[0])
    _assert_affirmed(
        step3,
        "For `kind: product`, read `references/product-confirmation.md` in full and follow it before Step 4.",
        "For `kind: product`, do not read `references/product-confirmation.md` in full and follow it before Step 4.",
        "read", "`references/product-confirmation.md` in full", "For `kind: product`",
        "follow it before Step 4",
    )
    assert "confirmed-behavior: <date> @<spec sha7>" in _gated(_confirmation(), GATE_IDS[0])


def _forms() -> str:
    return (SKILL.parent / "references/spec-forms.md").read_text(encoding="utf-8")


def _assert_affirmed(text: str, example: str, negated: str, *rule: str) -> None:
    """`text` affirms `rule`; the matcher takes `example` and rejects `negated`."""
    assert affirms(example, *rule), example
    assert not affirms(negated, *rule), negated
    assert affirms(text, *rule), rule


def test_requirement_ids_are_renumbered_with_their_citations() -> None:
    """A1: ids stay contiguous after an edit, as the checker requires, and
    citations follow the requirement they meant."""
    forms = _flat(_section(_forms(), "## Requirement identifiers"))
    _assert_affirmed(
        forms,
        "After adding, deleting, splitting or merging, renumber the ids and update every "
        "citation of a moved id to the requirement it meant.",
        "After adding, deleting, splitting or merging, do not renumber the ids or update every "
        "citation of a moved id to the requirement it meant.",
        "renumber the ids", "update every citation of a moved id to the requirement it meant",
        "adding, deleting, splitting or merging",
    )
    _assert_affirmed(
        forms,
        "Remove or rewrite citations of a deleted one.",
        "Do not Remove or rewrite citations of a deleted one.",
        "Remove or rewrite", "citations of a deleted one",
    )
    assert "Contiguous from 1, in document order." in forms
    assert "The checker rejects a gap, a repeat or a misplaced id." in forms
    assert "authored, contiguous from 1" in _flat(_text())
    for text in (forms, _flat(_text())):
        assert not re.search(r"(?i)never (renumbered|reused)|monotonic|retire", text)


def test_spec_changed_by_review_is_confirmed_again_once() -> None:
    """A2: only a product spec the review changed is presented again, after
    the review passes, and its old confirmation line does not enter the hash."""
    step4 = _flat(_section(_text(), "## Step 4 — Commit, conditionally review, hand off"))
    _assert_affirmed(
        step4,
        "Once it passes, present a product spec changed since its confirmation once more, "
        'as in Step 3, and commit the new confirmation line on "yes".',
        "Once it passes, do not present a product spec changed since its confirmation once more, "
        'as in Step 3, and commit the new confirmation line on "yes".',
        "Once it passes", "present a product spec changed since its confirmation",
        "once more, as in Step 3", 'commit the new confirmation line on "yes"',
    )
    _assert_affirmed(
        step4,
        "If the user corrects it, have that reviewer pass the correction before you present it again.",
        "If the user corrects it, do not have that reviewer pass the correction before you present it again.",
        "If the user corrects it", "have that reviewer pass the correction before you present it again",
    )
    _assert_affirmed(
        step4,
        "An unchanged spec keeps its confirmation.",
        "An unchanged spec never keeps its confirmation.",
        "An unchanged spec", "keeps its confirmation",
    )
    assert "keeps its confirmation; continue." in step4
    gate = _gated(_confirmation(), GATE_IDS[0])
    removal = 'On "yes", remove any earlier `confirmed-behavior:` line, then write'
    assert removal in gate.split("git hash-object", 1)[0]
    step3 = _flat(_section(_text(), _STEP3))
    assert "asked once more only if the review changes the spec they confirmed" in step3


def test_engineering_spec_keeps_the_shared_limits_without_a_stop() -> None:
    """A3: the limits that bind engineering sit in Step 2, inside the gate, and
    not in the product-only reference an engineering change never reads."""
    intro = _flat(_section(_text(), _STEP3).split("<!-- gate:", 1)[0])
    limits = _gated(_section(_text(), "## Step 2 — Write the spec"), GATE_IDS[0])
    assert "Engineering changes skip this step entirely: no stop" in intro
    for limit in (
        "the exact count, order, and `→ Acceptance #<n>` mapping from the confirmed intent",
        "Treat the intent's Out of scope as not designed, not implemented, and not verified in this change.",
        "Do not invent an interface, control, or status presentation the confirmed intent did not authorise.",
    ):
        assert limit in limits, limit
        assert limit not in _flat(_confirmation()), limit
    _assert_affirmed(
        limits,
        "For an engineering spec, settle missing variant content from evidence.",
        "For an engineering spec, do not settle missing variant content from evidence.",
        "settle", "missing variant content from evidence", "For an engineering spec",
    )
    _assert_affirmed(
        limits,
        "Apply the semantic-boundary rules, for an engineering spec too.",
        "Do not Apply the semantic-boundary rules, for an engineering spec too.",
        "Apply the semantic-boundary rules", ", for an engineering spec too",
    )


def test_open_question_is_marked_settled_and_gone_at_confirmation() -> None:
    """A4: the mark has a place, an order of settling, and an end."""
    drafting = _gated(_section(_text(), "## Step 2 — Write the spec"), GATE_IDS[0])
    gate = _gated(_confirmation(), GATE_IDS[0])
    assert "mark an `Open question:` on its UI flows line instead of inventing it." in drafting
    _assert_affirmed(
        gate,
        "Then ask only what the evidence leaves open, in the decision point ② message.",
        "Do not ask only what the evidence leaves open, in the decision point ② message.",
        "ask", "only what the evidence leaves open, in the decision point ② message",
    )
    assert pins_exact_sentence(
        gate, "Writing in the user's answer is not a correction and is not presented again."
    )
    _assert_affirmed(
        drafting,
        "Settle it from existing evidence first.",
        "Settle it, but not from existing evidence first.",
        "Settle", "existing evidence first",
    )
    _assert_affirmed(
        gate,
        "Replace every mark with its answer before hashing.",
        "Do not Replace every mark with its answer before hashing.",
        "Replace every mark", "with its answer before hashing",
    )


def test_worked_example_is_an_ears_line_the_checker_accepts(tmp_path) -> None:
    """A5: the shown requirement follows the station's own sentence form, and
    the guidance cites nothing that does not exist."""
    example = re.search(r"```\n(\s+REQ-2 — .*?)```", _text(), re.S)
    assert example, "worked example missing"
    assert re.search(r"\bWHEN .+, the .+ shall .+ → Acceptance #2", _flat(example.group(1)))
    manifest = yaml.safe_load(MANIFEST.read_text(encoding="utf-8"))
    spec = tmp_path / "docs/loom/2026-01-01-demo/spec.md"
    spec.parent.mkdir(parents=True)
    spec.write_text(
        "# demo — spec\n\n## Requirements\nREQ-1 — Add\n"
        f"  The app shall add a task → Acceptance #1\n{example.group(1)}\n",
        encoding="utf-8",
    )
    intent = {"Acceptance": "1. add a task\n2. see the due date\n"}
    assert check_req_grammar(manifest, tmp_path, "2026-01-01-demo", intent) == []
    assert "UI flow 4" not in _text()
    for text in (_text(), _forms()):
        assert "design-conformance" not in text
        assert "for checking your own spec." in _flat(text)
    assert "Ten questions" in _forms()
