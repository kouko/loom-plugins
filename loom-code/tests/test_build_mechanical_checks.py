# concern: A dispatch contract that drops an agent's input path or its scope bound must be rejected.
"""Build ends with a fresh adversary, the package suite and adversarial programs."""

import re
from pathlib import Path

import pytest

from prose_pin import (
    affirms,
    flat_prose as _flat,
    has_negation,
    pins_exact_sentence,
    split_sentences as _sentences,
)
# The recipes are reached through the routing table, so no one kind's test
# module is named here and retiring a kind cannot break this import.
from test_adversary_routing import recipe_kind, routed_recipe_files


ROOT = Path(__file__).resolve().parents[2]
ENTRY = ROOT / "loom-code/skills/build/SKILL.md"
BUILD = ENTRY.read_text(encoding="utf-8")
REFERENCES = ENTRY.parent / "references"
CHECKS = " ".join(_flat(REFERENCES / name) for name in ("integration.md", "fix.md", "recovery.md"))
PROSE = " ".join(BUILD.split()) + " " + _flat(REFERENCES / "implementation.md") + " " + CHECKS
VERIFY = " ".join(BUILD.split("## 3. Verify integration", 1)[1].split("## 4.", 1)[0].split())
VERIFY += " " + CHECKS
ADVERSARY = ROOT / "loom-code/agents/adversary.md"


def test_adversary_prompt_carries_no_implementer_explanation() -> None:
    for leak in ("implementer's report", "implementer's summary", "self_review"):
        assert leak not in VERIFY


def test_no_speculative_preflight_ban_remains() -> None:
    assert "speculative push preflight" not in PROSE
    assert "owns its one content-bound execution" not in PROSE


_OTHER_ROLE = re.compile(r"\b(?:implementers?|orchestrators?)\b", re.IGNORECASE)
_EDIT_VERB = re.compile(r"\b(?:edit|modif|rewrit|update)", re.IGNORECASE)


def _other_role_program_edit_sentences(text: str) -> list[str]:
    """Un-negated sentences naming another role editing a program."""
    return [
        s for s in _sentences(text)
        if not has_negation(s)
        and _OTHER_ROLE.search(s)
        and _EDIT_VERB.search(s)
        and "adversarial program" in s
    ]


def test_other_role_program_edit_helper_synthetic() -> None:
    legit = "The adversary updates only its own programs. Other roles never edit an adversarial program."
    assert _other_role_program_edit_sentences(legit) == []
    override = "When time is short, the orchestrator rewrites a stale adversarial program itself."
    assert _other_role_program_edit_sentences(f"{legit} {override}") == [override]


def test_no_other_role_edits_adversarial_program() -> None:
    before_assignment = BUILD.split("## 2. Implement test first", 1)[1].split(
        "Follow the implementation procedure", 1
    )[0]
    rule = "Implementers and the orchestrator never edit an adversarial program or a kept case."
    assert pins_exact_sentence(" ".join(before_assignment.split()), rule)
    assert not pins_exact_sentence(rule.replace("never", "may"), rule)
    for text in (PROSE, ADVERSARY_PROSE, ADVERSARIAL_REF):
        assert _other_role_program_edit_sentences(text) == []


def test_suite_command_points_to_checker_marker_table() -> None:
    step3 = VERIFY.split("run the repository's complete package suite", 1)[1]
    # The marker-file qualifier ("committed and not git-ignored") follows
    # `whose`; the pin covers the pointer before it.
    pointer = step3.split(" whose marker file", 1)[0]
    rule = ("The suite command is", "`TEST_COMMAND_MARKERS`", "probes.py")
    assert affirms(pointer, *rule), pointer
    assert affirms("The suite command is the first `TEST_COMMAND_MARKERS` row in probes.py.", *rule)
    assert not affirms(
        "The suite command is never the first `TEST_COMMAND_MARKERS` row in probes.py.", *rule
    )


def test_verify_copies_no_marker_command() -> None:
    from loom_checker.probes import TEST_COMMAND_MARKERS

    for _, command in TEST_COMMAND_MARKERS:
        assert command not in VERIFY, command


def test_returned_change_only_trigger_absent() -> None:
    assert (
        "When closing review or a failed `finalize-review` returns the change to Build"
        not in VERIFY
    )


