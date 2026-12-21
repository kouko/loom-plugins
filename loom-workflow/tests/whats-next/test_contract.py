from pathlib import Path
import hashlib
import json
import re


WORKFLOW = Path(__file__).resolve().parents[2]
SKILL = WORKFLOW / "skills" / "whats-next" / "SKILL.md"
CASES = Path(__file__).resolve().parent
# Entries frozen before the pre-completion moment was added, hashed as
# json.dumps(entries, ensure_ascii=False) of the committed files at that point.
FROZEN = {
    "trigger_queries.json": (
        "queries", 24,
        "d0564a9633c6a988cfcc09e2ce2f11771a089fe36528ad9d37feda534a3da518",
    ),
    "behavior_cases.json": (
        "cases", 12,
        "f98caa04db7f3b714dd5aab0aecf449274b853080546f46d0946dcfdc13a2c4f",
    ),
}
NEGATION = re.compile(r"\b(?:not|never|no|nothing|without|neither|nor)\b|n't", re.I)


def _added(name):
    """Return the entries after the frozen ones, once those are proven unchanged."""
    key, count, digest = FROZEN[name]
    entries = json.loads((CASES / name).read_text(encoding="utf-8"))[key]
    frozen = json.dumps(entries[:count], ensure_ascii=False).encode()
    assert hashlib.sha256(frozen).hexdigest() == digest, f"{name}: frozen entries changed"
    return entries[count:]


def _affirms(text, verb, literal):
    """True when one un-negated sentence states `verb` before `literal`."""
    for sentence in re.split(r"(?<=[.;:])\s+", " ".join(text.split())):
        before, found, _ = sentence.partition(literal)
        if found and verb in before and not NEGATION.search(sentence):
            return True
    return False


def _section(text, heading):
    return text.split(f"\n## {heading}\n", 1)[1].split("\n## ", 1)[0]


def test_skill_is_discoverable_and_self_contained():
    text = SKILL.read_text()
    assert re.search(r"^name: whats-next$", text, re.M)
    assert re.search(r"^user-invocable: true$", text, re.M)
    router = (WORKFLOW / "skills/using-loom-workflow/SKILL.md").read_text()
    assert "[whats-next](../whats-next/SKILL.md)" in router
    assert not list(SKILL.parent.glob("*/**/*"))
    for target in re.findall(r"\]\(([^)]+)\)", text):
        if not target.startswith("https://"):
            assert (SKILL.parent / target).exists()


def test_affirmation_check_rejects_a_negated_sentence():
    assert _affirms("Here, defer to the station.", "defer to", "the station")
    assert not _affirms("Here, do not defer to the station.", "defer to", "the station")


def test_trigger_corpus_adds_pre_completion_queries_after_the_frozen_ones():
    added = _added("trigger_queries.json")
    positives = {query["language"] for query in added if query["expected_select"]}
    assert positives == {"en", "zh", "ja"}
    assert sum(not query["expected_select"] for query in added) >= 3
    ids = [query["id"] for query in added]
    assert len(ids) == len(set(ids))


def test_behavior_cases_add_completion_report_and_station_cases():
    added = {case["focus"]: case for case in _added("behavior_cases.json")}
    assert {"disclosed-checks", "unbacked-completion", "station-owned-completion"} <= set(added)
    for case in added.values():
        assert case["visible_state"] and case["prompt"] and case["expected_criteria"]


def test_pre_completion_checks_cover_each_artifact_type_inline():
    text = SKILL.read_text(encoding="utf-8")
    description = text.split("\n---\n", 1)[0]
    assert _affirms(description, "Use for", "outside a Loom change")
    section = _section(text, "Before claiming completion")
    rows = [line.split("|")[1].strip().lower() for line in section.splitlines()
            if line.startswith("|") and not line.startswith("|---")][1:]
    assert len(rows) == 5
    for row, artifact in zip(rows, ("code", "document", "config", "data", "prompt")):
        assert row.startswith(artifact), row
    assert _affirms(section, "defer to", "station's own verification")
    assert "<!-- gate:" not in text
    assert sorted(path.name for path in SKILL.parent.iterdir()) == [
        "README.ja.md", "README.md", "README.zh-TW.md", "SKILL.md",
    ]


def test_planning_owner_is_linked_from_advice_and_router():
    """Routing edges only; document ownership behavior needs semantic trials."""
    route = "../roadmap/SKILL.md"
    for source in (SKILL, WORKFLOW / "skills/using-loom-workflow/SKILL.md"):
        targets = re.findall(r"\]\(([^)]+)\)", source.read_text())
        assert route in targets, source
        assert (source.parent / route).is_file()
    router = (WORKFLOW / "skills/using-loom-workflow/SKILL.md").read_text()
    targets = re.findall(r"\]\(([^)]+)\)", router)
    assert "../decision-map/SKILL.md" not in targets
