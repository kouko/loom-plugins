# concern: a trimmed commit entry lets a memory-bearing commit skip its procedure or loses a rule that routine commits need
from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "loom-code/scripts"))
from prose_pin import affirms  # noqa: E402


def test_delegated_heading_precedes_direct_heading_in_commit_protocol_only() -> None:
    root = Path(__file__).resolve().parents[2] / "skills" / "git-memory"
    owner = root / "protocols/compose-commit.md"
    assert "](protocols/compose-commit.md)" in (root / "SKILL.md").read_text(encoding="utf-8")
    commit_protocol = owner.read_text(encoding="utf-8")
    assert "Privacy-Bypass-Reason:" in commit_protocol
    pin = ("Apply", "protocols/privacy-judge-spec.md", "Privacy-Bypass-Reason:",
           "exact commit message being scanned")
    assert affirms(" ".join(commit_protocol.split()), *pin)
    sample = " ".join(pin) + "."
    assert affirms(sample, *pin)
    assert not affirms("Never " + sample, *pin)
    assert "local publication record" not in " ".join(commit_protocol.split())
    delegated_heading = "### Delegated loom close-out exception"
    direct_heading = "### All other calls — confirm before finalizing"
    assert delegated_heading in commit_protocol
    assert commit_protocol.index(delegated_heading) < commit_protocol.index(direct_heading)
    for path in root.rglob("*.md"):
        if path != owner and not path.name.startswith("README"):
            assert "Delegated loom close-out exception" not in path.read_text(encoding="utf-8")


@pytest.mark.parametrize("pin", [
    ("Finish", "commit with empty memory", "from this file alone"),
    ("Explain", "**why**", "commit body"),
    ("Limit", "subject to 72 characters", "wrap the body at 72"),
    ("consider", "ASCII diagram", "architecture, data flow or state transitions"),
    ("Apply", "shared privacy gate to every final text", "routine changes with empty memory"),
    ("match", "row below", "memory-bearing commit or any PR", "follow the procedure in full"),
    ("reads", "standards/memory-conventions.md",
     "Only a memory-bearing commit or any non-Loom PR also reads"),
    ("classify memory", "\"Non-Loom PRs and merges\"", "At `gh pr merge`",
     "for a non-Loom PR using the generic carriers"),
])
def test_entry_finishes_routine_commits_and_routes_the_rest(pin) -> None:
    root = Path(__file__).resolve().parents[2] / "skills" / "git-memory"
    entry = " ".join((root / "SKILL.md").read_text(encoding="utf-8").split())
    assert affirms(entry, *pin)
    sample = " ".join(pin) + "."
    assert affirms(sample, *pin)
    assert not affirms("Never " + sample, *pin)