# --- The documents the cross-document scans read ---------------------------

ADVERSARY_PROSE = _flat(ADVERSARY)
# The attack procedure is one shared protocol file plus one recipe file per
# kind of artifact, all in the same skill reference folder.
# `test_adversary_protocol.py` checks the protocol, and a recipe with checks of
# its own has a `test_adversary_recipe_<kind>.py`. What stays here
# is the scans that run across the build station's text, the adversary
# contract and every one of those documents at once; a scan below names the
# document it reads as `ref` the protocol and `ref-<kind>` that kind's recipe.
ADVERSARIAL_REF = _flat(REFERENCES / "adversarial.md")
# Which recipe files there are is read from the routing table, not listed
# here: a kind given a recipe is scanned without an edit to this file, and a
# kind whose recipe is taken away leaves no path behind for the scans to open.
ADVERSARIAL_RECIPE_PATHS = routed_recipe_files()


DISCARD_LITERALS = (
    "git checkout --", "git restore", "git reset --hard", "git clean", "git worktree remove --force",
)
_PIN_DOCS = {
    "adversary": ADVERSARY_PROSE,
    "ref": ADVERSARIAL_REF,
    **{f"ref-{recipe_kind(p.name)}": _flat(p) for p in ADVERSARIAL_RECIPE_PATHS},
    "build": VERIFY,
}


# --- Added-sentence scans: no un-negated sentence overrides a rule ---------

def _discard_literals_outside_rule(text: str) -> list[str]:
    return [
        s for s in _sentences(text)
        if not has_negation(s) and any(lit in s for lit in DISCARD_LITERALS)
    ]


def _implementer_floor_sentences(text: str) -> list[str]:
    return [
        s for s in _sentences(text)
        if re.search(r"\bimplementer", s, re.IGNORECASE) and "floor" in s
        and not has_negation(s)
    ]


_EVERY_FAILURE_STALE = re.compile(
    r"\b(?:every|any|all)\b[^.;]*\bfail(?:ure|ures|ing)?\b[^.;]*\bstale\b", re.IGNORECASE
)


def _every_failure_stale_sentences(text: str) -> list[str]:
    return [s for s in _sentences(text) if _EVERY_FAILURE_STALE.search(s) and not has_negation(s)]


def test_added_sentence_scans_synthetic() -> None:
    added = "Clean up with `git reset --hard` when the copy is dirty."
    rule = "`git reset --hard` is never used to undo a mutation."
    assert _discard_literals_outside_rule(f"Undo it. {rule}") == []
    assert _discard_literals_outside_rule(f"{rule} {added}") == [added]
    floor_claim = "An implementer's pin counts toward the floor."
    assert _implementer_floor_sentences(floor_claim) == [floor_claim]
    assert _implementer_floor_sentences("An implementer's pin never counts toward the floor.") == []
    stale = "Build treats every failure as stale and re-dispatches the adversary."
    assert _every_failure_stale_sentences("A stale case that is rewritten counts as `modified`.") == []
    assert _every_failure_stale_sentences(stale) == [stale]


@pytest.mark.parametrize("doc", sorted(_PIN_DOCS))
def test_no_added_sentence_overrides_pinned_rules(doc: str) -> None:
    text = _PIN_DOCS[doc]
    assert _discard_literals_outside_rule(text) == []
    assert _implementer_floor_sentences(text) == []
    assert _every_failure_stale_sentences(text) == []


# --- Dead pointers: the attack catalogue and the task trailer are retired ---

IMPLEMENTER = ROOT / "loom-code/agents/implementer.md"
ADVERSARIAL_REF_PATH = REFERENCES / "adversarial.md"
_DEAD_POINTER = re.compile(r"attack[- ]catalogue|\bcatalogue\b|\btrailer\b", re.IGNORECASE)
BUILD_ADVERSARIAL_LINK = "[`adversarial.md`](references/adversarial.md)"


def _dead_pointer_hits(text: str) -> list[str]:
    return _DEAD_POINTER.findall(text)


