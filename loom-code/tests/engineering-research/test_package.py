# concern: source-policy guidance can become unreachable or nonportable when bundled references drift.
"""Portable package invariants, not proof of research-agent behavior."""

import os
from pathlib import Path
import re
import subprocess

import yaml


PACKAGE = Path(__file__).resolve().parents[2] / "skills" / "engineering-research"
RESOURCES = {
    "references/research-methods.md",
    "references/source-policy.md",
    "references/evaluation-selection.md",
    "references/structured-relations.md",
    "references/preservation.md",
    "templates/research.md",
}


def test_bundled_resources_are_flat_and_all_links_resolve():
    entry = PACKAGE / "SKILL.md"
    assert entry.is_file()
    for resource in RESOURCES:
        assert (PACKAGE / resource).is_file(), resource
    for path in PACKAGE.rglob("*"):
        if path.is_file():
            assert len(path.relative_to(PACKAGE).parts) <= 2, path
            text = path.read_text()
            assert "/Users/" not in text
            for target in re.findall(r"\[[^\]]*\]\(([^)]+)\)", text):
                if "://" not in target and not target.startswith("#"):
                    assert (path.parent / target.split("#")[0]).is_file(), target


def test_research_template_has_flat_portable_metadata():
    text = (PACKAGE / "templates/research.md").read_text()
    metadata = yaml.safe_load(text.split("---", 2)[1])
    assert set(metadata) == {"title", "type", "status", "created", "updated", "tags"}
    assert metadata["type"] == "loom-research"
    assert metadata["status"] in {"in-progress", "concluded", "superseded"}
    assert metadata["tags"] == ["loom/research"]
    assert metadata["created"] == metadata["updated"] == "YYYY-MM-DD"
    assert all(not isinstance(value, dict) for value in metadata.values())


def test_research_template_opens_with_conclusion_and_ends_with_sources():
    text = (PACKAGE / "templates/research.md").read_text()
    assert re.findall(r"^## ([\w ]+?)(?: \(optional.*\))?$", text, re.M) == [
        "Conclusion",
        "Question and scope",
        "Method and rationale",
        "Findings",
        "Structural relationships",
        "Decision impact",
        "Limitations and open questions",
        "Sources",
    ]


def test_both_research_templates_share_grouped_sources_with_required_fields():
    design = PACKAGE.parents[2] / "loom-design/skills/design-research"
    sections = [
        (package / "templates/research.md").read_bytes().partition(b"\n## Sources\n")[2]
        for package in (PACKAGE, design)
    ]
    assert sections[0] and sections[0] == sections[1]
    text = sections[0].decode()
    assert re.findall(r"^### (.+)$", text, re.M) == [
        "External sources",
        "Repository sources",
        "User statements",
    ]
    (entry,) = re.findall(r"```text\n(.*?)```", text, re.S)
    for field in ("Title", "publisher", "URL or relative"):
        assert field in entry, field
    assert re.findall(r"^  ([A-Z][a-z ]+):", entry, re.M) == [
        "Kind", "Support", "Version or date", "Read", "Language", "Inspected",
        "Conditions and limits",
    ]
    table_intro = text.partition("\n\n| Code that was read")[0].rpartition("\n\n")[2]
    for term in ("path", "line", "function", "tag"):
        assert term in table_intro, term
    rows = dict(re.findall(r"^\| (.+?) \| (.+) \|$", text, re.M))
    for code, required in {
        "Committed file": ("commit on the main branch",),
        "uncommitted": ("commit at reading time", "includes uncommitted changes",
                        "not on the main branch", "quote"),
        "Another project": ("repository name", "commit", "link"),
        "Installed package": ("name", "version", "commit unknown"),
    }.items():
        (record,) = [value for key, value in rows.items() if code in key]
        for term in required:
            assert term in record, (code, term)


def test_both_research_skills_share_the_same_main_branch_section():
    design = PACKAGE.parents[2] / "loom-design/skills/design-research"
    heading = b"\n## Get the note to the main branch\n"
    sections = [
        (package / "SKILL.md").read_bytes().partition(heading)[2].partition(b"\n## ")[0]
        for package in (PACKAGE, design)
    ]
    assert sections[0].strip() and sections[0] == sections[1]


