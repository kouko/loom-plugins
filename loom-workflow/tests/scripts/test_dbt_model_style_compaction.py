from pathlib import Path
import sys
import re
import shutil

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "loom-code/scripts"))
from prose_pin import affirms  # noqa: E402


SKILL = (
    Path(__file__).resolve().parents[2]
    / "skills"
    / "dbt-model-style"
    / "SKILL.md"
)
POINTERS = (
    "references/dotstar-passthrough.md",
    "checklists/dbt-model-self-check.md",
    "scripts/validate_header.py",
)
STRUCTURAL_TOKENS = (
    "UPPERCASE",
    "USING (key)",
    "YAML frontmatter",
    "Consumer layers",
    "LISTAGG",
    "UNION ALL",
    "target.type=='redshift'",
    "not `materialization`",
    "python <skill-dir>/scripts/validate_header.py models/",
    "python <skill-dir>/scripts/validate_header.py --manifest target/manifest.json models/",
)


def _header_owner(skill):
    entry = (skill / "SKILL.md").read_text(encoding="utf-8")
    routes = re.findall(r"\[[^\]]+\]\((references/model-header\.md)\)", entry)
    assert len(routes) == 1, "one direct complete header-convention route"
    return skill / routes[0]


def _validate_header_ownership(skill):
    owner = _header_owner(skill)
    # Original convention: YAML 1.1 treats bare on as a boolean key.
    rule = "**Use `join_on`, not `on`**"
    assert rule in owner.read_text(encoding="utf-8")
    for document in [skill / "SKILL.md", *(skill / "references").glob("*.md")]:
        if document != owner:
            assert rule not in document.read_text(encoding="utf-8")
    return owner


def test_header_field_edit_changes_only_its_convention(tmp_path):
    skill = tmp_path / "dbt-model-style"
    shutil.copytree(SKILL.parent, skill)
    owner = _validate_header_ownership(skill)
    before = {p.relative_to(skill): p.read_bytes() for p in skill.rglob("*") if p.is_file()}
    with owner.open("a", encoding="utf-8") as stream:
        stream.write("\nDocument optional header fields beside the layered field requirements.\n")
    assert _header_owner(skill).read_bytes() != before[owner.relative_to(skill)]
    _validate_header_ownership(skill)
    assert {p.relative_to(skill) for p in skill.rglob("*") if p.is_file()
            and p.read_bytes() != before[p.relative_to(skill)]} == {owner.relative_to(skill)}


def test_header_rule_leaks_to_sql_entry_or_sibling_are_rejected(tmp_path):
    skill = tmp_path / "dbt-model-style"
    shutil.copytree(SKILL.parent, skill)
    owner = _validate_header_ownership(skill)
    rule = "**Use `join_on`, not `on`**"
    sibling = next(p for p in (skill / "references").glob("*.md") if p != owner)
    for target in (skill / "SKILL.md", sibling):
        pristine = target.read_text(encoding="utf-8")
        target.write_text(pristine + "\n" + rule + "\n", encoding="utf-8")
        assert target.read_text(encoding="utf-8") != pristine
        with pytest.raises(AssertionError):
            _validate_header_ownership(skill)
        target.write_text(pristine, encoding="utf-8")


def test_global_sql_comment_rule_is_shared_not_header_owned(tmp_path):
    rule = "- **MUST — every `/* */` must be closed.** An unclosed `/* ==` makes the rest of the file get eaten as comment text, breaking Redshift parsing and `dbt run`."
    skill = tmp_path / "dbt-model-style"
    shutil.copytree(SKILL.parent, skill)
    entry = skill / "SKILL.md"
    owner = _header_owner(skill)

    def validate():
        assert entry.read_text(encoding="utf-8").count(rule) == 1
        assert rule not in owner.read_text(encoding="utf-8")

    validate()
    for target, replacement in ((entry, entry.read_text(encoding="utf-8").replace(rule, "")),
                                (owner, owner.read_text(encoding="utf-8") + "\n" + rule)):
        pristine = target.read_text(encoding="utf-8")
        target.write_text(replacement, encoding="utf-8")
        with pytest.raises(AssertionError):
            validate()
        target.write_text(pristine, encoding="utf-8")


def test_bounded_config_or_schema_edit_loads_header_sync_guidance():
    text = SKILL.read_text(encoding="utf-8")
    route = text.split("## 5. The header:", 1)[1].split("\n---", 1)[0]

    def requires_sync_owner(body):
        before, after = body.split("[the complete header convention](references/model-header.md)", 1)
        return (affirms(body, "read", "[the complete header convention]")
                and "changing `config` or the schema" in " ".join(before.split())
                and "nor changes config or schema" in " ".join(after.split()))

    # A bounded upstream schema/source replacement still checks header.sources;
    # direct header edits are not the only reason to obtain the convention.
    assert requires_sync_owner(route)
    assert not requires_sync_owner(route.replace("changing\n`config` or the schema", "changing unrelated formatting"))
    assert not requires_sync_owner(route.replace("nor changes config or schema", ""))
    assert not requires_sync_owner(route.replace(", read\n", ", do not read\n"))
    owner = _header_owner(SKILL.parent).read_text(encoding="utf-8")
    assert "when `config` (`sort` / `tags`) or the schema changes" in owner
    assert "especially `grain` / `keys` / `sources`" in owner


def test_entrypoint_pointers_resolve_and_structural_tokens_stay():
    """Each file the entrypoint points to exists, and its SQL keywords, labels
    and commands stay, including the working-language header contract."""
    text = SKILL.read_text(encoding="utf-8") + "\n" + _header_owner(SKILL.parent).read_text(encoding="utf-8")

    for pointer in POINTERS:
        assert pointer in text, pointer
        assert (SKILL.parent / pointer).is_file(), pointer
    missing = [token for token in STRUCTURAL_TOKENS if token not in text]
    assert not missing, f"entrypoint no longer names: {missing}"

    flat = " ".join(text.split())
    example = "`title` (use the user's working language for the model name)."
    rule = ("use", "the user's working language", "`title`")
    assert affirms(example, *rule)
    assert not affirms(example.replace("use", "do not use"), *rule)
    title_rule = next(line for line in text.splitlines() if line.startswith("- **All layers MUST**:"))
    assert affirms(title_rule, *rule)
    assert "`title` (the Chinese name" not in flat
    assert affirms(flat, "Write", "frontmatter *values*", "user's working language")
    assert "examples in this doc stay in Chinese as a demonstration" in flat
    assert "title:   區域 B 每日指標值（雙來源合併）" in text