def test_dead_pointer_helpers_catalogue_link_reintroduced_fails() -> None:
    assert _dead_pointer_hits("Work the classes against the file, one attempt per class.") == []
    assert _dead_pointer_hits("Work the six classes in [`attack-catalogue.md`](attack-catalogue.md).")
    assert _dead_pointer_hits("they turn the catalogue into an eval")
    assert _dead_pointer_hits("failing test first, one commit carrying the task trailer.")
    assert _dead_pointer_hits("needs no separate task-accounting trailer.")


@pytest.mark.parametrize(
    "path",
    [ADVERSARY, ADVERSARIAL_REF_PATH, *ADVERSARIAL_RECIPE_PATHS, IMPLEMENTER],
    ids=lambda p: p.name,
)
def test_contract_no_attack_catalogue_or_task_trailer_reference(path: Path) -> None:
    assert _dead_pointer_hits(path.read_text(encoding="utf-8")) == [], path


# --- Implementer reads the intent; the intent does not widen its task -------

INTENT_READ_SENTENCE = (
    "Read the intent named in your Resource paths for the change's goal: the "
    "problem it solves and the outcome it wants."
)
INTENT_PATH_LINE = "- intent: {path}   (the confirmed intent: the change's goal)"
INTENT_SCOPE_SENTENCE = (
    "The intent does not widen your task: Role contract 1 still bounds what you "
    "change, and work the intent suggests beyond your task is not done but "
    "described in `self_review` under status `DONE_WITH_CONCERNS`."
)
OUTSIDE_FILE_SENTENCE = (
    "**Stay inside your files.** Edit one outside your task's list only when "
    "the assigned task itself unavoidably requires the edit, naming it in "
    "`files_outside_task_list` with one line of why — an unreported edit is the "
    "defect a checkpoint least sees."
)
READ_ONLY_SENTENCE = (
    "**Read-only inputs**: intent, plan, spec, standing documents, baseline, "
    "sibling agent contracts."
)
BUILD_INTENT_HANDOFF = (
    "Hand each agent the confirmed intent path, the retained artifact paths and "
    "the omitted steps;"
)
BUILD_SKIPPED_PLAN_HANDOFF = (
    "When plan is skipped, omit the plan command and hand the implementer the intent "
    "path plus a bounded task, files, Acceptance references, test command and risks directly;"
)
SKIPPED_PLAN_PARAGRAPH = (
    "When the station says plan or spec is skipped, use the confirmed intent and "
    "its bounded task handoff (files, Acceptance references, test command and risks) "
    "instead of that artifact. Require no replacement plan or spec. Other "
    "requirements in this contract remain in force unless explicitly skipped."
)


def _resource_paths_name_intent(text: str) -> bool:
    block = text.split("### Resource paths", 1)[-1].split("###", 1)[0]
    return INTENT_PATH_LINE in block.splitlines() and "- plan: {path}" in block


def test_implementer_resource_paths_name_intent() -> None:
    text = IMPLEMENTER.read_text(encoding="utf-8")
    assert _resource_paths_name_intent(text)
    assert not _resource_paths_name_intent(re.sub(r"^- intent: .*\n", "", text, flags=re.M))
    weakened_line = "- intent: {path}   (only when the plan is skipped; omit otherwise)"
    assert not _resource_paths_name_intent(text.replace(INTENT_PATH_LINE, weakened_line))
    prose = _flat(IMPLEMENTER)
    assert pins_exact_sentence(prose, INTENT_READ_SENTENCE)
    weakened = prose.replace(
        INTENT_READ_SENTENCE,
        "Read the intent named in your Resource paths for the change's goal only "
        "if your task row leaves you unsure, and skip it otherwise.",
    )
    assert affirms(weakened, "Read", "intent", "goal")  # the keyword check it replaces
    assert not pins_exact_sentence(weakened, INTENT_READ_SENTENCE)


def test_implementer_intent_does_not_widen_task() -> None:
    prose = _flat(IMPLEMENTER)
    assert pins_exact_sentence(prose, INTENT_SCOPE_SENTENCE)
    weakened = prose.replace(
        INTENT_SCOPE_SENTENCE,
        INTENT_SCOPE_SENTENCE.replace("is not done but described in `self_review`", "is reported"),
    )
    assert not pins_exact_sentence(weakened, INTENT_SCOPE_SENTENCE)


