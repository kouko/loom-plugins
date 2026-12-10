#!/usr/bin/env python3
# concern: change-narration regex falsely flags legitimate why-comments containing common verbs such as "updated"
import importlib.util
import sys

spec = importlib.util.spec_from_file_location("cm", "loom-code/skills/coding-style/scripts/checker_minimal.py")
cm = importlib.util.module_from_spec(spec)
sys.modules["cm"] = cm
spec.loader.exec_module(cm)


def test_checker_why_updated_notflagged():
    """A clean why-comment containing "updated" must not be reported as change-narration.

    The change-narration regex matches bare whole-word "updated"/"fixed"/"removed"/"changed"/
    "refactored"/"added", so any comment legitimately using those words (e.g. interface docs or
    why-comments) is wrongly rejected as change narration.
    """
    text = "# We use the updated list because the old one had stale data\nresult = compute()\n"
    findings = cm.check_text(text)
    assert not findings, f"Clean why-comment wrongly flagged: {findings}"
