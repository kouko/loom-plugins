"""Executable change/add/remove/locate contracts for optional mode modules."""
from pathlib import Path
import re

import pytest

SKILL = Path(__file__).resolve().parents[2] / "skills/critique"


def snapshot(skill):
    return {str(p.relative_to(skill)): p.read_text() for p in skill.rglob("*.md")}


def routed_files(files):
    return dict(re.findall(r"^\| `(\w+)` \| \[[^\]]+\]\((references/[^)]+)\) \|$",
                           files["SKILL.md"], re.M))


def check_change(before, after, mode):
    path = routed_files(before)[mode]
    allowed = {path, f"tests/{mode}/test_contract.py"}
    assert {p for p in before.keys() | after.keys() if before.get(p) != after.get(p)} <= allowed


def check_add(before, after, mode):
    route = f"| `{mode}` | [{mode}](references/{mode}.md) |\n"
    assert after["SKILL.md"].replace(route, "") == before["SKILL.md"]
    assert set(after) - set(before) in ({f"references/{mode}.md"},
                                       {f"references/{mode}.md", f"tests/{mode}/test_contract.py"})
    assert all(after[p] == text for p, text in before.items() if p != "SKILL.md")
    assert routed_files(after)[mode] == f"references/{mode}.md"


def check_remove(before, after, mode):
    path = routed_files(before)[mode]
    assert path not in after
    assert mode not in routed_files(after)
    assert f"tests/{mode}/test_contract.py" not in after
    assert all(not re.search(r"\b" + re.escape(mode) + r"\b", text) for text in after.values())
    assert all(after[p] == text for p, text in before.items()
               if p not in {"SKILL.md", path, f"tests/{mode}/test_contract.py"})


def check_locate(files):
    # Each mode-specific paragraph stays out of shared and sibling content.
    for mode, path in routed_files(files).items():
        assert f"## Mode: {mode}" in files[path]
        assert f"## Mode: {mode}" not in files["SKILL.md"]
        other_texts = [files["SKILL.md"]] + [files[p] for p in routed_files(files).values() if p != path]
        for paragraph in files[path].split("\n\n"):
            if paragraph.startswith(("#", "```")):
                continue
            rule = " ".join(paragraph.split())
            assert all(rule not in " ".join(text.split()) for text in other_texts)
        for other, sibling in routed_files(files).items():
            if mode != other:
                assert f"## Mode: {mode}" not in files[sibling]


def test_change_is_capability_local_with_optional_test():
    before = snapshot(SKILL)
    for own_test in (False, True):
        after = dict(before)
        after["references/proposal.md"] += "\nA proposal-only revision.\n"
        if own_test:
            after["tests/proposal/test_contract.py"] = "assert True"
        check_change(before, after, "proposal")
        after["references/complexity.md"] += "\nUnrelated revision.\n"
        with pytest.raises(AssertionError):
            check_change(before, after, "proposal")


def test_add_needs_only_new_file_and_route_with_optional_test():
    before = snapshot(SKILL)
    for own_test in (False, True):
        after = dict(before)
        after["SKILL.md"] += "| `trialmode` | [trialmode](references/trialmode.md) |\n"
        after["references/trialmode.md"] = "## Mode: trialmode\nSample-specific procedure."
        if own_test:
            after["tests/trialmode/test_contract.py"] = "assert True"
        check_add(before, after, "trialmode")
        after["references/complexity.md"] += "\nCoupled addition."
        with pytest.raises(AssertionError):
            check_add(before, after, "trialmode")


def test_remove_leaves_no_names_with_optional_test():
    original = snapshot(SKILL)
    for own_test in (False, True):
        before = dict(original)
        before["SKILL.md"] += "| `trialmode` | [trialmode](references/trialmode.md) |\n"
        before["references/trialmode.md"] = "## Mode: trialmode\nSample procedure."
        if own_test:
            before["tests/trialmode/test_contract.py"] = "assert True"
        check_remove(before, original, "trialmode")
        damaged = dict(original)
        damaged["references/complexity.md"] += "\nSee trialmode for details."
        with pytest.raises(AssertionError):
            check_remove(before, damaged, "trialmode")


def test_locate_rejects_cross_capability_procedure():
    files = snapshot(SKILL)
    check_locate(files)
    files["references/complexity.md"] += "\n\n" + files["references/proposal.md"].split("\n\n")[1]
    with pytest.raises(AssertionError):
        check_locate(files)
