"""Adversarial probes for the bare bundled-script path rule in
`check_contract_citations.py` (`find_bare_script_paths` /
`scan_bare_script_paths`).

The rule's stated contract (its source comment): an interpreter run on a
`scripts/` path with no anchor resolves against the working directory, so a
line running `python`/`python3`/`bash`/`sh` on `scripts/` or `./scripts/` is
flagged, fenced code included. Probes that expose an in-contract gap FAIL;
probes the rule survives pass and stay as regressions.
"""
from __future__ import annotations

from pathlib import Path

import pytest

import check_contract_citations as checker


# --- in-contract commands the rule must flag --------------------------------

@pytest.mark.parametrize(
    "line",
    [
        "env python3 scripts/x.py",
        'bash -c "python3 scripts/x.py"',
        "python3\tscripts/x.py",
        "/usr/bin/python3 scripts/x.py",
        ".venv/bin/python ./scripts/x.py",
        "  sh ./scripts/run.sh --flag",
    ],
    ids=["env", "bash-c", "tab", "abs-interp", "venv", "sh-indented"],
)
def test_bare_script_rule_wrapped_interpreter_flagged(line: str) -> None:
    """Interpreter wrappers and separators the regex already covers."""
    assert checker.find_bare_script_paths(line + "\n") == [1]


@pytest.mark.parametrize(
    "line",
    [
        "python3 -u scripts/x.py",
        "python3 -X utf8 scripts/x.py",
        "python3.12 scripts/x.py",
        'python3 "scripts/x.py"',
        "python3 'scripts/x.py'",
    ],
    ids=["flag-u", "flag-X", "versioned", "dquoted", "squoted"],
)
def test_bare_script_rule_flag_or_quoted_path_flagged(line: str) -> None:
    """An interpreter flag, a versioned interpreter name, or a quoted path still
    runs a bare `scripts/` path relative to the working directory."""
    assert checker.find_bare_script_paths(line + "\n") == [1]


def test_bare_script_rule_line_continued_fence_flagged() -> None:
    """A fenced command wrapped with a backslash continuation is one command;
    agents copy it verbatim, so the continuation line must be flagged."""
    text = "```bash\npython3 \\\n  scripts/x.py --flag\n```\n"
    assert checker.find_bare_script_paths(text) != []


# --- boundary attempts the rule survives ------------------------------------


@pytest.mark.parametrize(
    "line",
    ["uv run scripts/x.py", "node scripts/x.js", "python3 scripts\\x.py",
     "zsh scripts/x.sh", "my-python scripts/x.py", "python3 loom-code/scripts/loom_checker.py",
     "The bundled Python scripts/ folder holds the helpers.",
     "Bash scripts/ live beside the skill."],
    ids=["uv-run", "node", "backslash-sep", "zsh", "hyphen", "plugin-rel",
         "prose-python", "prose-bash"],
)
def test_bare_script_rule_out_of_contract_runner_not_flagged(line: str) -> None:
    """Contract boundary (python/python3/bash/sh on `scripts/`): other runners,
    Windows separators, repo-relative paths and capitalised prose are outside
    it today. A widening of the rule is expected to update this test."""
    assert checker.find_bare_script_paths(line + "\n") == []


def test_bare_script_scan_skill_template_and_agent_in_scope(tmp_path: Path) -> None:
    """Nested skill templates, skill-local agent prompts, loom-code agents and
    plugin references are all scanned; a bundled script's docstring is not."""
    rels = [
        "loom-workflow/skills/v/templates/01-x.md",
        "loom-workflow/skills/d/agents/prompt.md",
        "loom-code/agents/worker.md",
        "loom-workflow/references/r.md",
    ]
    for rel in [*rels, "loom-workflow/skills/v/scripts/tool.py"]:
        path = tmp_path / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("x\npython3 scripts/x.py\n", encoding="utf-8")
    assert checker.scan_bare_script_paths(tmp_path) == sorted(f"{r}:2" for r in rels)


def test_bare_script_scan_empty_repo_returns_empty(tmp_path: Path) -> None:
    assert checker.scan_bare_script_paths(tmp_path) == []
    assert checker.find_bare_script_paths("") == []
