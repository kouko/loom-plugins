# concern: unavailable Codex Goal tool must not be treated as native activation.
"""
Structural tests for the SESSION-only skill, reference/script seams,
activation gate and actual offer-site count. Retired ARC authoring and
PURPOSE scaffold no longer form part of this skill's contract.

The rules' wording is review-only.

The reference-path check (`test_reference_pointers_resolve`) finds
every `references/*` and `scripts/*` path in SKILL.md regardless of
form — backticked, inside a markdown link (with or without a title),
or bare in prose — and strips a trailing `#anchor` fragment before
resolving.
"""

import re
import shutil
from pathlib import Path

import pytest

SKILL_DIR = Path(__file__).resolve().parents[2] / "skills" / "goal-create"
SKILL_PATH = SKILL_DIR / "SKILL.md"
GOAL_LINT_PATH = SKILL_DIR / "scripts" / "goal_lint.py"
# loom 1.0 moved the templates into loom-code's contract package.
PURPOSE_TEMPLATE_PATH = (
    SKILL_DIR.parent.parent.parent / "loom-code" / "contract" / "templates" / "PURPOSE.md"
)


def _host_routes(skill):
    text = (skill / "SKILL.md").read_text(encoding="utf-8")
    rows = re.findall(r"^\| `([\w-]+)` \| ([^|]+) \| \[[^\]]+\]\((references/[^)]+-activation\.md)\) \|$",
                      text, re.M)
    assert len({key for key, _, _ in rows}) == len(rows), "duplicate host key"
    return {key: path for key, _, path in rows}


def _validate_host_layout(skill):
    entry = (skill / "SKILL.md").read_text(encoding="utf-8")
    routes = _host_routes(skill)
    assert routes, "host adapters need direct routes"
    assert len(set(routes.values())) == len(routes)
    assert set(routes.values()) == {str(p.relative_to(skill)) for p in (skill / "references").glob("*-activation.md")}
    assert entry.count("<!-- gate: goal-create.session-activation -->") == 1
    documents = {"SKILL.md": entry, **{path: (skill / path).read_text(encoding="utf-8") for path in routes.values()}}
    for target in re.findall(r"\]\(([^)]+)\)", entry):
        if "://" not in target:
            assert (skill / target).is_file(), target
    for path in routes.values():
        body = documents[path]
        assert "<!-- gate:" not in body, "activation gate belongs to shared entry"
        selectors = re.findall(r"exposes `([\w]+)`", body)
        assert selectors, f"adapter names its actual exposed tool: {path}"
        for selector in selectors:
            for other, text in documents.items():
                if other != path:
                    assert f"`{selector}`" not in text, (path, other, selector)
    return routes


def test_host_adapter_change_is_confined_to_its_file(tmp_path):
    skill = tmp_path / "goal-create"
    shutil.copytree(SKILL_DIR, skill)
    routes = _validate_host_layout(skill)
    before = {p.relative_to(skill): p.read_bytes() for p in skill.rglob("*") if p.is_file()}
    path = next(iter(routes.values()))
    with (skill / path).open("a", encoding="utf-8") as stream:
        stream.write("\nKeep the selected host recovery reason visible.\n")
    _validate_host_layout(skill)
    assert {p.relative_to(skill) for p in skill.rglob("*") if p.is_file()
            and p.read_bytes() != before[p.relative_to(skill)]} == {Path(path)}


def test_host_adapter_add_is_one_file_and_one_route(tmp_path):
    skill = tmp_path / "goal-create"
    shutil.copytree(SKILL_DIR, skill)
    _validate_host_layout(skill)
    before = {p.relative_to(skill): p.read_bytes() for p in skill.rglob("*") if p.is_file()}
    resource = skill / "references/local-activation.md"
    resource.write_text("When the host exposes `ActivateGoal`, use its native proposal path.\n", encoding="utf-8")
    entry = skill / "SKILL.md"
    text = entry.read_text(encoding="utf-8")
    rows = re.findall(r"^\| `[^\n]+$", text, re.M)
    assert rows
    row = "| `local` | Local host | [Activation](references/local-activation.md) |"
    entry.write_text(text.replace(rows[-1], rows[-1] + "\n" + row, 1), encoding="utf-8")
    assert _validate_host_layout(skill)["local"] == "references/local-activation.md"
    assert {p.relative_to(skill) for p in skill.rglob("*") if p.is_file()} - set(before) == {resource.relative_to(skill)}
    assert all((skill / name).read_bytes() == content for name, content in before.items() if name != Path("SKILL.md"))


