from pathlib import Path


ROOT = Path(__file__).resolve().parents[2] / "skills" / "git-memory"
MEMORY_PR = (ROOT / "protocols/compose-pr.md").read_text(encoding="utf-8")


def test_pr_composition_contract() -> None:
    assert "](protocols/compose-pr.md)" in (ROOT / "SKILL.md").read_text(encoding="utf-8")
    assert "gh pr create" in MEMORY_PR
    assert "Privacy-Bypass-Reason:" in MEMORY_PR
    for path in ROOT.rglob("*.md"):
        if path.name != "compose-pr.md" and not path.name.startswith("README"):
            assert "Non-Loom placement and anchoring" not in path.read_text(encoding="utf-8")


def test_git_memory_contributes_without_competing_top_level_schema() -> None:
    assert "Claude Code's standard" not in MEMORY_PR
    contextual = (
        "## Context", "## Intended outcome", "## Scope", "## Decisions",
        "## Implementation", "## Behaviour change", "## Verification",
        "## Risks and rollback", "## Follow-ups",
    )
    assert not all(any(line == heading for line in MEMORY_PR.splitlines())
                   for heading in contextual)


def test_current_surfaces_do_not_restore_legacy_publication_ledgers() -> None:
    assert "review.json" not in MEMORY_PR
    assert "probe ledger" not in MEMORY_PR


def test_git_memory_defers_loom_consent_and_schema_to_ship() -> None:
    assert "loom-code:finishing-a-development-branch" not in MEMORY_PR
