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
NEGATION = re.compile(
    r"\b(?:not|cannot|never|no|none|nobody|nowhere|nothing|without|neither|nor)\b"
    r"|n['\u2019]t",
    re.I,
)
# Each artifact row's minimum check, as (artifact, verb, literal it must state).
MINIMUM_CHECKS = (
    ("code", "Run", "package-level tests"),
    ("document", "Re-read", "acceptance conditions"),
    ("config", "Run", "consumes the config"),
    ("data", "spot-check", "raw source"),
    ("prompt", "Execute it once yourself", "only the written text"),
)


def _added(name):
    """Return the entries after the frozen ones, once those are proven unchanged."""
    key, count, digest = FROZEN[name]
    entries = json.loads((CASES / name).read_text(encoding="utf-8"))[key]
    frozen = json.dumps(entries[:count], ensure_ascii=False).encode()
    assert hashlib.sha256(frozen).hexdigest() == digest, f"{name}: frozen entries changed"
    return entries[count:]


def _sentences(text):
    """Split on '.' and ';' only, so a lead-in before ':' keeps its negation."""
    return re.split(r"(?<=[.;])\s+", " ".join(text.split()))


def _affirms(text, verb, literal):
    """True when one un-negated sentence states `verb` before `literal`."""
    for sentence in _sentences(text):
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
    for negated in (
        "Here, do not defer to the station.",
        "Here, nowhere defer to the station.",
        "Do not do the following: defer to the station.",
    ):
        assert not _affirms(negated, "defer to", "the station"), negated


def test_trigger_corpus_adds_pre_completion_queries_after_the_frozen_ones():
    added = _added("trigger_queries.json")
    positives = {query["language"] for query in added if query["expected_select"]}
    assert positives == {"en", "zh", "ja"}
    assert sum(not query["expected_select"] for query in added) >= 3
    corpus = json.loads((CASES / "trigger_queries.json").read_text(encoding="utf-8"))
    ids = [query["id"] for query in corpus["queries"]]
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
    rows = [line.split("|")[1:3] for line in section.splitlines()
            if line.startswith("|") and not line.startswith("|---")][1:]
    assert len(rows) == len(MINIMUM_CHECKS)
    for (artifact, check), (name, verb, literal) in zip(rows, MINIMUM_CHECKS):
        assert artifact.strip().lower().startswith(name), artifact
        assert _affirms(check, verb, literal), check
    assert _affirms(section, "state which checks ran", "skipped or downgraded")
    assert _affirms(section, "Report as complete only", "state with evidence")
    assert _affirms(section, "are guidance", "agent's own report")
    # Guidance, not a gate: every sentence that mentions blocking negates it.
    blocking = [s for s in _sentences(section) if re.search(r"\bblocks?\b", s)]
    assert blocking and all(NEGATION.search(s) for s in blocking), blocking
    assert _affirms(section, "part of an active Loom change, defer to",
                    "station's own verification")
    assert not re.search(r"<!--\s*gate\s*:", text)
    # Inline means no bundled reference folder beside SKILL.md.
    assert not [path.name for path in SKILL.parent.iterdir() if path.is_dir()]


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


def test_goal_driven_continuation_and_boundaries():
    text = SKILL.read_text(encoding="utf-8")
    # (a) End-goal cap at completing or merging the current branch; cross-session planning routes to roadmap.
    assert _affirms(text, "goal", "current branch")
    assert _affirms(text, "cross-session planning", "roadmap")
    # (b) Ordered remaining steps with verification checks, executed consecutively in the same turn.
    assert _affirms(text, "remaining steps", "verification check")
    assert _affirms(text, "execute", "consecutively in the same turn")
    # (c) Stop boundaries preserved; authorized close-out or Loom stations continue to merge or next required stop.
    assert _affirms(text, "close-out", "merge")
    no_perm = [
        s for s in _sentences(text)
        if "new scope" in s and re.search(r"\bmerg(?:e|ing)\b", s) and "waiving verification" in s
    ]
    assert no_perm and all(NEGATION.search(s) for s in no_perm), no_perm


def test_trimmed_structure_and_word_cap():
    text = SKILL.read_text(encoding="utf-8")
    assert "Output samples and description-only selection measure different things" not in text
    assert len(text.split()) <= 1138