def test_host_adapter_remove_leaves_no_reference(tmp_path):
    skill = tmp_path / "goal-create"
    shutil.copytree(SKILL_DIR, skill)
    key, path = next(iter(_validate_host_layout(skill).items()))
    (skill / path).unlink()
    entry = skill / "SKILL.md"
    entry.write_text("".join(line for line in entry.read_text(encoding="utf-8").splitlines(True)
                             if not line.startswith(f"| `{key}` |")), encoding="utf-8")
    _validate_host_layout(skill)
    for document in skill.rglob("*.md"):
        assert Path(path).name not in document.read_text(encoding="utf-8")
    with entry.open("a", encoding="utf-8") as stream:
        stream.write(f"\n[Stale adapter]({path})\n")
    assert Path(path).name in entry.read_text(encoding="utf-8")
    with pytest.raises(AssertionError):
        _validate_host_layout(skill)


def test_host_tool_rule_leaks_to_shared_or_other_host_are_rejected(tmp_path):
    skill = tmp_path / "goal-create"
    shutil.copytree(SKILL_DIR, skill)
    routes = _validate_host_layout(skill)
    # Ownership applies to whichever adapter is currently registered, so
    # retiring one host does not require changing this shared criterion.
    owner = next(iter(routes.values()))
    tool = re.findall(r"exposes `([\w]+)`", (skill / owner).read_text(encoding="utf-8"))[0]
    selector = f"`{tool}`"
    sibling = next(path for path in routes.values() if path != owner)
    for target in (skill / "SKILL.md", skill / sibling):
        pristine = target.read_text(encoding="utf-8")
        target.write_text(pristine + "\nCall " + selector + " for this host.\n", encoding="utf-8")
        assert target.read_text(encoding="utf-8") != pristine
        with pytest.raises(AssertionError):
            _validate_host_layout(skill)
        target.write_text(pristine, encoding="utf-8")


def _read_skill_md() -> str:
    assert SKILL_PATH.exists(), f"SKILL.md does not exist at {SKILL_PATH}"
    return SKILL_PATH.read_text(encoding="utf-8")


def _normalize_ws(s: str) -> str:
    """Collapse runs of whitespace to a single space. Used to compare a
    pinned sentence against SKILL.md prose so a pure re-wrap (line
    breaks moved, words unchanged) still matches, while a genuine
    reword (words added/removed/changed) still fails."""
    return re.sub(r"\s+", " ", s).strip()


def _frontmatter(text: str) -> str:
    """Return the YAML frontmatter body (between the two `---` fences).
    Structural scoping — never a character-distance slice."""
    match = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    assert match, "No YAML frontmatter found in SKILL.md"
    return match.group(1)


def _section(text: str, heading: str) -> str:
    """Return the body of one `## <heading>` section: from just after the
    heading line to the next `##` heading or end of text. Structural
    scoping — never a character-distance slice."""
    pattern = re.compile(
        r"^##\s+" + re.escape(heading) + r"\s*$\n(.*?)(?=^##\s|\Z)",
        re.MULTILINE | re.DOTALL,
    )
    match = pattern.search(text)
    assert match, f"No '## {heading}' section found in SKILL.md"
    return match.group(1)


def _gate(text: str, gate_id: str) -> str:
    pattern = re.compile(
        r"<!--\s*gate:\s*" + re.escape(gate_id) + r"\s*-->(.*?)"
        r"<!--\s*/gate\s*-->",
        re.DOTALL,
    )
    match = pattern.search(text)
    assert match, f"No gate block found for {gate_id!r}"
    return _normalize_ws(match.group(1))


def test_session_is_the_only_mode_and_purpose_scaffold_is_retired():
    text = _read_skill_md()
    modes = set(re.findall(r"^## ([A-Z]+) mode$", text, re.M))
    assert modes == {"SESSION"}
    assert not PURPOSE_TEMPLATE_PATH.exists()
    assert "PURPOSE.md" not in text


def test_reference_pointers_resolve():
    text = _read_skill_md()

    # Extraction covers every form the docstring claims: backticked,
    # inside a markdown link (titled or not), and bare in prose. The
    # path-character class stops at whitespace, backtick, `)`, or `"` —
    # the delimiters each of those forms actually uses — so it doesn't
    # reach past the path into surrounding punctuation.
    raw_matches = re.findall(r"(?:references|scripts)/[^`\s)\"]+", text)
    assert raw_matches, "No relative reference/script paths found in SKILL.md"

    paths = []
    for raw in raw_matches:
        # Strip a trailing sentence period (paths here never bare-end
        # in '.') and an #anchor fragment before resolving.
        candidate = raw[:-1] if raw.endswith(".") else raw
        candidate = candidate.split("#", 1)[0]
        paths.append(candidate)

    for rel_path in paths:
        resolved = SKILL_DIR / rel_path
        assert resolved.exists(), f"Reference path does not resolve: {rel_path}"

    # The two reference files this task points at must both be named.
    assert "references/goal-shape.md" in paths
    assert "references/input-floor.md" in paths


