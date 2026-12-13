"""Exercise the published Markdown routes, without running an outside tool."""

import re
import shutil
from pathlib import Path
from urllib.parse import unquote

import pytest

ROOT = Path(__file__).resolve().parents[1]
SKILLS = (
    "loom-code/skills/coding-style",
    "loom-code/skills/external-review",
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


def _sample(procedure):
    # Probe the first substantive instruction, not a heading or table label.
    # Later boilerplate (e.g. common privacy steps) can legitimately coincide.
    return next(line.strip() for line in procedure.splitlines()
                if len(line.strip()) >= 35 and not line.strip().startswith(("#", ">", "|")))


def _check(skill):
    routes = _routes(skill)
    texts = _runtime(skill)
    assert routes, skill
    assert len({path for _, path in routes.values()}) == len(routes)
    for line, path in routes.values():
        assert line.endswith(f"]({path.relative_to(skill)}) |"), line
        assert texts.get(path, "").strip(), line
        sample = " ".join(_sample(texts[path]).split())
        for source, text in texts.items():
            if source == skill / "SKILL.md":
                text = text.replace(line, "", 1)
            assert path.name not in text, (source, path.name)
            if source != path:
                assert sample not in " ".join(text.split()), ("duplicate rule", path, source)
    return {key: texts[path] for key, (_, path) in routes.items()}


def _check_links(skill):
    """Resolve bundled files in isolation. Only public entries may cross skills."""
    for source, text in _runtime(skill).items():
        # The handoff example includes its own repository-relative paths.
        text = unquote(text).replace("\\", "/")
        if source.name == "handoff-schema.md":
            text = text.replace("loom-workflow/skills/handoff/", "")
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
            # Host agent contracts and plugin executables are infrastructure.
            if re.fullmatch(r"<loom-code>/agents/(?:implementer|reviewer|adversary|acceptance-tester)\.md", ref):
                continue
            if re.fullmatch(r"(?:(?:<loom-code>|\$\{CLAUDE_PLUGIN_ROOT\})/|(?:\.\./)+)scripts/[\w-]+\.(?:py|sh)", ref):
                continue
            ref = ref.removeprefix("<skill-dir>/")
            if ref.startswith(("docs/", ".claude/", "config/", "tests/", "loom-workflow/tests/",
                               "hooks/", "loom-workflow/.claude-plugin/")) and ".." not in ref:
                continue  # adopting project paths or worked examples
            if ref.startswith("../"):
                base = source.parent
            target = (base / ref).resolve()
            assert target.is_relative_to(skill) and target.is_file(), (source, ref)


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
    rule = _sample(before[key])

    # Leak an actual rule into each wrong location with its original still present.
    for wrong in (entry, sibling):
        original = wrong.read_text()
        wrong.write_text(original + "\n" + rule + "\n")
        assert wrong.read_text() != original
        with pytest.raises(AssertionError, match="duplicate rule"):
            _check(skill)
        wrong.write_text(original)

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

    entry.write_text(entry.read_text().replace(row + "\n", "", 1))
    owner.unlink()
    del expected[key]
    assert _check(skill) == expected
    _check_links(skill)
    for path, text in _runtime(skill).items():
        assert owner.name not in text and rule not in text and _sample(revised) not in text, path
    with sibling.open("a") as stream:
        stream.write(f"\n[retired]({owner.relative_to(skill)})\n")
    assert owner.name in sibling.read_text()
    with pytest.raises(AssertionError, match=re.escape(owner.name)):
        _check_links(skill)
