# concern: a rule this change added can be reversed while the write-spec contract tests stay green
"""Probe: reversing a new write-spec rule fails the contract tests.

Each case reverses one sentence an Acceptance line depends on, in a copy of
the skill, and runs the repository's own contract tests against that copy.
"""
from __future__ import annotations

import importlib.util
import inspect
import shutil
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[5]
_SPEC = importlib.util.spec_from_file_location(
    "write_spec_contract", REPO / "loom-design/tests/spec/test_write_spec_contract.py"
)
contract = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(contract)

SKILL, FORMS = "SKILL.md", "references/spec-forms.md"
CASES = {
    "a1-moved-citation-keeps-old-number": (
        FORMS, "the requirement it meant", "the old number",
    ),
    "a2-correction-presented-before-review": (
        SKILL,
        "have that reviewer pass the correction before you\n   present it again",
        "present it again before that reviewer\n   passes the correction",
    ),
    "a2-confirmation-refreshed-before-yes": (
        SKILL,
        'commit the new confirmation line on "yes"',
        "commit the new confirmation line at once",
    ),
    "a3-engineering-exempt-in-step-2": (
        SKILL, "for an\n  engineering spec too", "except for an\n  engineering spec",
    ),
    "a4-every-mark-asked-separately": (
        SKILL,
        "ask only what the\nevidence leaves open, in the decision point ② message",
        "ask every mark,\nin a separate message",
    ),
}


def _failures(skill: Path, tmp_path: Path, monkeypatch) -> list[str]:
    """Names of the contract tests that fail an assertion against `skill`."""
    monkeypatch.setattr(contract, "SKILL", skill)
    failed = []
    for name, test in inspect.getmembers(contract, inspect.isfunction):
        if not name.startswith("test_"):
            continue
        work = tmp_path / name
        work.mkdir()
        args = {"tmp_path": work} if "tmp_path" in inspect.signature(test).parameters else {}
        try:
            test(**args)
        except AssertionError:
            failed.append(name)
    return failed


def _copy(tmp_path: Path) -> Path:
    return Path(shutil.copytree(contract.SKILL.parent, tmp_path / "write-spec")) / SKILL


def test_writeSpecContract_unchangedCopy_passes(tmp_path, monkeypatch) -> None:
    """The contract tests pass on an unmutated copy, so a failure below is the mutation's."""
    assert _failures(_copy(tmp_path), tmp_path, monkeypatch) == []


@pytest.mark.parametrize("case", sorted(CASES))
def test_writeSpecContract_ruleReversed_fails(case: str, tmp_path, monkeypatch) -> None:
    """At least one contract test fails when the case's rule is reversed."""
    name, original, reversed_rule = CASES[case]
    skill = _copy(tmp_path)
    target = skill.parent / name
    text = target.read_text(encoding="utf-8")
    assert text.count(original) == 1, f"{case}: sentence moved"
    target.write_text(text.replace(original, reversed_rule), encoding="utf-8")
    assert _failures(skill, tmp_path, monkeypatch), f"{case}: no contract test noticed"
