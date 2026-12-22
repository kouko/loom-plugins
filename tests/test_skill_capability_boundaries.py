# concern: Private cross-station references or drift in recovery limits can break isolated execution.
"""Exercise the published Markdown routes, without running an outside tool."""

import re
import shutil
from pathlib import Path
from urllib.parse import unquote

import pytest

ROOT = Path(__file__).resolve().parents[1]
SKILLS = (
    "loom-code/skills/build",
    "loom-code/skills/closing-review",
    "loom-code/skills/coding-style",
    "loom-code/skills/external-review",
    "loom-code/skills/ship",
    "loom-code/skills/write-plan",
    "loom-workflow/skills/independent-advisor",
    "loom-workflow/skills/git-memory",
    "loom-workflow/skills/handoff",
    "loom-workflow/skills/loom-herdr",
)


def _runtime(skill):
    return {p: p.read_text(encoding="utf-8") for p in skill.rglob("*.md")
            if not p.name.startswith("README")}


def _routes(skill):
    routes = {}
    for line in (skill / "SKILL.md").read_text().splitlines():
        if not line.startswith("|") or "](" not in line:
            continue
        key = line.split("|")[1].strip(" `")
        target, = re.findall(r"\]\(((?:references|protocols)/[\w-]+\.md)\)", line)
        assert key and key not in routes, line
        routes[key] = (line, skill / target)
    return routes


def _normalize(text):
    return re.sub(r"\s*\|\s*", "|", " ".join(text.split()))


def _rules(procedure):
    # Compare whole paragraphs and list items across different line wrapping.
    # Even short data rows carry executable choices. Headers and dividers do not.
    body = re.sub(r"^#+ .*?$|^\|[^\n]+\n\|[-: |]+$|^```\w*$", "", procedure, flags=re.M)
    # Retain the original single-line probe even for a long opening paragraph.
    rules = [line.strip() for line in body.splitlines()
             if len(line.strip()) >= 35 and not line.strip().startswith(("#", ">", "|"))][:1]
    for block in re.split(r"\n\s*\n|\n(?=[ \t]*(?:[-*] |\d+\. |\|))", body):
        rule = block.strip()
        if rule.startswith("|") or len(_normalize(rule)) >= 35:
            rules.append(rule)
    return rules


# Sibling procedures share comment obligations and publication safeguards.
# These exceptions never apply to the entry or a shared reference.
SHARED_ITEMS = (
    "- **MAY** — inline comments at important flow nodes",
    "- **FORBIDDEN** — change-narration comments",
    "- **MUST** — document parameters and return value",
    "1. **Layer 1 — deterministic scan.**",
    "2. **Layer 2 — conditional semantic judge.**",
    "4. **Audited false-positive path.**",
    "5. **Fail-closed (explicit).**",
)


def _check(skill, required=None):
    routes = _routes(skill)
    texts = _runtime(skill)
    assert routes, skill
    owners = {path for _, path in routes.values()}
    assert len(owners) == len(routes)
    for key, rules in (required or {}).items():
        owner = routes[key][1]
        body = _normalize(texts[owner])
        for rule in rules:
            assert _normalize(rule) in body, ("missing owner rule", owner, rule)
    for line, path in routes.values():
        assert line.endswith(f"]({path.relative_to(skill)}) |"), line
        assert texts.get(path, "").strip(), line
        rules = [_normalize(rule) for rule in _rules(texts[path])]
        assert rules, path
        for source, text in texts.items():
            if source == skill / "SKILL.md":
                text = text.replace(line, "", 1)
            assert path.name not in text, (source, path.name)
            if source != path:
                _check_absent(rules, _normalize(text), source in owners, path, source)
    return {key: texts[path] for key, (_, path) in routes.items()}


def _check_absent(rules, text, sibling, owner, source):
    for rule in rules:
        if sibling and rule.startswith(SHARED_ITEMS):
            continue
        assert rule not in text, ("duplicate rule", owner, source, rule)


