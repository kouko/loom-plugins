#!/usr/bin/env python3
# concern: restatement detection misses comments that merely repeat the next code line, e.g. "# increment the counter" on "count += 1"
import importlib.util
import sys

spec = importlib.util.spec_from_file_location("cm", "loom-code/skills/coding-style/scripts/checker_minimal.py")
cm = importlib.util.module_from_spec(spec)
sys.modules["cm"] = cm
spec.loader.exec_module(cm)


def test_checker_restatement_increment_flagged():
    """A restatement comment must be flagged: "# increment the counter" above "count += 1".

    The language references forbid comments restating what the code does
    (e.g. "`# increment the counter` on `i += 1`), but the checker's restatement
    heuristic misses it because the comment's noun ("counter") is not an exact
    match for the code's word ("count").
    """
    text = "# increment the counter\ncount += 1\n"
    findings = cm.check_text(text)
    assert findings, f"Restatement comment not flagged: {findings}"
