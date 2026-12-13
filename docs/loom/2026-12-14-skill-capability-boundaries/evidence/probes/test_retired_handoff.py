# concern: A surviving skill directs users to a retired handoff mode.
"""Exercise installed entry points and launcher instructions after removal."""

import re
import shutil
from pathlib import Path

import pytest


@pytest.mark.parametrize("mode,consumer", [
    ("prepare", "goal-create/SKILL.md"),
    ("resume", "handoff/references/prepare.md"),
])
def test_handoff_retired_no_stale_mode(tmp_path, mode, consumer):
    """A live invocation or launcher cannot promise a deleted mode."""
    source = Path(__file__).resolve().parents[5] / "loom-workflow/skills"
    for name in ("handoff", "goal-create"):
        shutil.copytree(source / name, tmp_path / name)
    entry = tmp_path / "handoff/SKILL.md"
    route = f"references/{mode}.md"
    row, = [line for line in entry.read_text().splitlines() if route in line]
    entry.write_text(entry.read_text().replace(row, ""))
    (entry.parent / route).unlink()
    assert route not in entry.read_text()
    text = " ".join((tmp_path / consumer).read_text().split())
    assert not re.search(
        rf"loom-workflow:handoff`(?:'s| skill this is its) {mode} mode", text, re.I
    ), consumer