def test_floor_invocation_line_names_the_script():
    text = _read_skill_md()

    assert GOAL_LINT_PATH.exists(), f"Floor script missing: {GOAL_LINT_PATH}"

    # Structural: find the fenced code block that names goal_lint.py —
    # that is the invocation line, not prose mentioning the script.
    invocation_blocks = re.findall(r"```\n(.*?)\n```", text, re.DOTALL)
    matching = [block for block in invocation_blocks if "scripts/goal_lint.py" in block]
    assert matching, "No fenced invocation line names scripts/goal_lint.py"

    invocation_line = matching[0]
    assert "python3 <skill-dir>/scripts/goal_lint.py" in invocation_line


def test_session_activation_rules_are_one_registered_gate():
    """Gate-block presence only; the block's wording is review-only."""
    _gate(_read_skill_md(), "goal-create.session-activation")
    _gate(
        (SKILL_DIR / "references" / "input-floor.md").read_text(),
        "goal-create.session-activation",
    )


# The token the Invocation section must contain for each surface that
# offers this skill. The surfaces themselves are read out of the repo,
# never from this map; an entry here only says how the section is
# expected to refer to one. A scanned path missing from this map fails
# loudly, because a new offer site the section has never heard of is the
# exact drift this test exists for.
# loom 1.0 deleted the purpose-link check and the finishing station, so
# handoff is the only surviving offer site.
_OFFER_SITE_MARKERS = {
    "loom-workflow/skills/handoff/references/prepare.md": "loom-workflow:handoff",
}
_COUNT_WORDS = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five"}


def _scan_offer_sites() -> set[str]:
    """Every runtime surface outside this skill that names it to a user.

    Every plugin in the repo is scanned, not the two that happen to offer
    it today — the Invocation section's claim is about the repo, so
    narrowing the scan to the known answer would make it unfalsifiable.
    Tests are excluded: a test asserting an offer exists is not itself an
    offer. So are READMEs and changelogs, which describe rather than run.
    """
    root = SKILL_DIR.parent.parent.parent
    plugins = sorted(p.parent for p in root.glob("*/.claude-plugin"))
    assert plugins, "no plugin directories found; the scan would pass vacuously"
    found = set()
    for plugin in plugins:
        for path in plugin.rglob("*"):
            if path.suffix not in {".md", ".py"} or not path.is_file():
                continue
            if SKILL_DIR in path.parents or path == SKILL_DIR:
                continue
            if path.name.startswith(("README", "CHANGELOG", "test_")):
                continue
            if "loom-workflow:goal-create" in path.read_text(encoding="utf-8"):
                found.add(path.relative_to(root).as_posix())
    return found


def test_invocation_section_counts_the_offer_sites_that_exist():
    """The stated number of offer points must be the number that exist.

    `test_invocation_contract_is_offer_not_trigger` pins that sentence
    verbatim, which guards its wording and nothing about its arithmetic.
    The count went stale the moment a third surface started naming this
    skill, and a verbatim pin cannot notice that — it is satisfied by the
    stale sentence surviving unedited. This reads the sites out of the
    repo instead, so adding one forces the sentence to be re-counted.
    """
    sites = _scan_offer_sites()
    unknown = sites - set(_OFFER_SITE_MARKERS)
    assert not unknown, (
        f"{sorted(unknown)} names this skill but the Invocation section has "
        "never been told about it; name it there and add its marker to "
        "_OFFER_SITE_MARKERS"
    )

    invocation_body = _section(_read_skill_md(), "Invocation")
    # "one point", "two points" — the sentence has to read as English.
    expected = (
        f"exactly {_COUNT_WORDS[len(sites)]} point"
        + ("" if len(sites) == 1 else "s")
    )
    assert expected in invocation_body, (
        f"{len(sites)} surfaces offer this skill "
        f"({sorted(sites)}), but the Invocation section does not say "
        f"{expected!r}"
    )
    for site in sorted(sites):
        assert _OFFER_SITE_MARKERS[site] in invocation_body, (
            f"{site} offers this skill but the Invocation section never "
            f"names it (looked for {_OFFER_SITE_MARKERS[site]!r})"
        )
