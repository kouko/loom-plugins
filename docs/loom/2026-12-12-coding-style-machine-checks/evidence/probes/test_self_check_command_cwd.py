# concern: the Self-check checker command only resolves from inside the skill folder, so an agent running it from the target repo gets "can't open file" and the comment check silently never runs
"""Adversarial probe: run the Self-check comment-checker command, as SKILL.md
writes it, from the working directory of a repository being edited."""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
SKILL_DIR = ROOT / "loom-code" / "skills" / "coding-style"


def test_self_check_checker_command_from_target_repo_cwd_reports_narration(tmp_path):
    """The command named in Self-check, with `<skill-dir>` or
    `${CLAUDE_SKILL_DIR}` resolved to the skill folder, must run from an
    unrelated working directory and flag a change-narration comment."""
    text = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
    self_check = text.split("## Self-check", 1)[1]
    match = re.search(r"`python3 (\S*checker_minimal\.py) <file>`", self_check)
    assert match, "Self-check names no checker_minimal.py command"
    script = match.group(1).replace("<skill-dir>", str(SKILL_DIR))
    script = script.replace("${CLAUDE_SKILL_DIR}", str(SKILL_DIR))
    target = tmp_path / "edited.py"
    target.write_text("count = 0\n# fixed the counter here\ncount += 1\n", encoding="utf-8")
    result = subprocess.run(
        ["python3", script, str(target)],
        cwd=tmp_path,
        capture_output=True,
        text=True,
    )
    assert result.returncode == 1, result.stderr
    assert "change-narration" in result.stdout
