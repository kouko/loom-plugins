# concern: coding-style's dbt copy can drift from loom-workflow's dbt-model-style (a changed or source-only file) while every other check stays green
from __future__ import annotations

import shutil
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
DBT_SKILL = REPO / "loom-workflow" / "skills" / "dbt-model-style"
CODING_STYLE = REPO / "loom-code" / "skills" / "coding-style"

BODY_COPY = "references/dbt-model.md"
LINK_SOURCE = "](references/model-header.md)"
LINK_COPY = "](model-header.md)"
SAME_PATH_FILES = (
    "references/dotstar-passthrough.md",
    "references/example-model.sql",
    "references/model-header.md",
    "checklists/dbt-model-self-check.md",
    "scripts/validate_header.py",
)
# SKILL.md maps to BODY_COPY; README.md describes the source skill and has no copy.
UNCOPIED_SOURCE_FILES = ("SKILL.md", "README.md")


def _skill_body(skill_md: str) -> str:
    _, _, rest = skill_md.split("---\n", 2)
    return rest.lstrip("\n")


def copy_differences(source: Path, copy: Path) -> list[str]:
    """Return copy-side paths that are missing or differ from the dbt-model-style source."""
    differing = []
    body_copy = copy / BODY_COPY
    expected_body = _skill_body((source / "SKILL.md").read_text(encoding="utf-8"))
    expected_body = expected_body.replace(LINK_SOURCE, LINK_COPY)
    if not body_copy.is_file() or body_copy.read_text(encoding="utf-8") != expected_body:
        differing.append(BODY_COPY)
    source_files = sorted(
        path.relative_to(source).as_posix()
        for path in source.rglob("*")
        if path.is_file() and "__pycache__" not in path.parts
    )
    unlisted = [
        relative
        for relative in source_files
        if relative not in UNCOPIED_SOURCE_FILES and relative not in SAME_PATH_FILES
    ]
    for relative in (*SAME_PATH_FILES, *unlisted):
        copied = copy / relative
        if not copied.is_file() or copied.read_bytes() != (source / relative).read_bytes():
            differing.append(relative)
    return differing


def test_copies_match_dbt_model_style() -> None:
    assert copy_differences(DBT_SKILL, CODING_STYLE) == []


def test_identity_check_reports_differing_file(tmp_path: Path) -> None:
    source = tmp_path / "source"
    copy = tmp_path / "copy"
    shutil.copytree(DBT_SKILL, source)
    (copy / "references").mkdir(parents=True)
    (copy / BODY_COPY).write_text(
        "# Body\n\nSee [header](model-header.md).\n", encoding="utf-8"
    )
    (source / "SKILL.md").write_text(
        "---\nname: x\n---\n\n# Body\n\nSee [header](references/model-header.md).\n",
        encoding="utf-8",
    )
    for relative in SAME_PATH_FILES:
        (copy / relative).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source / relative, copy / relative)
    mutated = copy / "references/example-model.sql"
    data = bytearray(mutated.read_bytes())
    data[0] ^= 0x01
    mutated.write_bytes(bytes(data))

    assert copy_differences(source, copy) == ["references/example-model.sql"]


def test_identity_check_reports_source_only_file(tmp_path: Path) -> None:
    source = tmp_path / "source"
    copy = tmp_path / "copy"
    shutil.copytree(DBT_SKILL, source)
    shutil.copytree(CODING_STYLE, copy)
    (source / "references" / "new-rule.md").write_text(
        "# New rule\n\nEvery staging model MUST declare a grain.\n", encoding="utf-8"
    )

    assert copy_differences(source, copy) == ["references/new-rule.md"]
