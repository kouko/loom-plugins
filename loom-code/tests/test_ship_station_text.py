# concern: Sandbox recovery must retain evidence, operation consent, one retry, and denial boundaries.
"""Ship station text: headings, absences and gate-marker placement.

The wording of ship's rules is read by closing review; what stays here is
structure (section headings, gate regions), absences, and the publish
refusal premise recomputed from `publish.py`.
"""
from __future__ import annotations

import ast
import re
import shutil
from pathlib import Path

import pytest

from loom_checker.rule_checks.publish import CONTEXTUAL_PR_HEADINGS
from prose_pin import affirms, has_negation, split_sentences

SHIP = Path(__file__).resolve().parents[1] / "skills" / "ship" / "SKILL.md"


def _result_message() -> str:
    return (SHIP.parent / "references/result-message.md").read_text(encoding="utf-8")


def _routes(skill, heading="Recovery procedures"):
    entry = (skill / "SKILL.md").read_text(encoding="utf-8")
    assert f"## {heading}\n" in entry
    section = entry.split(f"## {heading}\n", 1)[1].split("\n## ", 1)[0]
    rows = re.findall(r"^\| ([\w-]+) \| ([^|]+) \| \[[^\]]+\]\((references/[^)]+)\) \|$",
                      section, re.M)
    assert len({key for key, _, _ in rows}) == len(rows), "duplicate procedure key"
    return {key: (trigger.strip(), path) for key, trigger, path in rows}


def _procedure(key):
    _, path = _routes(SHIP.parent, "Ship procedures")[key]
    return (SHIP.parent / path).read_text(encoding="utf-8")


def test_ship_routes_operations_separately():
    routes = _routes(SHIP.parent, "Ship procedures")
    assert {"draft", "open", "ci", "land", "delivery"} <= routes.keys()
    assert len({path for _, path in routes.values()}) == len(routes)
    for key in ("ci", "land"):
        assert "## Risks and rollback" not in _procedure(key)
    ci = " ".join(_procedure("ci").split())
    for verb, literal, context in (
        ("use", "read-only `delivery`", "standalone CI lookup"),
        ("Limit", "continuous polling", "active PR-opening process"),
    ):
        sample = f"{verb} {literal} {context}."
        assert affirms(sample, verb, literal, context)
        assert not affirms(f"Never {sample}", verb, literal, context)
        assert affirms(ci, verb, literal, context)
    assert "Observation belongs only to the active PR-opening process" not in ci
    assert "--repair delivery --goal published" in _procedure("delivery")


def _validate_recovery_layout(skill, tests=None):
    routes = _routes(skill)
    assert routes, "recovery procedures need direct routes"
    paths = {path for _, path in routes.values()}
    assert len(paths) == len(routes), "each recovery owns its procedure"
    assert paths == {str(p.relative_to(skill)) for p in (skill / "references").glob("*-recovery.md")}
    if tests is not None:
        for test in tests.glob("test_ship_*_recovery.py"):
            key = test.name.removeprefix("test_ship_").removesuffix("_recovery.py")
            assert key in routes, f"orphan procedure test: {test.name}"
    documents = {"SKILL.md": (skill / "SKILL.md").read_text(encoding="utf-8")}
    for _, path in routes.values():
        documents[path] = (skill / path).read_text(encoding="utf-8")
    for owner, text in documents.items():
        for target in re.findall(r"\]\(([^)]+)\)", text):
            if "://" not in target:
                assert (skill / owner).parent.joinpath(target).is_file(), target
        if owner == "SKILL.md":
            continue
        for sentence in split_sentences(" ".join(text.split())):
            if len(sentence.split()) >= 6 and re.search(r"\b(never|must|only|do not)\b", sentence, re.I):
                for other, other_text in documents.items():
                    if other != owner:
                        assert sentence not in " ".join(other_text.split()), (owner, other, sentence)
    return routes