def _check_links(skill):
    """Resolve bundled files in isolation. Only public entries may cross skills."""
    for source, text in _runtime(skill).items():
        # The handoff example includes its own repository-relative paths.
        text = unquote(text).replace("\\", "/")
        if source.name == "handoff-schema.md":
            text = text.replace("loom-workflow/skills/handoff/", "")
        # A public entry does not expose its numbered sections or fragments.
        assert not re.search(
            r"(?:\bbuild|\bwrite[- ]plan|\bclosing[- ]review|\bloom-[\w-]+:[\w-]+|/SKILL\.md)"
            r"[`)]*(?:['’]s)?\s*(?:#|(?:§|section\s+)\s*\d)", text, re.I
        ), source
        links = set(re.findall(r"\]\(\s*([^)#\s]+)", text))
        targets = re.findall(
            r"(?:^|[\s`'\"])([^\s`'\"()\[]+/[\w.-]+\.(?:md|py|sh|ya?ml|json))\b", text, re.M
        )
        # A reference to a private directory is a dependency even without
        # a file extension. Include paths quoted without Markdown links.
        targets += re.findall(
            r"`((?:\.\./|[^\s`]*/(?:skills|references|protocols|standards)/)[^\s`]+)`", text
        )
        for ref, base in ([(link, source.parent) for link in links] +
                          [(item, skill) for item in set(targets)]):
            if ref.startswith(("https://", "http://")):
                continue
            if re.fullmatch(r"(?:\.\./|[\w-]+/skills/)[\w-]+/SKILL\.md", ref):
                continue
            if source.parent.name == "references" and ref == "../../external-review/SKILL.md":
                continue
            if ref in {"contract/manifest.yaml", "loom-code/contract/manifest.yaml",
                       "<loom-code>/scripts/loom_checker/probes.py"}:
                path = ref.removeprefix("loom-code/").removeprefix("<loom-code>/")
                assert (ROOT / "loom-code" / path).is_file(), (source, ref)
                continue
            # Host agent contracts and plugin executables are infrastructure.
            if ref in {"../../../agents/reviewer.md", "agents/reviewer.md"}:
                continue
            if re.fullmatch(r"<loom-code>/agents/(?:implementer|reviewer|adversary|acceptance-tester)\.md", ref):
                continue
            if re.fullmatch(r"(?:(?:<loom-code>|\$\{CLAUDE_PLUGIN_ROOT\})/|(?:\.\./)+)scripts/[\w-]+\.(?:py|sh)", ref):
                continue
            ref = ref.removeprefix("<skill-dir>/")
            if source.name == "adversarial.md" and ref == "loom-code/tests/test_adversarial_empty_input.py":
                continue  # worked example of a graduated probe
            # target/ is the adopting dbt project's build output (target/manifest.json).
            if ref.startswith(("docs/", ".claude/", "config/", "tests/", "loom-workflow/tests/",
                               "hooks/", "loom-workflow/.claude-plugin/", "target/")) and ".." not in ref:
                continue  # adopting project paths or worked examples
            if ref.startswith("../"):
                base = source.parent
            target = (base / ref).resolve()
            assert target.is_relative_to(skill) and target.is_file(), (source, ref)


GRADUATION_DELETION = (
    "Name in the review report, and delete from the repository, a program of this "
    "change that caught no defect.",
    "This is reached in two cases and no others: a program carried over from an "
    "earlier dispatch whose case a later fix removed, and a program whose observed "
    "result Build's hand-off does not give.",
)


# A fixture belongs to its route, independently of the candidate's wording.
# New routes can opt in by adding their own action and object pattern.
@pytest.mark.parametrize("fixture", sorted((ROOT / "tests/fixtures/station-obligations").glob("*/*.txt")),
                         ids=lambda path: path.stem)
