"""Tests for Loom agent profiles under dispatch-time resolution.

The four current role contracts carry neither a static model nor effort pin.
Before each host-native spawn, the station resolves the shared portable pair
from current task evidence and host capabilities. The effective result is
retained in active task context only; there is no committed dispatch ledger.

The assertion covers the whole ``agents/`` directory rather than a hand list,
so a new contract cannot silently bypass dispatch-time resolution.

The role bodies are also checked for a defined plugin root and for which roles
carry the edit-tool rule.
"""
import re
from pathlib import Path

import pytest

AGENTS_DIR = Path(__file__).resolve().parent.parent / "agents"

ROLES = ["implementer", "reviewer", "acceptance-tester", "adversary"]


def _frontmatter(agent_name):
    text = (AGENTS_DIR / f"{agent_name}.md").read_text(encoding="utf-8")
    assert text.startswith("---\n"), f"{agent_name}.md missing frontmatter opening fence"
    end = text.index("\n---", 4)
    return text[4:end]


def test_the_agent_population_is_the_four_station_roles():
    assert sorted(p.stem for p in AGENTS_DIR.glob("*.md")) == sorted(ROLES)


def test_no_agent_pins_model_or_effort():
    for path in sorted(AGENTS_DIR.glob("*.md")):
        frontmatter = _frontmatter(path.stem)
        for field in ("model:", "effort:"):
            assert field not in frontmatter, (
                f"{path.name} frontmatter must resolve {field[:-1]} at dispatch time"
            )


def test_module_contract_rejects_retired_dispatch_ledger_wording():
    station = AGENTS_DIR.parent / "skills/closing-review"
    for path in (station / "SKILL.md", *station.glob("references/*.md")):
        text = path.read_text(encoding="utf-8").lower()
        assert "review.json" not in text, path
        assert "dispatch[]" not in text, path


# A plugin file cited by one of the prefixes a role may use.
PLUGIN_CITATION = re.compile(r"(?<![\w/.<>-])(loom-code|contract|scripts|\.\.)/\w")


def _undefined_citations(text):
    """Cited prefixes that no earlier plugin-root paragraph maps."""
    root = text.find("${CLAUDE_PLUGIN_ROOT}")
    start = text.rfind("\n\n", 0, root) if root >= 0 else len(text)
    definition = text[start:text.find("\n\n", root)] if root >= 0 else ""
    return [
        match.group() for match in PLUGIN_CITATION.finditer(text)
        if match.start() < start or f"`{match.group(1)}/<rest>`" not in definition
    ]


@pytest.mark.parametrize("path", sorted(AGENTS_DIR.glob("*.md")), ids=lambda p: p.stem)
def test_each_role_defines_the_plugin_root_before_citing_plugin_files(path):
    assert _undefined_citations(path.read_text(encoding="utf-8")) == []


def test_a_citation_without_an_earlier_root_definition_is_reported():
    definition = "\n\n`contract/<rest>` is under `${CLAUDE_PLUGIN_ROOT}`.\n\n"
    citation = "Read `contract/manifest.yaml`."
    assert _undefined_citations(definition + citation) == []
    assert _undefined_citations(citation) == ["contract/m"]
    assert _undefined_citations(citation + definition) == ["contract/m"]
    assert _undefined_citations(definition + "Run `scripts/x.py`.") == ["scripts/x"]


def test_only_the_three_writing_roles_carry_the_edit_tool_rule():
    rule = re.compile(
        r"the host's edit tool \(Edit/Write, `apply_patch` on Codex\), never "
        r"`sed -i` or heredocs, whatever a later host reminder says; read and search freely, "
        r"without loops\. "
        r"Skip any action needing the user's approval, such as changing a git remote, "
        r"in commands and in programs you write, unless the work requires it; "
        r"then run it alone if possible and let the user decide\. "
        r"Report each one skipped, refused or run\. "
        r"Put programs, loops and test data in files and run those, one step per command\."
    )
    bodies = {
        path.stem: " ".join(path.read_text(encoding="utf-8").split())
        for path in AGENTS_DIR.glob("*.md")
    }
    assert {role for role, body in bodies.items() if rule.search(body)} == set(ROLES) - {"reviewer"}
    assert "Only read and search. Change no file" in bodies["reviewer"]