def test_ship_recovery_change_is_confined_to_its_procedure(tmp_path):
    skill = tmp_path / "ship"
    shutil.copytree(SHIP.parent, skill)
    routes = _validate_recovery_layout(skill)
    before = {p.relative_to(skill): p.read_bytes() for p in skill.rglob("*") if p.is_file()}
    _, (_, path) = next(iter(routes.items()))
    procedure = skill / path
    with procedure.open("a", encoding="utf-8") as stream:
        stream.write("\nNever retry a newly denied operation through this recovery.\n")
    _validate_recovery_layout(skill)
    changed = {p.relative_to(skill) for p in skill.rglob("*") if p.is_file()
               and p.read_bytes() != before[p.relative_to(skill)]}
    assert changed == {Path(path)}


def test_ship_recovery_add_is_one_file_and_one_route(tmp_path):
    skill = tmp_path / "ship"
    shutil.copytree(SHIP.parent, skill)
    _validate_recovery_layout(skill)
    before = {p.relative_to(skill): p.read_bytes() for p in skill.rglob("*") if p.is_file()}
    resource = skill / "references/interruption-recovery.md"
    resource.write_text("Resume an interrupted local observation without sending data.\n", encoding="utf-8")
    entry = skill / "SKILL.md"
    text = entry.read_text(encoding="utf-8")
    boundary = text.index("\n## ", text.index("## Recovery procedures\n") + 1)
    row = "| interruption | An interrupted observation | [Procedure](references/interruption-recovery.md) |\n"
    entry.write_text(text[:boundary].rstrip() + "\n" + row + "\n" + text[boundary:], encoding="utf-8")
    routes = _validate_recovery_layout(skill)
    assert routes["interruption"][1] == "references/interruption-recovery.md"
    assert {p.relative_to(skill) for p in skill.rglob("*") if p.is_file()} - set(before) == {resource.relative_to(skill)}
    assert all((skill / name).read_bytes() == content for name, content in before.items() if name != Path("SKILL.md"))


def test_ship_recovery_remove_leaves_no_live_reference(tmp_path):
    skill = tmp_path / "ship"
    shutil.copytree(SHIP.parent, skill)
    tests = tmp_path / "tests"
    tests.mkdir()
    for source in Path(__file__).parent.glob("test_ship_*_recovery.py"):
        shutil.copy2(source, tests / source.name)
    key, (_, path) = next(iter(_validate_recovery_layout(skill, tests).items()))
    own_test = tests / f"test_ship_{key}_recovery.py"
    test_bytes = own_test.read_bytes() if own_test.exists() else None
    if own_test.exists():
        own_test.unlink()
    (skill / path).unlink()
    entry = skill / "SKILL.md"
    entry.write_text("".join(line for line in entry.read_text(encoding="utf-8").splitlines(True)
                             if not line.startswith(f"| {key} |")), encoding="utf-8")
    _validate_recovery_layout(skill, tests)
    for document in skill.rglob("*.md"):
        assert Path(path).name not in document.read_text(encoding="utf-8")
    if test_bytes is not None:
        own_test.write_bytes(test_bytes)
        with pytest.raises(AssertionError):
            _validate_recovery_layout(skill, tests)
        own_test.unlink()
    with entry.open("a", encoding="utf-8") as stream:
        stream.write(f"\n[Stale procedure]({path})\n")
    with pytest.raises(AssertionError):
        _validate_recovery_layout(skill)


def test_ship_recovery_rules_stay_with_their_owner(tmp_path):
    skill = tmp_path / "ship"
    shutil.copytree(SHIP.parent, skill)
    routes = _validate_recovery_layout(skill)
    # Frozen original Ship obligation, not a rule inferred from the candidate.
    rule = ("Never substitute raw Git push or GitHub CLI "
            "PR-opening/merge commands, alter credentials, or bypass a denial.")
    owners = [path for _, path in routes.values()
              if rule in " ".join((skill / path).read_text(encoding="utf-8").split())]
    assert len(owners) == 1
    sibling = next(path for _, path in routes.values() if path != owners[0])
    for target in (skill / "SKILL.md", skill / sibling):
        pristine = target.read_text(encoding="utf-8")
        target.write_text(pristine + "\n" + rule + "\n", encoding="utf-8")
        assert target.read_text(encoding="utf-8") != pristine
        with pytest.raises(AssertionError):
            _validate_recovery_layout(skill)
        target.write_text(pristine, encoding="utf-8")