def test_station_rule_in_its_owner(fixture, monkeypatch):
    monkeypatch.syspath_prepend(str(ROOT / "loom-code/scripts"))
    from prose_pin import has_negation, pins_exact_sentence, rule_prose, split_sentences

    skill = ROOT / "loom-code/skills" / fixture.parent.name
    _, owner = _routes(skill)[fixture.stem]
    pattern = fixture.read_text().strip()
    assert pattern

    def matches(sentence):
        return re.search(pattern, sentence, re.I) and not has_negation(sentence)

    sentences = split_sentences(rule_prose(owner))
    hits = [sentence for sentence in sentences if matches(sentence)]
    assert hits, ("missing owner rule", owner, pattern)
    assert matches("Always " + hits[0])
    assert not matches("Never " + hits[0])

    if fixture.stem == "graduation":
        # The deletion order is safe only while its cases stay closed: an
        # existing repository test may be this change's program (adversarial.md).
        prose = rule_prose(owner)
        for sentence in GRADUATION_DELETION:
            assert pins_exact_sentence(prose, sentence), ("missing owner rule", owner, sentence)
        order, closed = GRADUATION_DELETION
        named = "any existing repository test named as this change's program"
        for sentence, damaged in (
            (closed, closed.replace("is reached", "is not reached")),
            (closed, closed.replace(": a program", f": {named}, a program")),
            (order, order.replace("a program of", f"{named} and a program of")),
        ):
            assert damaged != sentence
            assert not pins_exact_sentence(prose.replace(sentence, damaged), sentence)


def test_station_copies_and_distinct_procedures():
    skills = ROOT / "loom-code/skills"
    build, review = skills / "build", skills / "closing-review"
    for station in (build, review):
        for guide in ("dispatch-profile", "antigravity-tools", "opencode-tools"):
            path = f"references/{guide}.md"
            assert (station / path).read_bytes() == (skills / "write-plan" / path).read_bytes(), path

    # Compare only the common limit. Production and routing differ by station.
    limits = []
    for station, key in ((build, "recovery"), (review, "absence-recovery")):
        text = _normalize(_routes(station)[key][1].read_text())
        start = "Keep the stations this run has entered as"
        end = "second time and do not hand the change on to another station."
        assert text.count(start) == text.count(end) == 1
        limits.append(text[text.index(start):text.index(end) + len(end)])
    assert limits[0] == limits[1] and limits[0]

    # A single instruction can leak even when its paragraph stays local.
    texts = {**_runtime(build), **_runtime(review)}
    for station in (build, review):
        for _, owner in _routes(station).values():
            rules = [_normalize(r) for r in _rules(texts[owner])]
            sentences = re.split(r"(?<=[.!?])\s+", _normalize(texts[owner]))
            rules.extend(sentence for sentence in sentences if len(sentence) >= 35)
            for source, body in texts.items():
                if source == owner:
                    continue
                text = _normalize(body)
                if {source.name, owner.name} == {"recovery.md", "absence-recovery.md"}:
                    text = text.replace(limits[0], "", 1)
                    # Both stations also identify the same three recoverable items.
                    text = text.replace(
                        "This lookup covers only an item this rule names: the adversarial "
                        "programs, the acceptance test report or the attestation.", "", 1
                    )
                _check_absent(rules, text, False, owner, source)


@pytest.mark.parametrize("directory", SKILLS)
def test_runtime_references_in_isolation(tmp_path, directory):
    skill = shutil.copytree(ROOT / directory, tmp_path / Path(directory).name)
    _check_links(skill)
    _check(skill)
    entry = skill / "SKILL.md"
    original = entry.read_text()
    tool = "loom_checker.py" if directory.startswith("loom-code/") else "validate-skill-folder-structure.sh"
    entry.write_text(original + f"\n[Public](loom-workflow/skills/roadmap/SKILL.md) and `../../scripts/{tool}`\n")
    _check_links(skill)
    for injected in (
        "[missing](references/unknown.md)",
        "[private](../sibling/references/policy.md#topic)",
        "`../sibling/references/`",
        "`loom-code/skills/other/protocols/run.md`",
        "`<loom-code>/references/policy.md`",
        "[shared](../../contract/templates/plan.md)",
        "`loom-workflow:handoff/references/private.md`",
        "[escaped](..%2Fother%2FSKILL.md%2Fprivate.md)",
        "See `loom-code:closing-review` §4.",
        "Follow Build section 3.",
        "Follow Write-Plan section 3.",
        "[private](../sibling/SKILL.md#internal)",
        "`loom-code/contract/private.yaml`",
        "`<loom-code>/scripts/loom_checker/private.py`",
    ):
        entry.write_text(original + "\n" + injected + "\n")
        assert injected in entry.read_text() and injected not in original
        with pytest.raises(AssertionError, match="SKILL.md"):
            _check_links(skill)