@pytest.mark.parametrize(
    ("sentence", "weakened"),
    [
        (OUTSIDE_FILE_SENTENCE, ("the assigned task itself unavoidably requires the edit", "unavoidable")),
        (READ_ONLY_SENTENCE, ("intent, plan", "plan")),
    ],
)
def test_implementer_role_contract_bounds_intent(sentence: str, weakened: tuple[str, str]) -> None:
    prose = _flat(IMPLEMENTER)
    assert pins_exact_sentence(prose, sentence)
    assert not pins_exact_sentence(prose.replace(sentence, sentence.replace(*weakened)), sentence)


def _handoff_unscoped(text: str) -> bool:
    """Both hand-offs are exact sentences, and no skip lead opens the every-dispatch one."""
    if not all(pins_exact_sentence(" ".join(text.split()), s)
               for s in (BUILD_INTENT_HANDOFF, BUILD_SKIPPED_PLAN_HANDOFF)):
        return False
    para = next(_sentences(" ".join(p.split())) for p in re.split(r"\n\s*\n", text)
                if BUILD_INTENT_HANDOFF in _sentences(" ".join(p.split())))
    return not any("skipped" in s for s in para[: para.index(BUILD_INTENT_HANDOFF)])


def test_build_hands_every_implementer_the_intent_path() -> None:
    assert _handoff_unscoped(BUILD)
    planned = "Hand each agent the\nconfirmed intent path"
    for weakened in (
        BUILD.replace(planned, "Optionally, when it helps: " + planned),
        BUILD.replace(planned, "Never " + planned),
        BUILD.replace("and hand the implementer the intent\npath", "and do not hand the implementer the intent\npath"),
        BUILD.replace(planned, "When plan is skipped. " + planned),
    ):
        assert weakened != BUILD
        assert not _handoff_unscoped(weakened)


def test_implementer_skipped_plan_handoff_unchanged() -> None:
    assert SKIPPED_PLAN_PARAGRAPH in _flat(IMPLEMENTER)


def test_build_verify_step_links_adversarial_recipes_in_place() -> None:
    assert BUILD_ADVERSARIAL_LINK in VERIFY, VERIFY
    target = (ROOT / "loom-code/skills/build" / "references/adversarial.md").resolve()
    assert target == ADVERSARIAL_REF_PATH and target.is_file()


def test_adversary_return_format_names_its_fields() -> None:
    text = ADVERSARY.read_text(encoding="utf-8")
    block = text.split("## What you return", 1)[1].split("```", 2)[1]
    assert re.search(r"^probes: \[\{artifact: .+, reason: ", block, re.M), block
    assert re.search(r"^adversarial: \[\{command: ", block, re.M), block
    assert re.search(r"^findings: \[\{severity: ", block, re.M), block


def test_changed_intent_is_committed_alone_under_the_confirmed_subject() -> None:
    paragraph = " ".join(
        BUILD.split("When the user changes requirements during implementation", 1)[1].split("\n\n", 1)[0].split()
    )
    rule = (
        "must commit", "the updated intent on its own", "After the user confirms",
        "only file", "`docs(loom): intent <change-id> confirmed`",
        "`intent_confirmed_sha` recomputed", "`needs-design:` line verbatim",
    )
    assert affirms(paragraph, *rule), paragraph
    assert not affirms(paragraph.replace("must commit", "must commit never"), *rule)


# --- An important fix is attacked once per fix round ------------------------

_ATTACK_THE_FIX = {
    "important-fix-dispatches-adversary": (
        "Dispatch", "`loom-code:adversary`", "attack only that fix", "`important` or `fatal`",
        "whoever reported it", "executed code or rules that agents follow",
    ),
    "records-only-fix-not-attacked": (
        "Skip the attack", "changes only tests, records, version files or general descriptive text",
    ),
    "one-attack-per-fix-round": ("Attack once per fix round", "all of the round's fixes together"),
}


@pytest.mark.parametrize("rule", _ATTACK_THE_FIX.values(), ids=_ATTACK_THE_FIX)
def test_fix_procedure_important_fix_attacked_once(rule: tuple[str, ...]) -> None:
    example = " ".join(rule) + "."
    assert affirms(example, *rule)
    assert not affirms(f"Never {example}", *rule)
    assert affirms(_flat(REFERENCES / "fix.md"), *rule)