def _recovery_text(skill, key):
    return (skill / _routes(skill)[key][1]).read_text(encoding="utf-8")


def _ship_text() -> str:
    text = SHIP.read_text(encoding="utf-8")
    return "\n".join([text] + [(SHIP.parent / path).read_text(encoding="utf-8")
                              for path in re.findall(r"\]\((references/[^)]+)\)", text)])


# ship-text-calls-open-pr (A5 positive) / no-station-text-runs-publish-subcommand (A5 negative)
def test_ship_text_calls_open_pr_not_publish() -> None:
    text = _ship_text()
    assert "--repair open-pr --intent" in text
    assert "--repair open-pr --confirm-authorized" in text
    assert "--repair publish" not in text
    assert not re.search(r"^## \d\. Publish", text, re.M)


# A1, A4, A5, A6: the one result format, in the order the agent works
def test_result_message_gathers_from_git_then_writes_the_parts_in_order() -> None:
    assert "](references/result-message.md)" in SHIP.read_text(encoding="utf-8")
    prose = " ".join(_result_message().split())
    parts = ("## Gather", "--name-status", "Compare", "## Write", "**Conclusion.**", "**Purpose.**",
             "**Before and after.**", "**How it works.**", "**Actual files.**",
             "**Completion conditions.**", "**Before merging.**", "**What yes means.**")
    places = [prose.index(part) for part in parts]
    assert places == sorted(places)
    flow = ("explain", "complete logic from start to end", "every branch with its condition")
    assert affirms(prose, *flow)
    assert not affirms(prose.replace("explain the complete", "do not explain the complete"), *flow)
    assert "The before/after comparison never replaces this." in prose
    assert "...HEAD" in prose and " -M " in prose
    assert affirms(prose, "Mark", "difference from the confirmed behaviour",
                   "behaviour the confirmation left out")
    assert affirms(prose, "Mark", "difference from the expected list", "reason")
    assert affirms(prose, "confirmed is", "Proposed outcome, Acceptance, Constraints and Out of scope")
    assert affirms(prose, "When `docs/loom/<change-id>/spec.md` exists, read it", "Requirements and UI flows",
                   "carried details", "user-decided Design decision lines")
    assert ("An agent-decided line is not something the user confirmed, but behaviour in the "
            "confirmed Requirements or UI flows counts as confirmed even when an agent-decided "
            "line also covers it.") in prose
    assert affirms(prose, "include", "user-decided lines in the plan's Risks")
    assert affirms(prose, "Include", "later requirement change by the user")
    assert ("The message accounts for every path it prints, both paths of a rename included, "
            "and for no other.") in prose
    assert ("no list was confirmed and mark only the file changes that break a Constraint "
            "or enter Out of scope.") in prose
    assert affirms(prose, "list", "findings left unfixed", "attestation", "reviewers' results",
                   "PR body", "commit messages")
    conditions = prose.split("**Completion conditions.**", 1)[1].split("**Before merging.**", 1)[0]
    assert "Without an acceptance test report, still give each result" in conditions
    assert "there was no independent acceptance test" in conditions


# A4 of 2026-12-29: untested changed code and older defects reach the user's message
def test_before_merging_lists_untested_code_and_older_problems() -> None:
    part = " ".join(_result_message().split()).split("**Before merging.**", 1)[1].split("**What yes means.**", 1)[0]
    # A section title is a name, so its "no" is not a negation of the rule.
    part = part.replace('"Changed code that no test runs"', "<untested>")
    rules = (
        (("also list", "every item under <untested>", "the reason the report gives"),
         "also list", "do not list"),
        (("at most the three most important", '"Problems that were there before this change"',
          "how many more the report lists"), "at most the three most important", "the"),
        (("Omit", "either list when its section reports nothing"), "Omit either", "Never omit either"),
        (("accepted the merge in advance", "the final report after the merge carries both"),
         "carries both", "does not carry both"),
    )
    for rule, stated, hostile in rules:
        assert affirms(part, *rule), rule
        assert not affirms(part.replace(stated, hostile), *rule), hostile
    assert "The lists add no stop and no question." in part