def test_entry_routes_every_core_resource_directly():
    text = (PACKAGE / "SKILL.md").read_text()
    targets = set(re.findall(r"\[[^\]]*\]\(([^)]+)\)", text))
    assert RESOURCES <= targets
    metadata = yaml.safe_load(text.split("---", 2)[1])
    assert metadata["name"] == PACKAGE.name
    assert metadata["description"].strip()


def test_code_owns_the_only_discoverable_package_without_design_routing():
    root = Path(__file__).resolve().parents[3]
    assert PACKAGE == root / "loom-code/skills/engineering-research"
    assert not (root / "loom-workflow/skills/engineering-research").exists()
    for path in (root / "loom-design/skills").rglob("*.md"):
        assert "engineering-research" not in path.read_text(), path
    code_router = (root / "loom-code/skills/using-loom-code/SKILL.md").read_text()
    assert "[engineering-research](../engineering-research/SKILL.md)" in code_router
    workflow_router = root / "loom-workflow/skills/using-loom-workflow/SKILL.md"
    assert "engineering-research" not in workflow_router.read_text()


def test_code_stations_delegate_research_to_their_bundled_skill():
    root = Path(__file__).resolve().parents[3]
    for station in ("write-plan", "build", "closing-review", "ship", "maintain"):
        owner = "references/implementation.md" if station == "build" else "SKILL.md"
        text = (root / "loom-code/skills" / station / owner).read_text()
        calls = set(re.findall(r"`(loom-[\w-]+:engineering-research)`", text))
        assert calls == {"loom-code:engineering-research"}, station


def _discovery_section(number):
    text = (PACKAGE / "references/discovery-guide.md").read_text()
    return re.search(rf"^### {number}\. .*?(?=^##)", text, re.M | re.S).group()


def _run_security_block(tmp_path, curl_body):
    curl = tmp_path / "curl"
    curl.write_text(f"#!/bin/sh\n{curl_body}\n")
    curl.chmod(0o755)
    (block,) = re.findall(r"```bash\n(.*?)```", _discovery_section(5), re.S)
    block = block.replace("<pkg>", "jinja2").replace("<version>", "2.4.1")
    env = {**os.environ, "PATH": f"{tmp_path}{os.pathsep}{os.environ['PATH']}"}
    return subprocess.run(
        ["bash", "-c", block], env=env, capture_output=True, text=True, timeout=30
    )


def test_security_check_failure_is_visible_and_never_looks_clean(tmp_path):
    # Like curl on an HTTP error: a failure only with -f, explained only with -S.
    stub = """for arg; do case $arg in --*) ;; -*) flags="$flags$arg";; esac; done
case $flags in *S*) echo 'curl: (22) error 503' >&2;; esac
case $flags in *f*) exit 22;; esac
echo '{"message":"unavailable"}'"""
    result = _run_security_block(tmp_path, stub)
    assert result.returncode != 0
    assert result.stdout == ""
    assert "error 503" in result.stderr

    rows = re.findall(r"^\| (.*?) \| (.*) \|$", _discovery_section(5), re.M)
    for cause in ("unconfirmed name or version", "non-zero exit"):
        (record,) = [record for outcome, record in rows if cause in outcome]
        assert record.startswith('"Not checked"'), cause
        assert 'never "no known advisory"' in record, cause
    (outcome,) = [outcome for outcome, record in rows if record == "No known advisory"]
    assert "for a confirmed name and version" in outcome


def test_security_check_shows_advisories_for_the_exact_version(tmp_path):
    advisory = '{"vulns":[{"id":"GHSA-test","summary":"escape"}]}'
    # The stub answers clean unless the request names the version, as OSV would.
    result = _run_security_block(
        tmp_path,
        f"""case "$*" in *'"version":"2.4.1"'*) echo '{advisory}';; *) echo '{{}}';; esac""",
    )
    assert result.returncode == 0
    assert result.stdout.strip() == advisory


def test_starred_repo_read_does_not_request_the_nonexistent_files_field():
    assert not re.search(r"--json[ =]\S*\bfiles\b", _discovery_section(7))