@pytest.mark.parametrize("directory,key", [(d, k) for d in SKILLS for k in _routes(ROOT / d)])
def test_capability_change_add_remove_and_locate(tmp_path, directory, key):
    skill = shutil.copytree(ROOT / directory, tmp_path / Path(directory).name)
    entry = skill / "SKILL.md"
    before = _check(skill)
    routes = _routes(skill)
    row, owner = routes[key]
    sibling = next((path for _, path in routes.values() if path != owner), entry)
    rules = [rule for rule in _rules(before[key]) if not rule.startswith(SHARED_ITEMS)]
    rule = rules[0]

    # Keep the original obligations independent of the damaged copy. Exercise
    # both duplication and relocation, including a trailing fallback after a table.
    required = {key: rules}
    assert _check(skill, required) == before
    later = next((item for item in rules if item.startswith("|")), rules[-1])
    for wrong in (entry, sibling):
        original = wrong.read_text()
        for leak in dict.fromkeys((rule, later, rules[-1])):
            wrong.write_text(original + "\n" + "  ".join(leak.split()) + "\n")
            assert _normalize(leak) not in _normalize(original)
            assert _normalize(leak) in _normalize(wrong.read_text())
            with pytest.raises(AssertionError, match="duplicate rule"):
                _check(skill, required)
            owner.write_text(before[key].replace(leak, "", 1))
            assert _normalize(leak) not in _normalize(owner.read_text())
            with pytest.raises(AssertionError, match="missing owner rule"):
                _check(skill, required)
            owner.write_text(before[key])
            wrong.write_text(original)

    # First delete from the pristine inventory. A trial route could mask
    # a dependency on having at least two available procedures.
    original_entry = entry.read_text()
    entry.write_text(original_entry.replace(row + "\n", "", 1))
    owner.unlink()
    assert key not in _routes(skill) and not owner.exists()
    assert _check(skill) == {name: text for name, text in before.items() if name != key}
    _check_links(skill)
    entry.write_text(original_entry)
    owner.write_text(before[key])

    # Substitute a new rule through the same selector, leaving all other
    # observable routes and their entire procedures intact.
    revised = before[key].replace(rule, "Use the revised fixture procedure in this test.", 1)
    owner.write_text(revised)
    assert revised != before[key]
    assert _check(skill) == {**before, key: revised}

    # Add a real file and one row with the same column count as its neighbours.
    extra = owner.with_name("trial.md")
    extra.write_text("# Trial\nFollow the trial procedure in this fixture.\n")
    cells = ["Trial"] + ["Fixture"] * (row.count("|") - 3)
    added = "| " + " | ".join(cells + [f"[Trial]({extra.relative_to(skill)})"]) + " |"
    entry.write_text(entry.read_text().replace(row, row + "\n" + added, 1))
    expected = {**before, key: revised, "Trial": extra.read_text()}
    assert _check(skill) == expected
    _check_links(skill)

    entry.write_text(entry.read_text().replace(row + "\n", "", 1))
    owner.unlink()
    del expected[key]
    assert _check(skill) == expected
    _check_links(skill)
    retired = {_normalize(item) for item in _rules(before[key]) + _rules(revised)}
    siblings = {path for _, path in _routes(skill).values()}
    for path, text in _runtime(skill).items():
        assert owner.name not in text, path
        _check_absent(retired, _normalize(text), path in siblings, owner, path)
    with sibling.open("a") as stream:
        stream.write(f"\n[retired]({owner.relative_to(skill)})\n")
    assert owner.name in sibling.read_text()
    with pytest.raises(AssertionError, match=re.escape(owner.name)):
        _check_links(skill)