# A7, A8: three users of that format, each stating its rules before the step that needs them
def test_ship_procedures_use_the_result_format_in_working_order() -> None:
    order = {
        "land": ("A close-out request is", "](result-message.md)", "merge checkpoint",
                 "add `--keep-worktree`", "--repair land --accepted-by"),
        "close-out": ("](result-message.md)", "### When verification or land refuses",
                      "### Obstacles", "1. **Commit**", "gather the final report's content",
                      "adding `--close-out`", "### Final report", "parts 2 to 7"),
        "draft": ("](result-message.md)", "Use a Markdown table", "Mermaid", "## Context",
                  "deterministic secrets scan"),
    }
    for key, marks in order.items():
        prose = " ".join(_procedure(key).split())
        places = [prose.index(mark) for mark in marks]
        assert places == sorted(places), key
    report = " ".join(_procedure("close-out").split("### Final report", 1)[1].split())
    assert "The report asks no acceptance question." in report
    shown = "an acceptance question already showed them for the content being merged"
    assert f"unless {shown}" in report
    assert f"only when {shown}" in " ".join(_result_message().split())
    draft = _procedure("draft")
    assert affirms(" ".join(draft.split()), "use its parts 2 to 5", "headings below name them")
    model = ("Copy", "`Reviewer model:` line", "unchanged", "under Verification", "own bare line")
    prose = " ".join(draft.split())
    assert affirms(prose, *model)
    assert not affirms(prose.replace("Copy each", "Never copy each"), *model)
    bodies = dict(re.findall(r"^## (.+)\n<([^>]+)>", draft, re.M))
    assert "the actual-files table" in bodies["Implementation"]
    assert "before and after, then how it works" in bodies["Behaviour change"]
    sections = re.findall(r"^## (?!2\.)(.+)$", draft, re.M)
    assert tuple(sections) == CONTEXTUAL_PR_HEADINGS


# ship-text-separates-authorization-from-acceptance
def test_ship_text_separates_authorization_from_acceptance() -> None:
    text = _ship_text()
    assert not re.search(r"^## 1\. Confirm acceptance$", text, re.M)
    assert re.search(r"^## 1\. Confirm PR-opening authorization$", text, re.M)


# ship-text-has-no-direct-gh-pr-merge (A1 negative)
def test_ship_text_has_no_direct_gh_pr_merge() -> None:
    flat = " ".join(_ship_text().split())
    assert not re.search(r"gh pr merge\s+[<0-9-]", flat), "no gh pr merge command form"
    for sentence in re.split(r"(?<=[.!?])\s+", flat):
        if "gh pr merge" in sentence:
            assert has_negation(sentence), f"affirmative merge instruction: {sentence}"
            clause = next(c for c in re.split(r"[:;,]", sentence) if "gh pr merge" in c)
            assert has_negation(clause), f"`gh pr merge` clause is affirmative: {sentence}"


GATE_OPEN_RE = re.compile(r"<!--\s*gate:\s*[A-Za-z0-9._-]+\s*-->")
GATE_CLOSE = "<!-- /gate -->"
NO_HANDOVER = "hand a refused PR-opening command to the user to run"


def _gate_regions(text: str) -> list[tuple[int, int]]:
    """Offsets of every `<!-- gate: id -->` ... `<!-- /gate -->` span."""
    regions = []
    for match in GATE_OPEN_RE.finditer(text):
        close = text.find(GATE_CLOSE, match.end())
        end = len(text) if close == -1 else close + len(GATE_CLOSE)
        regions.append((match.start(), end))
    return regions


def _occurrences(text: str, rule: str) -> list[int]:
    """Offsets of every occurrence of `rule`, not just the first."""
    return [match.start() for match in re.finditer(re.escape(rule), text)]


def _gate_marked_occurrences(text: str, rule: str) -> list[int]:
    """Offsets of the occurrences of `rule` that sit inside a gate region.

    A document can carry the rule twice -- advisory in one section, gate-marked
    in another -- so a single offset is not evidence about the document.
    """
    regions = _gate_regions(text)
    return [index for index in _occurrences(text, rule)
            if any(start <= index < end for start, end in regions)]


