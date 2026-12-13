# coding-style skill contract: four canonical references, no root duplicate,
# engineering-quality boundary, temporary-code applicability (A4), minimal
# comment checker behaviour (A5), and that this contract itself passes (A6).
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

import pytest

from prose_pin import affirms

PLUGIN = Path(__file__).resolve().parents[1]
PROVIDER = PLUGIN / "skills" / "coding-style"
SKILL_MD = PROVIDER / "SKILL.md"
CHECKER = PROVIDER / "scripts" / "checker_minimal.py"
VALIDATOR = PROVIDER / "scripts" / "validate_header.py"
DBT_REFERENCE = PROVIDER / "references" / "dbt-model.md"
REFERENCES = ("python.md", "typescript.md", "shell.md", "swift.md")
DEFERRAL_MARK = "待 dbt 整合後補足"


def _routes_dbt_model(text: str) -> bool:
    return affirms(text, "read", "[references/dbt-model.md](references/dbt-model.md)", "dbt model", "in full")


def _self_check_runs_validator(text: str) -> bool:
    return affirms(
        text, "run", "`python3 <skill-dir>/scripts/validate_header.py <file-or-dir>`",
        "dbt model", "`references/dbt-model.md`",
    )


def test_dbt_route_pins_reject_negated_sentences():
    route = "When you author, edit or review a dbt model, read [references/dbt-model.md](references/dbt-model.md) in full and follow it."
    check = (
        "For a dbt model, run the after-writing steps in `references/dbt-model.md`: its checklist and "
        "`python3 <skill-dir>/scripts/validate_header.py <file-or-dir>`."
    )
    assert _routes_dbt_model(route) and _self_check_runs_validator(check)
    assert not _routes_dbt_model(route.replace("read", "do not read", 1))
    assert not _self_check_runs_validator(check.replace("run", "never run", 1))


def test_skill_routes_dbt_model_to_bundled_reference_and_validator():
    """A1 positive: the entry routes dbt model work to the bundled reference and validator."""
    entry = SKILL_MD.read_text(encoding="utf-8")
    flat = " ".join(entry.split())
    assert DBT_REFERENCE.is_file() and VALIDATOR.is_file()
    description = entry.split("description:", 1)[1].split("user-invocable:", 1)[0]
    assert "dbt SQL models" in description
    assert _routes_dbt_model(flat)
    assert _self_check_runs_validator(" ".join(_self_check().split()))


def test_skill_no_longer_defers_sql_to_dbt_integration():
    """A1 negative: neither the entry nor the skill README defers SQL rules to a later integration."""
    for page in (SKILL_MD, PROVIDER / "README.md"):
        assert DEFERRAL_MARK not in page.read_text(encoding="utf-8"), page.name


def test_bundled_validator_accepts_example_model():
    """A2 positive: the bundled header validator passes the bundled example model."""
    proc = subprocess.run(
        [sys.executable, str(VALIDATOR), str(PROVIDER / "references" / "example-model.sql")],
        capture_output=True, text=True,
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr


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
    flat = " ".join(text.split())
    assert "only when the project already uses one" in flat
    assert "one-shot runner" in flat
    assert "write mode" not in flat
    assert "Report each step's result" in text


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
