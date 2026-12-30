# concern: a second-vendor setting whose rules split into their own file routes to the wrong file, or loses its ask-first or non-blocking rule
"""Planning must follow the selected cross-model policy at each checkpoint."""

import re
from pathlib import Path

import pytest

from prose_pin import affirms

REPO = Path(__file__).resolve().parents[2]
SKILL = REPO / "loom-code" / "skills" / "write-plan" / "SKILL.md"
SECOND_VENDOR_REFERENCE = SKILL.parent / "references" / "second-vendor.md"
SETTING_FILES = {
    "`suggest`": "second-vendor-suggest.md",
    "`ask`": "second-vendor-ask.md",
    "a fixed CLI": "second-vendor-fixed.md",
}
CONFIRM_INTENT_REFERENCE = (
    REPO / "loom-code" / "skills" / "write-plan" / "references" / "confirm-intent.md"
)


def _section(text: str, heading: str) -> str:
    match = re.search(rf"^{re.escape(heading)}$.*?(?=^## |\Z)", text, re.M | re.S)
    assert match, f"section {heading!r} missing"
    return match.group(0)


def _setting(name: str) -> str:
    return (SECOND_VENDOR_REFERENCE.parent / SETTING_FILES[name]).read_text(encoding="utf-8")


def test_each_setting_routes_to_exactly_its_own_file() -> None:
    rows = re.findall(r"^- (.+?), (.+?): \[.+?\]\((.+?)\)$",
                      SECOND_VENDOR_REFERENCE.read_text(encoding="utf-8"), re.M)
    assert rows == [(n, "after both Step 5 checks pass" if "suggest" in n else "with this file", f) for n, f in SETTING_FILES.items()]
    for name in SETTING_FILES:
        assert not [f for f in SETTING_FILES.values() if f in _setting(name)], name


def _all_policy_text() -> str:
    files = sorted(SECOND_VENDOR_REFERENCE.parent.glob("second-vendor*.md"))
    return "\n".join(f.read_text(encoding="utf-8") for f in files)


def test_second_vendor_reference_drops_second_reader_wording() -> None:
    text = _all_policy_text()
    assert "第二位讀者" not in text
    assert "second reader" not in text.lower()


def _policy_accepted_fields() -> set[str]:
    """The `allowed` set literal inside second_vendor_policy.resolve, read by
    AST so the pin follows the script rather than a copied list."""
    import ast

    tree = ast.parse(
        (REPO / "loom-code" / "scripts" / "second_vendor_policy.py").read_text(encoding="utf-8")
    )
    for node in ast.walk(tree):
        if (
            isinstance(node, ast.Assign)
            and any(isinstance(t, ast.Name) and t.id == "allowed" for t in node.targets)
            and isinstance(node.value, ast.Set)
        ):
            return {elt.value for elt in node.value.elts}
    raise AssertionError("allowed set not found in second_vendor_policy.py")


def _suggest_policy_owner(entry):
    section = _section(
        entry.read_text(encoding="utf-8"), "### Planning policies"
    )
    route = re.search(r"^\| second-vendor \| .*\]\((references/second-vendor\.md)\) \|$", section, re.M)
    assert route, "suggest procedure must route directly to its policy authority"
    assert "`contract_version`" not in section, "policy payload rules belong to policy owner"
    return entry.parent / route.group(1)


def test_suggest_station_names_every_policy_input_key(tmp_path) -> None:
    import shutil

    owner = _suggest_policy_owner(SKILL)
    section = _section(SKILL.read_text(encoding="utf-8"), "### Planning policies")
    section += owner.read_text(encoding="utf-8")
    named = set(re.findall(r"`([a-z_]+)`", section))
    assert _policy_accepted_fields() <= named
    copied = tmp_path / "write-plan"
    shutil.copytree(SKILL.parent, copied)
    entry = copied / "SKILL.md"
    owner = _suggest_policy_owner(entry)
    before = {p.relative_to(copied): p.read_bytes() for p in copied.rglob("*") if p.is_file()}
    with owner.open("a", encoding="utf-8") as stream:
        stream.write("\nKeep policy payload diagnostics attributable to the actual invocation.\n")
    assert {p.relative_to(copied) for p in copied.rglob("*") if p.is_file()
            and p.read_bytes() != before[p.relative_to(copied)]} == {owner.relative_to(copied)}
    text = entry.read_text(encoding="utf-8")
    heading = "### Planning policies"
    assert text.count(heading) == 1
    entry.write_text(text.replace(heading, heading + "\n\nRequire `contract_version` here.", 1), encoding="utf-8")
    assert entry.read_text(encoding="utf-8") != text
    with pytest.raises(AssertionError):
        _suggest_policy_owner(entry)


def test_reference_has_no_none_mode_or_per_change_none_answer() -> None:
    text = _all_policy_text()
    assert "second-vendor: <cli> | none" not in text
    assert "`<cli>` / `none`" not in text


def test_named_direct_request_bypasses_duplicate_second_vendor_ask() -> None:
    confirm = CONFIRM_INTENT_REFERENCE.read_text(encoding="utf-8")
    routing = _setting("`ask`")
    station = SKILL.read_text(encoding="utf-8")
    assert "Planning policies" in confirm
    assert "Planning policies" in _section(station, "## Step 3 — Decision point ①: restate and confirm")
    assert "direct user request" in routing
    assert "unambiguous" in routing
    assert "without a second" in routing
    assert "## Questions asked" in routing
    assert "disclosure" in routing


def test_suggestion_only_keeps_ask_and_suggest_does_not_block() -> None:
    ask, suggest = _setting("`ask`"), _setting("`suggest`")
    assert "suggestion alone" in ask
    assert "ask one per-change question" in ask
    assert "continue without waiting in every case" in suggest


def test_direct_request_skip_is_affirmative_and_negation_is_rejected() -> None:
    ask = _setting("`ask`")
    sentence = (
        "Skip the per-change question when a direct user request names an "
        "outside coding agent and an unambiguous active review target."
    )
    assert sentence in " ".join(ask.split())
    assert affirms(ask, "Skip", "per-change question", "direct user request")
    reversed_ask = ask.replace(sentence, "Do not " + sentence, 1)
    assert not affirms(
        reversed_ask, "Skip", "per-change question", "direct user request"
    )


def test_policy_defaults_and_launcher():
    plugin = REPO / "loom-code"
    policy = _suggest_policy_owner(SKILL).read_text()
    assert (plugin / "contract/templates/KICKOFF-DEFAULTS.md").is_file()
    assert affirms(" ".join(policy.split()), "copy `KICKOFF-DEFAULTS.md`",
                   "`${CLAUDE_PLUGIN_ROOT}/contract/templates/`", "missing file")
    assert ('"${CLAUDE_PLUGIN_ROOT}/scripts/loom-python" --repair '
            '--script second_vendor_policy.py') in policy


def test_unusable_default_blocks_planning_until_corrected() -> None:
    step = " ".join(_section(SKILL.read_text(encoding="utf-8"), "## Step 2 — Standing documents").split())
    blocks = ("Two outcomes do block", "`standing.product-principles-reject`",
              "`standing.second-vendor-valid`")
    assert affirms(step, *blocks)
    assert affirms(step, "stop and correct", "`docs/loom/KICKOFF-DEFAULTS.md`",
                   "a value the message lists", "re-run until")
    assert affirms(step, "ask the user", "which one", "unclear")
    altered = step.replace("Two outcomes do block", "Two outcomes do not block", 1)
    assert altered != step
    assert not affirms(altered, "Two outcomes", *blocks[1:])