# ship-prose-rule-is-not-marked-as-a-gate (A3 negative)
def test_ship_prose_rule_is_not_marked_as_a_gate() -> None:
    text = _ship_text()
    assert _gate_marked_occurrences(text, NO_HANDOVER) == [], (
        "PRINCIPLES.md forbids prose-only gates: every copy of the no-handover "
        "rule is advisory prose, and the enforceable carrier is the checker's "
        "missing-attestation refusal string"
    )


# The module that emits the publication refusals ship §3 speaks about, read as
# source rather than imported: what the test needs is which reasons reach
# `report()` as a bare literal, and that is a fact about the call sites.
PUBLISH_HANDLER = (
    Path(__file__).resolve().parents[1]
    / "scripts" / "loom_checker" / "command_handlers" / "publish.py"
)


def _bare_attestation_refusals() -> list[str]:
    """Every `publish.preconditions` reason `publish` emits as a plain string.

    `_publish_block(reason, err)` is `report([("publish.preconditions", reason)])`,
    so a call whose first argument is a string constant is a refusal whose
    whole text is that constant: nothing appends a remedy to it. A call that
    passes a name (`origin_error`) is not counted -- what that name holds is
    not decidable here.
    """
    tree = ast.parse(PUBLISH_HANDLER.read_text(encoding="utf-8"))
    return [
        node.args[0].value
        for node in ast.walk(tree)
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name)
        and node.func.id == "_publish_block"
        and node.args
        and isinstance(node.args[0], ast.Constant)
        and isinstance(node.args[0].value, str)
    ]


# ship-prose-covers-the-refusals-that-name-no-remedy (A3 positive)
def test_ship_prose_covers_the_refusals_that_name_no_remedy() -> None:
    """The station may only promise a remedy where the checker names one.

    The premise is recomputed, not remembered: `publish` emits
    `publish.preconditions` refusals whose whole text is a string constant, with
    no remedy appended -- `literal origin is not a
    supported GitHub repository URL` is the one the acceptance tester hit. An
    agent that met one of those and read an unconditional "take the remedy
    that refusal names" had nothing to take and nothing it was allowed to do,
    which is the state this change exists to eliminate.

    Were every refusal later given a remedy, the premise assertion fails here
    rather than leaving the station quietly over-scoped in the other
    direction.
    """
    bare = _bare_attestation_refusals()
    assert bare, (
        "premise: `publish` emits no bare-literal attestation refusal, so "
        "every refusal may name a remedy and ship 3 could promise one outright"
    )


TWO_COPY_DOC = (
    "## 3. Publish once\n\nDo not " + NO_HANDOVER + ".\n\n"
    "## 4. Refuse\n\n"
    "<!-- gate: ship.no-handover -->\n"
    "Refuse the publication unless the agent did not " + NO_HANDOVER + ".\n"
    "<!-- /gate -->\n"
)


def test_gate_marked_locator_sees_a_second_gate_marked_copy() -> None:
    """The ship station carries no gate marker today, so the assertion above
    holds under any locator -- including one that inspects a single offset.
    Exercise the locator on the document that separates them: the advisory
    sentence in one section, the same rule gate-marked in a later one."""
    assert len(_occurrences(TWO_COPY_DOC, NO_HANDOVER)) == 2
    assert _gate_marked_occurrences(TWO_COPY_DOC, NO_HANDOVER) == [
        _occurrences(TWO_COPY_DOC, NO_HANDOVER)[1]
    ]


# ship-setup-consent-in-consequence-form (round-1 review)
def test_ship_asks_setup_consent_in_consequence_form() -> None:
    text = _ship_text()
    assert _gate_marked_occurrences(text, "consequence form") == [], (
        "a new prose gate would raise the net mechanism count; the consent rule is guidance"
    )


def test_delivery_runtime_mechanisms_are_registered() -> None:
    import sys
    sys.path.insert(0, str(SHIP.parents[2] / "scripts"))
    import check_mechanisms as cm
    repo = SHIP.parents[3]
    computed = cm.recompute_all(repo)
    registered = {m["id"] for m in cm.load_mechanisms(repo)}
    expected = {"Stop::loom-python", "Stop::loom-python@codex",
                "delivery.observed", "action:delivery", "action:native-git-protection"}
    assert expected <= set().union(*computed.values())
    assert expected <= registered
