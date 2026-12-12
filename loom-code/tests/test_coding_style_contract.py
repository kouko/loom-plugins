# coding-style skill contract: four canonical references, no root duplicate,
# engineering-quality boundary, temporary-code applicability (A4), minimal
# comment checker behaviour (A5), and that this contract itself passes (A6).
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

import pytest

PLUGIN = Path(__file__).resolve().parents[1]
PROVIDER = PLUGIN / "skills" / "coding-style"
SKILL_MD = PROVIDER / "SKILL.md"
CHECKER = PROVIDER / "scripts" / "checker_minimal.py"
REFERENCES = ("python.md", "typescript.md", "shell.md", "swift.md")


def test_four_canonical_references():
    entry = SKILL_MD.read_text(encoding="utf-8")
    for name in REFERENCES:
        assert (PROVIDER / "references" / name).is_file(), name
        assert f"](references/{name})" in entry, name


def test_no_root_duplicate():
    for name in REFERENCES:
        assert not (PLUGIN / "references" / name).exists(), name


def test_boundary_names_engineering_quality_and_division():
    entry = SKILL_MD.read_text(encoding="utf-8")
    assert "loom-code:engineering-quality" in entry
    assert "coding-style owns comment style and" in entry
    assert "interface documentation (this file)." in entry
    assert "engineering-quality owns naming," in entry
    assert "Rule of Three design-level rules" in entry


def test_applicability_names_temporary_code():
    entry = SKILL_MD.read_text(encoding="utf-8")
    assert "including temporary and throwaway code" in entry
    assert "Temporary code gets the same comment treatment:" in entry


def test_temporary_files_follow_same_rule():
    entry = SKILL_MD.read_text(encoding="utf-8")
    assert "Temporary or throwaway files follow the same four lines above." in entry


def _self_check() -> str:
    entry = SKILL_MD.read_text(encoding="utf-8")
    return entry.split("## Self-check", 1)[1]


def test_self_check_names_machine_checks_not_reading_only():
    # self_check_names_formatter_then_checker
    text = _self_check()
    checker = text.find("python3 <skill-dir>/scripts/checker_minimal.py")
    assert checker != -1
    for command in ("black --check", "prettier --check", "shfmt -d", "swift-format lint"):
        formatter = text.find(command)
        assert formatter != -1 and formatter < checker, command
    # self_check_no_read_only_checking_claim
    assert not re.search(r"checked\b.*\bby reading", text, re.IGNORECASE)
    # self_check_missing_formatter_and_report
    assert "If the formatter is not installed, say it was not run" in text
    assert "Report each step's result" in text


def test_self_check_checker_command_path_resolves():
    match = re.search(r"python3 <skill-dir>/(scripts/\S+\.py)", _self_check())
    assert match
    assert (PROVIDER / match.group(1)).resolve() == CHECKER.resolve()


def test_checker_flags_change_narration_comment(tmp_path):
    p = tmp_path / "narrate.py"
    p.write_text("# fixed the counter increment here\ncount = 0\n", encoding="utf-8")
    proc = subprocess.run(
        [sys.executable, str(CHECKER), str(p)],
        capture_output=True, text=True,
    )
    assert proc.returncode == 1
    assert "change-narration" in proc.stdout


def test_checker_flags_capitalized_restatement_comment(tmp_path):
    p = tmp_path / "capitalized.py"
    p.write_text("# Increment the counter\ncount += 1\n", encoding="utf-8")
    proc = subprocess.run(
        [sys.executable, str(CHECKER), str(p)],
        capture_output=True, text=True,
    )
    assert proc.returncode == 1
    assert "restatement" in proc.stdout


def test_checker_passes_clean_why_only_comments(tmp_path):
    p = tmp_path / "clean.py"
    p.write_text(
        "# The counter must start at zero so resumed scans do not double count.\n"
        "count = 0\n",
        encoding="utf-8",
    )
    proc = subprocess.run(
        [sys.executable, str(CHECKER), str(p)],
        capture_output=True, text=True,
    )
    assert proc.returncode == 0, proc.stdout
