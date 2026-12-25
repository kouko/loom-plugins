# concern: the recall procedure loses a search command or flag, so past decisions silently stop being found
from pathlib import Path

import pytest


REPO_ROOT = Path(__file__).resolve().parents[3]
SKILL = REPO_ROOT / "loom-workflow/skills/git-memory/SKILL.md"
POINTERS = (
    "protocols/recall.md",
    "protocols/non-loom-pr.md",
    "standards/memory-conventions.md",
)
STRUCTURAL_TOKENS = ("BLOCKED",)
PROTOCOL_TOKENS = {
    "protocols/non-loom-pr.md": [
        "`git log --grep`",
        "memory-grep.sh --verify <ref>",
        "--verify-merged <ref>",
        "--verify-strict <ref>",
    ],
    "protocols/recall.md": [
        "git log -i -E --grep=",
        "--date=short --format='%h %ad %s' -n 20",
        "-n 20 -- <path>",
        "git log --follow --date=short --format='%h %ad %s' -n 20 -- <file>",
        "git show -s --format=%B <sha>",
        "## Decisions",
        "**Nothing relevant**",
    ],
    "standards/memory-conventions.md": [
        "Decision:",
        "Learning:",
        "Gotcha:",
        "Supersedes:",
    ],
}


def test_entrypoint_pointers_resolve_and_structural_tokens_stay():
    """Each file the entrypoint points to exists, and the verdict, commands,
    flags and trailer keys stay. The prose wording is review-only."""
    text = SKILL.read_text(encoding="utf-8")
    normalized_text = " ".join(text.split())

    for pointer in POINTERS:
        assert pointer in text, pointer
        assert (SKILL.parent / pointer).is_file(), pointer
    missing = [token for token in STRUCTURAL_TOKENS if token not in normalized_text]
    assert not missing, f"entrypoint no longer names: {missing}"
    for relative, tokens in PROTOCOL_TOKENS.items():
        contract_text = (SKILL.parent / relative).read_text(encoding="utf-8")
        missing = [token for token in tokens if token not in contract_text]
        assert not missing, f"{relative} no longer names: {missing}"


@pytest.mark.parametrize("relative, steps", [
    ("SKILL.md", (
        "## Invocation policy", "## What to capture", "## Durable Loom lessons",
        "## Compose at each git boundary", "## Privacy gate — fail-closed",
        "](protocols/non-loom-pr.md)", "## Recall routing")),
    ("protocols/compose-commit.md", (
        "### `Supersedes:`", "### Good example", "### Bad examples", "split the commit",
        "**Privacy gate (fail-closed).**", "### All other calls — confirm before finalizing")),
    ("protocols/compose-pr.md", (
        "Identify the caller", "Decide if the PR is memory-worthy", "Choose the diagram format",
        "Draft the durable contribution", "**Privacy gate (fail-closed).**",
        "Apply caller-owned consent")),
])
def test_guides_read_in_execution_order(relative, steps):
    text = " ".join((SKILL.parent / relative).read_text(encoding="utf-8").split())
    assert [text.count(step) for step in steps] == [1] * len(steps)
    assert sorted(steps, key=text.index) == list(steps)


def test_entry_leaves_merge_checks_to_the_non_loom_procedure():
    entry = SKILL.read_text(encoding="utf-8")
    assert "Merge and capture verification" not in entry
    assert "Squash-merge caveat" not in entry
    assert "memory-grep.sh" not in entry


def test_contract_regression_checks_do_not_pin_whole_file_hashes():
    source = Path(__file__).read_text(encoding="utf-8")
    assert "UNCHANGED" + "_CONTRACTS" not in source
    assert "sha" + "256" not in source
