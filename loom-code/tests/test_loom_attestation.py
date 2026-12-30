# concern: Protected rule documents must not receive narrow-change waivers.
from __future__ import annotations

import subprocess
import hashlib
import json
import os
import sys
import yaml
from io import StringIO
from pathlib import Path

import external_review
import pytest
from loom_checker import attestation as attestation_module
from loom_checker import digest, probes, reviewers, verification
from loom_checker.command_handlers import finalize, reviewer_count
from loom_checker.helpers import UsageError
from test_probe_attribution import prerequisite_repo
from test_selection_finalize import CHANGE as PROBE_CHANGE, graduate, skip_acceptance_test


CHANGE = "2026-09-08-example"


def git(repo: Path, *args: str) -> str:
    return subprocess.run(
        ["git", "-C", str(repo), *args], check=True, capture_output=True, text=True
    ).stdout.strip()


def commit(repo: Path, message: str) -> str:
    git(repo, "add", ".")
    git(repo, "commit", "-q", "-m", message)
    return git(repo, "rev-parse", "HEAD")


def repo_with_content(tmp_path: Path) -> Path:
    repo = tmp_path / "repo"
    repo.mkdir()
    git(repo, "init", "-q")
    git(repo, "config", "user.email", "test@example.com")
    git(repo, "config", "user.name", "Test")
    (repo / "src.py").write_text("VALUE = 1\n", encoding="utf-8")
    kickoff = repo / "docs/loom/KICKOFF-DEFAULTS.md"
    kickoff.parent.mkdir(parents=True, exist_ok=True)
    kickoff.write_text("- package-tests: python3 -m pytest -q — fixture (2026-09-08)\n")
    commit(repo, "initial")
    return repo


def manifest() -> dict:
    return {"publication_only_paths": ["docs/loom/<change-id>/attestation.json"]}


def complete(repo: Path, **row) -> dict:
    """A passing verdict on the repo's HEAD, as its reviewer returns it."""
    head = git(repo, "rev-parse", "HEAD")
    return {"model": "test", "verdict": "PASS", "findings": [],
            "reviewed_sha": head, "review_target_sha": head,
            "dimension_scores": dict.fromkeys(
                reviewers._REVIEW_DIMENSIONS[row["lens"]], "PASS"), **row}


PROBE = f"docs/loom/{CHANGE}/evidence/probes/test_probe.py"


def commit_probe(repo: Path) -> str:
    """Commit a probe program where the protocol puts one, and the recorded
    skip that stands in for an acceptance report.

    `finalize-review` runs only an artifact committed there, so that every
    program it executes is one `adversarial.proportionate` has counted.
    """
    path = repo / PROBE
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        "# concern: the fixture's own adversarial run\nprint('probe')\n",
        encoding="utf-8",
    )
    skip_acceptance_test(repo, CHANGE)
    commit(repo, "probe program")
    return PROBE


def test_functional_digest_ignores_declared_publication_paths(tmp_path: Path) -> None:
    repo = repo_with_content(tmp_path)
    before = git(repo, "rev-parse", "HEAD")
    evidence = repo / f"docs/loom/{CHANGE}/attestation.json"
    evidence.parent.mkdir(parents=True)
    evidence.write_text('{"content_digest":"old"}\n', encoding="utf-8")
    after = commit(repo, "publication evidence")

    assert digest.functional_content_digest(repo, before, CHANGE, manifest()) == \
        digest.functional_content_digest(repo, after, CHANGE, manifest())


def test_functional_mutation_invalidates_digest(tmp_path: Path) -> None:
    repo = repo_with_content(tmp_path)
    before = git(repo, "rev-parse", "HEAD")
    (repo / "src.py").write_text("VALUE = 2\n", encoding="utf-8")
    after = commit(repo, "functional change")

    assert digest.functional_content_digest(repo, before, CHANGE, manifest()) != \
        digest.functional_content_digest(repo, after, CHANGE, manifest())


def test_another_changes_attestation_is_functional_content(tmp_path: Path) -> None:
    repo = repo_with_content(tmp_path)
    before = git(repo, "rev-parse", "HEAD")
    other = repo / "docs/loom/another-change/attestation.json"
    other.parent.mkdir(parents=True)
    other.write_text("{}\n", encoding="utf-8")
    after = commit(repo, "other evidence")

    assert digest.functional_content_digest(repo, before, CHANGE, manifest()) != \
        digest.functional_content_digest(repo, after, CHANGE, manifest())


def matching_attestation(repo: Path) -> dict:
    command = "python3 -m pytest -q"
    adversarial = "python3 src.py"
    return {
        "schema": "loom-attestation/v1",
        "change_id": CHANGE,
        "content_digest": digest.functional_content_digest(
            repo, git(repo, "rev-parse", "HEAD"), CHANGE, manifest()
        ),
        "executions": [{
            "kind": "package-tests", "command": command, "artifact": "",
            "result": "pass", "command_digest": hashlib.sha256(command.encode()).hexdigest(),
        }, {
            "kind": "adversarial", "command": adversarial, "artifact": "src.py",
            "result": "pass", "command_digest": hashlib.sha256(adversarial.encode()).hexdigest(),
        }],
        "verdicts": [{
            "reviewer": "reviewer-1", "vendor": "openai", "model": "test",
            "lens": "code", "verdict": "PASS", "findings": [],
        }, {
            "reviewer": "reviewer-2", "vendor": "other", "model": "test",
            "lens": "code", "verdict": "PASS", "findings": [],
        }],
        "findings": [],
    }


def test_matching_attestation_validates_without_executing_commands(tmp_path: Path) -> None:
    repo = repo_with_content(tmp_path)
    failures = attestation_module.validate_attestation(
        repo, git(repo, "rev-parse", "HEAD"), CHANGE, matching_attestation(repo), manifest()
    )
    assert failures == []


def test_well_formed_forged_attestation_fails_closed(tmp_path: Path) -> None:
    repo = repo_with_content(tmp_path)
    attestation = matching_attestation(repo)
    attestation["executions"][0]["command_digest"] = "0" * 64
    failures = attestation_module.validate_attestation(
        repo, git(repo, "rev-parse", "HEAD"), CHANGE, attestation, manifest()
    )
    assert any("command digest" in reason for _, reason in failures)


def test_package_execution_must_match_declared_command(tmp_path: Path) -> None:
    repo = repo_with_content(tmp_path)
    attestation = matching_attestation(repo)
    attestation["executions"][0]["command"] = "true"
    attestation["executions"][0]["command_digest"] = hashlib.sha256(b"true").hexdigest()
    failures = attestation_module.validate_attestation(
        repo, git(repo, "rev-parse", "HEAD"), CHANGE, attestation, manifest()
    )
    assert any("declared package command" in reason for _, reason in failures)


def test_attestation_requires_two_reviewers_and_adversarial_execution(tmp_path: Path) -> None:
    repo = repo_with_content(tmp_path)
    attestation = matching_attestation(repo)
    attestation["verdicts"] = attestation["verdicts"][:1]
    failures = attestation_module.validate_attestation(
        repo, git(repo, "rev-parse", "HEAD"), CHANGE, attestation, manifest()
    )
    assert any("two distinct reviewers" in reason for _, reason in failures)
    attestation = matching_attestation(repo)
    attestation["executions"] = attestation["executions"][:1]
    failures = attestation_module.validate_attestation(
        repo, git(repo, "rev-parse", "HEAD"), CHANGE, attestation, manifest()
    )
    assert any("adversarial step left no outcome" in reason for _, reason in failures)


@pytest.mark.parametrize("keep_program, reason", [(True, "no attack survived"), (False, " ")])
def test_recorded_no_program_needs_a_reason_and_no_program(
    tmp_path: Path, keep_program: bool, reason: str,
) -> None:
    repo = repo_with_content(tmp_path)
    attestation = matching_attestation(repo)
    kept = attestation["executions"] if keep_program else attestation["executions"][:1]
    attestation["executions"] = [*kept, {"kind": "adversarial", "no_program": reason}]
    failures = attestation_module.validate_attestation(
        repo, git(repo, "rev-parse", "HEAD"), CHANGE, attestation, manifest()
    )
    assert any("no-program" in message for _, message in failures), failures


def test_reviewer_floor_is_one_only_for_narrow_low_risk_paths() -> None:
    change_paths = {
        f"docs/loom/intent/{CHANGE}.md",
        f"docs/loom/{CHANGE}/plan.md",
        "loom-code/scripts/test_example.py",
        "docs/guide.md",
    }
    assert reviewers.reviewer_floor_for_paths(change_paths, CHANGE) == 1
    # Adding a test is low risk, so the floor is one; it is still a file the
    # suite executes, so the delta is not narrow and skips no step.
    assert reviewers.is_narrow_delta(change_paths, CHANGE) is False
    assert reviewers.is_narrow_delta(
        change_paths - {"loom-code/scripts/test_example.py"}, CHANGE
    ) is True

    for protected in (
        "src.py",
        "loom-code/skills/closing-review/SKILL.md",
        "loom-code/agents/reviewer.md",
        "loom-code/contract/manifest.yaml",
        "loom-code/hooks/hooks.json",
        "docs/loom/KICKOFF-DEFAULTS.md",
        "AGENTS.md",
        "CLAUDE.md",
        "DESIGN.md",
        "PRINCIPLES.md",
        "ARCHITECTURE.md",
        "docs/architecture.md",
        "unknown.bin",
        f"docs/loom/{CHANGE}/../../src.py",
        "tests/skills/SKILL.md",
        "tests/hooks/hooks.json",
        "tests/contract/manifest.yaml",
    ):
        assert reviewers.reviewer_floor_for_paths(
            change_paths | {protected}, CHANGE
        ) == 2
        assert reviewers.is_narrow_delta(change_paths | {protected}, CHANGE) is False
        assert reviewers.is_narrow_delta({protected}, CHANGE) is False


def test_reviewer_floor_is_two_when_the_delta_removes_a_test() -> None:
    """Adding a check is low risk; removing one changes what the repository
    can still catch, so it keeps the default two reviewers."""
    change_paths = {
        f"docs/loom/intent/{CHANGE}.md",
        "loom-code/scripts/test_example.py",
        "docs/guide.md",
    }
    removed = {"loom-code/scripts/test_example.py"}
    assert reviewers.reviewer_floor_for_paths(change_paths, CHANGE, removed) == 2
    assert reviewers.is_narrow_delta(change_paths, CHANGE, removed) is False
    assert reviewers.reviewer_floor_for_paths(change_paths, CHANGE) == 1


def test_is_narrow_delta_returns_false_for_mixed_delta() -> None:
    """A delta with code changes is not narrow."""
    change_paths = {
        f"docs/loom/intent/{CHANGE}.md",
        f"docs/loom/{CHANGE}/plan.md",
        "loom-code/scripts/some_code.py",
    }
    assert reviewers.is_narrow_delta(change_paths, CHANGE) is False
    assert reviewers.reviewer_floor_for_paths(change_paths, CHANGE) == 2


def test_matching_low_risk_attestation_accepts_one_reviewer(tmp_path: Path) -> None:
    repo = repo_with_content(tmp_path)
    git(repo, "switch", "-q", "-c", "feature")
    guide = repo / "docs/guide.md"
    guide.parent.mkdir(parents=True, exist_ok=True)
    guide.write_text("Clarified usage.\n", encoding="utf-8")
    commit(repo, "docs")
    attestation = matching_attestation(repo)
    attestation["verdicts"] = attestation["verdicts"][:1]

    assert attestation_module.validate_attestation(
        repo, git(repo, "rev-parse", "HEAD"), CHANGE, attestation, manifest()
    ) == []


def test_skipped_plan_intent_selection_requires_outside_reviewer(
    tmp_path: Path, monkeypatch,
) -> None:
    repo = repo_with_content(tmp_path)
    git(repo, "switch", "-q", "-c", "feature")
    intent = repo / f"docs/loom/intent/{CHANGE}.md"
    intent.parent.mkdir(parents=True, exist_ok=True)
    intent.write_text(
        "## Constraints\n- user-decided — second-vendor selection-confirmed: claude\n",
        encoding="utf-8",
    )
    commit(repo, "record outside choice without plan")
    assert not (repo / f"docs/loom/{CHANGE}/plan.md").exists()
    monkeypatch.chdir(repo)
    out = StringIO()
    assert reviewer_count.cmd_reviewer_count([CHANGE], out, StringIO()) == 0
    assert out.getvalue() == "2\n"

    evidence = matching_attestation(repo)
    evidence["verdicts"] = evidence["verdicts"][:1]
    head = git(repo, "rev-parse", "HEAD")
    assert any("two distinct reviewers" in reason for _, reason in
               attestation_module.validate_attestation(repo, head, CHANGE,
                                                       evidence, manifest()))
    review_input = tmp_path / "review-input.json"
    review_input.write_text(json.dumps({"verdicts": evidence["verdicts"],
                                        "findings": [], "adversarial": []}),
                            encoding="utf-8")
    assert any("two distinct reviewers" in reason for _, reason in
               finalize._finalize(repo, CHANGE, ["--input", str(review_input)], StringIO()))
    evidence["verdicts"].append({"reviewer": "second", "vendor": "anthropic",
                                 "model": "sonnet", "lens": "code",
                                 "verdict": "PASS", "findings": []})
    assert any("outside execution" in reason for _, reason in
               attestation_module.validate_attestation(repo, head, CHANGE,
                                                       evidence, manifest()))
    review_input.write_text(json.dumps({"verdicts": evidence["verdicts"],
                                        "findings": [], "adversarial": []}),
                            encoding="utf-8")
    assert any("outside execution" in reason for _, reason in
               finalize._finalize(repo, CHANGE, ["--input", str(review_input)], StringIO()))

    plan = repo / f"docs/loom/{CHANGE}/plan.md"
    plan.parent.mkdir(parents=True, exist_ok=True)
    plan.write_text("## Risks\n- user-decided — second-vendor selection-confirmed: codex (draft)\n")
    commit(repo, "create plan without changing outside choice")
    assert reviewers.selected_outside_family(repo, CHANGE) == "anthropic"
    out = StringIO()
    assert reviewer_count.cmd_reviewer_count([CHANGE], out, StringIO()) == 0
    assert out.getvalue() == "2\n"
    plan.write_text("## Risks\n- user-decided — second-vendor selection-confirmed: codex\n")
    commit(repo, "plan overrides intent selection")
    assert reviewers.selected_outside_family(repo, CHANGE) == "openai"


@pytest.mark.parametrize("name, family", [
    ("codex", "openai"), ("openai", "openai"),
    ("gemini", "google"), ("google", "google"), ("agy", "google"),
    ("claude", "anthropic"), ("anthropic", "anthropic"),
])
def test_provider_name_selects_like_its_tool_name(
    tmp_path: Path, name: str, family: str,
) -> None:
    repo = repo_with_content(tmp_path)
    git(repo, "switch", "-q", "-c", "feature")
    plan = repo / f"docs/loom/{CHANGE}/plan.md"
    plan.parent.mkdir(parents=True, exist_ok=True)
    plan.write_text(f"## Risks\nuser-decided — second-vendor selection-confirmed: {name}\n",
                    encoding="utf-8")
    commit(repo, "select outside reviewer")
    assert reviewers.selected_outside_family(repo, CHANGE) == family


@pytest.mark.parametrize("path, section", [
    (f"docs/loom/{CHANGE}/plan.md", "Risks"),
    (f"docs/loom/intent/{CHANGE}.md", "Constraints"),
])
@pytest.mark.parametrize("name", ["mistral", "<vendor>", "openai — chosen by user", ""])
def test_unknown_outside_name_is_refused_listing_names(
    tmp_path: Path, monkeypatch, path: str, section: str, name: str,
) -> None:
    repo = repo_with_content(tmp_path)
    git(repo, "switch", "-q", "-c", "feature")
    line = "- user-decided — second-vendor selection-confirmed: "
    record = repo / path
    record.parent.mkdir(parents=True, exist_ok=True)
    record.write_text(f"## {section}\n{line}codex\n{line}{name}\n", encoding="utf-8")
    commit(repo, "select an unknown reviewer last")
    monkeypatch.chdir(repo)
    review_input = tmp_path / "review-input.json"
    review_input.write_text(json.dumps({
        "verdicts": [complete(repo, reviewer="reviewer-1", vendor="openai", lens="code")],
        "findings": [], "adversarial": [],
    }), encoding="utf-8")
    for refused in (
        lambda: reviewer_count.cmd_reviewer_count([CHANGE], StringIO(), StringIO()),
        lambda: finalize.cmd_finalize_review(
            [CHANGE, "--input", str(review_input)], StringIO(), StringIO()),
    ):
        with pytest.raises(UsageError) as error:
            refused()
        for expected in (path, repr(name), "agy, anthropic, claude, codex, gemini, google, openai",
                         "none"):
            assert expected in str(error.value)

    record.write_text(f"## {section}\n{line}{name}\n{line}codex\n", encoding="utf-8")
    commit(repo, "a later valid choice governs")
    assert reviewers.selected_outside_family(repo, CHANGE) == "openai"


def test_unknown_name_in_a_past_change_does_not_stop_the_current_one(tmp_path: Path) -> None:
    repo, _, _, evidence = prerequisite_repo(tmp_path)
    past = evidence.parent.name
    # Back to the accepted past change, before the current intent exists.
    git(repo, "reset", "-q", "--hard", "HEAD~2")
    (evidence.parent / "plan.md").write_text(
        "## Risks\nuser-decided — second-vendor selection-confirmed: mistral\n",
        encoding="utf-8")
    head = commit(repo, "past change names an unknown reviewer")
    record = json.loads(evidence.read_text(encoding="utf-8"))
    record["content_digest"] = digest.functional_content_digest(repo, head, past)
    evidence.write_text(json.dumps(record), encoding="utf-8")
    head = commit(repo, "past change attests again")
    with pytest.raises(UsageError):
        attestation_module.validate_attestation(repo, head, past, record)
    intent = repo / f"docs/loom/intent/{PROBE_CHANGE}.md"
    intent.parent.mkdir(parents=True)
    intent.write_text("# Current work\n", encoding="utf-8")
    commit(repo, "introduce current intent")
    current = graduate(repo, "test_current.py")

    # The earlier, valid revision of the same record still proves its probes.
    assert probes.graduated_probe_programs(
        repo, git(repo, "rev-parse", "HEAD"), PROBE_CHANGE) == [current]


def test_outside_selection_is_only_read_from_owning_sections(tmp_path: Path) -> None:
    repo = repo_with_content(tmp_path)
    git(repo, "switch", "-q", "-c", "feature")
    intent = repo / f"docs/loom/intent/{CHANGE}.md"
    intent.parent.mkdir(parents=True, exist_ok=True)
    intent.write_text(
        "## Questions asked\n"
        "user-decided — second-vendor selection-confirmed: claude\n"
        "## Constraints\n- no outside reviewer selected\n",
        encoding="utf-8",
    )
    commit(repo, "record unrelated question text")
    assert reviewers.selected_outside_family(repo, CHANGE) is None


def test_numbered_plan_selection_sets_floor_and_requires_outside_receipt(
    tmp_path: Path, monkeypatch,
) -> None:
    repo = repo_with_content(tmp_path)
    git(repo, "switch", "-q", "-c", "feature")
    intent = repo / f"docs/loom/intent/{CHANGE}.md"
    intent.parent.mkdir(parents=True, exist_ok=True)
    intent.write_text(
        "## Constraints\n- user-decided — second-vendor selection-confirmed: claude\n",
        encoding="utf-8",
    )
    plan = repo / f"docs/loom/{CHANGE}/plan.md"
    plan.parent.mkdir(parents=True, exist_ok=True)
    plan.write_text(
        "## Risks\n3. user-decided — second-vendor selection-confirmed: codex\n",
        encoding="utf-8",
    )
    commit(repo, "numbered plan selection overrides intent")

    assert reviewers.selected_outside_family(repo, CHANGE) == "openai"
    monkeypatch.chdir(repo)
    out = StringIO()
    assert reviewer_count.cmd_reviewer_count([CHANGE], out, StringIO()) == 0
    assert out.getvalue() == "2\n"
    evidence = matching_attestation(repo)
    evidence["verdicts"][0]["vendor"] = "anthropic"
    evidence["verdicts"][1].update(vendor="openai", model="gpt-6.1-sol")
    head = git(repo, "rev-parse", "HEAD")
    assert any("outside execution" in reason for _, reason in
               attestation_module.validate_attestation(repo, head, CHANGE,
                                                       evidence, manifest()))
    review_input = tmp_path / "review-input.json"
    review_input.write_text(json.dumps({"verdicts": evidence["verdicts"],
                                        "findings": [], "adversarial": []}),
                            encoding="utf-8")
    assert any("outside execution" in reason for _, reason in
               finalize._finalize(repo, CHANGE, ["--input", str(review_input)], StringIO()))

    plan.write_text(
        "## Questions asked\n3. user-decided — second-vendor selection-confirmed: codex\n"
        "## Risks\n3. user-decided — second-vendor selection-confirmed: gemini (draft)\n",
        encoding="utf-8",
    )
    commit(repo, "nonfinal selections do not override intent")
    assert reviewers.selected_outside_family(repo, CHANGE) == "anthropic"


@pytest.mark.parametrize("selection", [
    "user-decided — second-vendor selection-confirmed: codex",
    "3. user-decided — second-vendor selection-confirmed: codex",
])
def test_fenced_selection_and_heading_are_not_authoritative(
    tmp_path: Path, selection: str,
) -> None:
    repo = repo_with_content(tmp_path)
    git(repo, "switch", "-q", "-c", "feature")
    plan = repo / f"docs/loom/{CHANGE}/plan.md"
    plan.parent.mkdir(parents=True, exist_ok=True)
    plan.write_text(f"## Risks\n```text\n{selection}\n```\n", encoding="utf-8")
    commit(repo, "selection in fenced example")
    assert reviewers.selected_outside_family(repo, CHANGE) is None

    plan.write_text(f"~~~text\n## Risks\n{selection}\n~~~\n", encoding="utf-8")
    commit(repo, "heading and selection in fenced example")
    assert reviewers.selected_outside_family(repo, CHANGE) is None

    plan.write_text(f"## Risks\n~~~text\n{selection}\n~~~\n{selection}\n".replace(
        "\n", "\r\n"), encoding="utf-8")
    commit(repo, "real CRLF choice after fenced example")
    assert reviewers.selected_outside_family(repo, CHANGE) == "openai"


def test_fenced_intent_constraints_do_not_select_outside_reviewer(tmp_path: Path) -> None:
    repo = repo_with_content(tmp_path)
    git(repo, "switch", "-q", "-c", "feature")
    intent = repo / f"docs/loom/intent/{CHANGE}.md"
    intent.parent.mkdir(parents=True, exist_ok=True)
    intent.write_text(
        "```text\n## Constraints\n"
        "- user-decided — second-vendor selection-confirmed: claude\n```\n",
        encoding="utf-8",
    )
    commit(repo, "intent selection only in fenced example")
    assert reviewers.selected_outside_family(repo, CHANGE) is None


@pytest.mark.parametrize("marker", ["`<!--` in code", "<!-- in a sentence"])
def test_selection_after_inline_marker_counts(tmp_path: Path, marker: str) -> None:
    repo = repo_with_content(tmp_path)
    git(repo, "switch", "-q", "-c", "feature")
    plan = repo / f"docs/loom/{CHANGE}/plan.md"
    plan.parent.mkdir(parents=True, exist_ok=True)
    plan.write_text(
        f"## Risks\n1. The reader stopped at {marker}.\n"
        "2. user-decided — second-vendor selection-confirmed: codex\n",
        encoding="utf-8",
    )
    commit(repo, "selection after inline marker")
    assert reviewers.selected_outside_family(repo, CHANGE) == "openai"


def test_commented_selection_does_not_select_outside_reviewer(tmp_path: Path) -> None:
    repo = repo_with_content(tmp_path)
    git(repo, "switch", "-q", "-c", "feature")
    plan = repo / f"docs/loom/{CHANGE}/plan.md"
    plan.parent.mkdir(parents=True, exist_ok=True)
    plan.write_text(
        "## Risks\n<!--\n"
        "3. user-decided — second-vendor selection-confirmed: codex\n"
        "-->\n",
        encoding="utf-8",
    )
    commit(repo, "selection in HTML comment")
    assert reviewers.selected_outside_family(repo, CHANGE) is None

    plan.write_text(
        "## Risks\n<!--\nA closer in code still ends it: `-->`\n"
        "3. user-decided — second-vendor selection-confirmed: codex\n",
        encoding="utf-8",
    )
    commit(repo, "selection after a comment closed inside inline code")
    assert reviewers.selected_outside_family(repo, CHANGE) == "openai"


def test_selected_outside_review_raises_narrow_floor_and_requires_both_families(
    tmp_path: Path, monkeypatch,
) -> None:
    repo = repo_with_content(tmp_path)
    git(repo, "switch", "-q", "-c", "feature")
    plan = repo / f"docs/loom/{CHANGE}/plan.md"
    plan.parent.mkdir(parents=True, exist_ok=True)
    plan.write_text(
        "## Risks\nuser-decided — second-vendor selection-confirmed: claude\n",
        encoding="utf-8",
    )
    commit(repo, "select outside reviewer")
    monkeypatch.chdir(repo)
    out, err = StringIO(), StringIO()
    assert reviewer_count.cmd_reviewer_count([CHANGE], out, err) == 0
    assert out.getvalue() == "2\n"

    evidence = matching_attestation(repo)
    evidence["verdicts"] = evidence["verdicts"][:1]
    assert any("two distinct reviewers" in reason for _, reason in
               attestation_module.validate_attestation(repo, git(repo, "rev-parse", "HEAD"),
                                                       CHANGE, evidence, manifest()))
    evidence["verdicts"].append({**evidence["verdicts"][0],
                                 "reviewer": "reviewer-2", "vendor": "openai"})
    review_input = tmp_path / "review-input.json"
    review_input.write_text(json.dumps({"verdicts": evidence["verdicts"],
                                        "findings": [], "adversarial": []}),
                            encoding="utf-8")
    assert any("outside" in reason for _, reason in
               finalize._finalize(repo, CHANGE, ["--input", str(review_input)], StringIO()))
    assert any("outside" in reason for _, reason in
               attestation_module.validate_attestation(repo, git(repo, "rev-parse", "HEAD"),
                                                       CHANGE, evidence, manifest()))
    evidence["verdicts"][1]["vendor"] = "anthropic"
    evidence["verdicts"][1]["lens"] = "docs"
    assert any("same review lens" in reason for _, reason in
               attestation_module.validate_attestation(repo, git(repo, "rev-parse", "HEAD"),
                                                       CHANGE, evidence, manifest()))
    evidence["verdicts"][1]["lens"] = "code"
    assert any("outside execution" in reason for _, reason in
               attestation_module.validate_attestation(repo, git(repo, "rev-parse", "HEAD"),
                                                       CHANGE, evidence, manifest()))


def test_outside_yaml_scores_and_notes_must_match_attributed_verdict() -> None:
    scores = {dimension: "PASS" for dimension in (
        "omission", "ambiguity", "inconsistency", "incorrect-fact",
        "missing-population", "deletion-first")}
    parsed = {"verdict": "PASS", "lens": "docs", "reviewed_sha": "a" * 40,
              "review_target_sha": "b" * 40, "dimension_scores": scores,
              "findings": [], "notes": []}
    verdict = {**parsed, "dimension_scores": scores.copy()}
    assert reviewers._review_yaml_failure(parsed, verdict) is None

    verdict["dimension_scores"]["omission"] = "N/A — outside scope"
    assert reviewers._review_yaml_failure(parsed, verdict) == (
        "selected outside execution output differs from its verdict")
    verdict["dimension_scores"]["omission"] = "PASS"
    verdict["notes"] = ["different note"]
    assert reviewers._review_yaml_failure(parsed, verdict) == (
        "selected outside execution output differs from its verdict")


def test_outside_receipt_accepts_whole_yaml_fence_and_unlabeled_finding() -> None:
    target = "b" * 40
    finding = {"severity": "important", "dimension": "omission",
               "anchor": "docs/guide.md :: missing passage", "text": "Missing fact",
               "fix": "Add the fact"}
    scores = {dimension: "PASS" for dimension in reviewers._DOC_DIMENSIONS}
    scores["omission"] = "PASS_WITH_NOTES"
    fields = {"verdict": "PASS_WITH_NOTES", "lens": "docs", "reviewed_sha": "a" * 40,
              "review_target_sha": target, "dimension_scores": scores,
              "findings": [finding], "notes": []}
    raw = "```yaml\n" + yaml.safe_dump(fields, sort_keys=False) + "```\n"
    verdict = {**fields, "reviewer": "outside", "vendor": "anthropic",
               "model": "sonnet", "external_review": {
                   "status": "completed", "reason": None, "executor": "claude",
                   "requested_model": "sonnet", "requested_effort": "high",
                   "requested_family": "anthropic",
                   "evidence_level": "accepted-explicit-settings",
                   "observed_model": "claude-sonnet-4-5", "observed_effort": None,
                   "review_output": raw}}
    incumbent = {"reviewer": "native", "vendor": "openai", "lens": "docs"}

    for label in ("yaml", "YAML"):
        verdict["external_review"]["review_output"] = raw.replace("```yaml", f"```{label}")
        prepared, failure = reviewers.attach_outside_receipt(
            [incumbent, verdict], "anthropic", target)
        assert failure is None
        receipt = prepared[1]["external_review"]
        assert receipt["output_digest"] == hashlib.sha256(
            verdict["external_review"]["review_output"].encode()).hexdigest()
        assert "review_output" not in receipt
        assert prepared[1]["findings"] == [finding]


def test_outside_receipt_accepts_explained_score_without_changing_receipt() -> None:
    target = "b" * 40
    score = "PASS_WITH_NOTES — The anchored finding needs follow-up"
    fields = {"verdict": "PASS_WITH_NOTES", "lens": "plan",
              "reviewed_sha": "a" * 40, "review_target_sha": target,
              "dimension_scores": {"deletion-first": score},
              "findings": [{"severity": "important", "dimension": "deletion-first",
                            "anchor": "docs/guide.md:1", "text": "Missing fact",
                            "fix": "Add the fact"}], "notes": []}
    raw = yaml.safe_dump(fields, sort_keys=False)
    verdict = {**fields, "reviewer": "outside", "vendor": "anthropic",
               "model": "sonnet", "external_review": {
                   "status": "completed", "reason": None, "executor": "claude",
                   "requested_model": "sonnet", "requested_effort": "high",
                   "requested_family": "anthropic",
                   "evidence_level": "accepted-explicit-settings",
                   "observed_model": "claude-sonnet-4-5", "observed_effort": None,
                   "review_output": raw}}

    prepared, failure = reviewers.attach_outside_receipt(
        [{"vendor": "openai", "lens": "plan"}, verdict], "anthropic", target)

    assert failure is None
    assert prepared[1]["dimension_scores"]["deletion-first"] == score
    assert prepared[1]["external_review"]["output_digest"] == hashlib.sha256(raw.encode()).hexdigest()
    assert "review_output" not in prepared[1]["external_review"]


@pytest.mark.parametrize("score,overall,findings,reason", [
    ("PASS_WITH_NOTES —   ", "PASS_WITH_NOTES", [], "required reviewer YAML"),
    ("PASS_WITH_NOTES — PASS", "PASS_WITH_NOTES", [], "required reviewer YAML"),
    ("PASS — NEEDS_REVISION: blocking issue", "PASS", [], "required reviewer YAML"),
    ("PASS —  NEEDS_REVISION blocking issue", "PASS", [], "required reviewer YAML"),
    ("PASS_WITH_NOTES - rationale", "PASS_WITH_NOTES", [], "required reviewer YAML"),
    ("PASS_WITH_NOTES — rationale", "PASS", [], "overall verdict"),
    ("PASS — rationale", "PASS_WITH_NOTES", ["important"], "dimension score"),
    ("PASS_WITH_NOTES — rationale", "NEEDS_REVISION", ["fatal"], "dimension score"),
])
def test_outside_receipt_rejects_bad_explained_scores(
    score: str, overall: str, findings: list[str], reason: str,
) -> None:
    target = "b" * 40
    fields = {"verdict": overall, "lens": "plan", "reviewed_sha": "a" * 40,
              "review_target_sha": target,
              "dimension_scores": {"deletion-first": score},
              "findings": [{"severity": severity, "dimension": "deletion-first",
                            "anchor": f"docs/guide.md:{line}", "text": "Missing fact",
                            "fix": "Add the fact"}
                           for line, severity in enumerate(findings, 1)], "notes": []}
    verdict = {**fields, "reviewer": "outside", "vendor": "anthropic",
               "model": "sonnet", "external_review": {
                   "review_output": yaml.safe_dump(fields)}}

    _, failure = reviewers.attach_outside_receipt(
        [{"vendor": "openai", "lens": "plan"}, verdict], "anthropic", target)

    assert failure is not None and reason in failure


@pytest.mark.parametrize("suffix", ["\nextra prose", "\n```yaml\nverdict: PASS\n```"])
def test_outside_receipt_rejects_text_around_whole_yaml_fence(suffix: str) -> None:
    fields = {"verdict": "PASS", "lens": "plan", "reviewed_sha": "a" * 40,
              "review_target_sha": "b" * 40,
              "dimension_scores": {"deletion-first": "PASS"},
              "findings": [], "notes": []}
    raw = "```yaml\n" + yaml.safe_dump(fields) + "```" + suffix
    verdict = {**fields, "reviewer": "outside", "vendor": "anthropic",
               "model": "sonnet", "external_review": {"review_output": raw}}
    _, failure = reviewers.attach_outside_receipt(
        [{"vendor": "openai", "lens": "plan"}, verdict], "anthropic", "b" * 40)
    assert failure == "selected outside execution output is invalid YAML"


@pytest.mark.parametrize("finding,score,overall,reason", [
    ({"anchor": " :1", "text": "Missing fact"}, "PASS_WITH_NOTES", "PASS_WITH_NOTES", "malformed reviewer findings"),
    ({"anchor": "docs/guide.md:0", "text": "Missing fact"}, "PASS_WITH_NOTES", "PASS_WITH_NOTES", "malformed reviewer findings"),
    ({"anchor": "docs/guide.md ::  ", "text": "Missing fact"}, "PASS_WITH_NOTES", "PASS_WITH_NOTES", "malformed reviewer findings"),
    ({"anchor": "docs/guide.md:1"}, "PASS_WITH_NOTES", "PASS_WITH_NOTES", "malformed reviewer findings"),
    ({"anchor": "docs/guide.md:1", "text": "Missing fact"}, "PASS", "PASS_WITH_NOTES", "dimension score"),
    ({"anchor": "docs/guide.md:1", "text": "Missing fact"}, "PASS_WITH_NOTES", "PASS", "overall verdict"),
])
def test_outside_receipt_rejects_malformed_or_contradictory_findings(
    finding: dict, score: str, overall: str, reason: str,
) -> None:
    item = {"severity": "important", "dimension": "deletion-first",
            "fix": "Add the fact", **finding}
    fields = {"verdict": overall, "lens": "plan", "reviewed_sha": "a" * 40,
              "review_target_sha": "b" * 40,
              "dimension_scores": {"deletion-first": score},
              "findings": [item], "notes": []}
    verdict = {**fields, "reviewer": "outside", "vendor": "anthropic",
               "model": "sonnet", "external_review": {
                   "review_output": yaml.safe_dump(fields)}}
    _, failure = reviewers.attach_outside_receipt(
        [{"vendor": "openai", "lens": "plan"}, verdict], "anthropic", "b" * 40)
    assert failure is not None and reason in failure


@pytest.mark.parametrize("severities", [("fatal",), ("important", "important")])
def test_outside_receipt_requires_revision_score_in_finding_dimension(
    severities: tuple[str, ...],
) -> None:
    findings = [
        {"severity": severity, "dimension": "deletion-first",
         "anchor": f"docs/guide.md:{line}", "text": "Missing fact",
         "fix": "Add the fact"}
        for line, severity in enumerate(severities, 1)
    ]
    fields = {"verdict": "NEEDS_REVISION", "lens": "plan",
              "reviewed_sha": "a" * 40, "review_target_sha": "b" * 40,
              "dimension_scores": {"deletion-first": "PASS_WITH_NOTES"},
              "findings": findings, "notes": []}
    verdict = {**fields, "reviewer": "outside", "vendor": "anthropic",
               "model": "sonnet", "external_review": {
                   "review_output": yaml.safe_dump(fields)}}
    _, failure = reviewers.attach_outside_receipt(
        [{"vendor": "openai", "lens": "plan"}, verdict], "anthropic", "b" * 40)
    assert failure is not None and "dimension score" in failure


@pytest.mark.parametrize("verdicts, scores", [
    ("verdict: PASS\n", "  deletion-first: NEEDS_REVISION — First rationale\n"
                        "  deletion-first: PASS — Second rationale\n"),
    ("verdict: NEEDS_REVISION\nverdict: PASS\n", "  deletion-first: PASS\n"),
], ids=["nested-score", "top-level-verdict"])
def test_outside_receipt_rejects_duplicate_nested_score_key(verdicts: str, scores: str) -> None:
    target = "b" * 40
    raw = (
        f"{verdicts}lens: plan\n"
        f"reviewed_sha: {'a' * 40}\nreview_target_sha: {target}\n"
        f"dimension_scores:\n{scores}"
        "findings: []\nnotes: []\n"
    )
    fields = yaml.safe_load(raw)
    verdict = {**fields, "reviewer": "outside", "vendor": "anthropic",
               "model": "sonnet", "external_review": {"review_output": raw}}

    _, failure = reviewers.attach_outside_receipt(
        [{"vendor": "openai", "lens": "plan"}, verdict], "anthropic", target)

    assert failure == "selected outside execution output is invalid YAML"


def test_finalize_binds_selected_outside_runner_output_to_verdict(tmp_path: Path) -> None:
    repo = repo_with_content(tmp_path)
    kickoff = repo / "docs/loom/KICKOFF-DEFAULTS.md"
    kickoff.write_text("- package-tests: python3 -c pass — fixture (2026-09-08)\n")
    commit(repo, "declare fast suite")
    git(repo, "switch", "-q", "-c", "feature")
    plan = repo / f"docs/loom/{CHANGE}/plan.md"
    plan.parent.mkdir(parents=True, exist_ok=True)
    plan.write_text("## Risks\nuser-decided — second-vendor selection-confirmed: claude\n")
    commit(repo, "select outside review")
    head = git(repo, "rev-parse", "HEAD")
    base_sha = git(repo, "rev-parse", "HEAD^")
    raw = (
        f"verdict: PASS\nlens: docs\nreviewed_sha: {base_sha}\n"
        f"review_target_sha: {head}\n"
        "dimension_scores:\n"
        "  omission: PASS\n  ambiguity: PASS\n  inconsistency: PASS\n"
        "  incorrect-fact: PASS\n  missing-population: PASS\n"
        "  deletion-first: PASS\nfindings: []\nnotes: []\n"
    )
    review_input = tmp_path / "review-input.json"
    review_input.write_text(json.dumps({
        "verdicts": [
            complete(repo, reviewer="native", vendor="openai", lens="docs"),
            {"reviewer": "outside-1", "vendor": "anthropic", "model": "sonnet",
             "lens": "docs", "reviewed_sha": base_sha,
             "review_target_sha": head, "verdict": "PASS", "findings": [],
             "dimension_scores": yaml.safe_load(raw)["dimension_scores"], "notes": [],
             "external_review": {
                 "status": "completed", "reason": None, "executor": "claude",
                 "requested_model": "sonnet", "requested_effort": "high",
                 "requested_family": "anthropic", "evidence_level": "accepted-explicit-settings",
                 "observed_model": "claude-sonnet-4-5", "observed_effort": None,
                 "review_output": raw,
             }},
        ], "findings": [], "adversarial": [],
    }), encoding="utf-8")
    output = StringIO()
    assert finalize._finalize(repo, CHANGE, ["--input", str(review_input)], output) == []
    attestation = json.loads((repo / f"docs/loom/{CHANGE}/attestation.json").read_text())
    receipt = attestation["verdicts"][1]["external_review"]
    assert receipt["output_digest"] == hashlib.sha256(raw.encode()).hexdigest()
    assert "review_output" not in receipt
    assert attestation_module.validate_attestation(
        repo, head, CHANGE, attestation, manifest()
    ) == []
    assert receipt["review_target_sha"] == head
    attestation["verdicts"][1]["review_target_sha"] = base_sha
    attestation["verdicts"][1]["external_review"]["review_target_sha"] = base_sha
    assert any("review target" in reason for _, reason in
               attestation_module.validate_attestation(repo, head, CHANGE,
                                                       attestation, manifest()))
    attestation["verdicts"][1]["review_target_sha"] = head
    attestation["verdicts"][1]["external_review"]["review_target_sha"] = head

    (repo / f"docs/loom/{CHANGE}/attestation.json").unlink()
    stale_input = json.loads(review_input.read_text(encoding="utf-8"))
    stale_input["verdicts"][1]["review_target_sha"] = base_sha
    stale_input["verdicts"][1]["external_review"]["review_output"] = raw.replace(
        f"review_target_sha: {head}", f"review_target_sha: {base_sha}")
    review_input.write_text(json.dumps(stale_input), encoding="utf-8")
    assert any("review target" in reason for _, reason in
               finalize._finalize(repo, CHANGE, ["--input", str(review_input)], StringIO()))

    (repo / f"docs/loom/{CHANGE}/attestation.json").write_text(
        json.dumps(attestation), encoding="utf-8")
    publication_head = commit(repo, "publish attestation")
    assert publication_head != head
    assert verification.verification_status(
        repo, CHANGE, base=base_sha
    ) == "valid"
    git(repo, "switch", "-q", "-c", "alien", base_sha)
    (repo / "alien.txt").write_text("another branch\n", encoding="utf-8")
    alien_sha = commit(repo, "unrelated review target")
    git(repo, "switch", "-q", "feature")
    attestation["verdicts"][1]["review_target_sha"] = alien_sha
    attestation["verdicts"][1]["external_review"]["review_target_sha"] = alien_sha
    assert any("validation ancestry" in reason for _, reason in
               attestation_module.validate_attestation(
                   repo, publication_head, CHANGE, attestation, manifest()))
    attestation["verdicts"][1]["review_target_sha"] = head
    attestation["verdicts"][1]["external_review"]["review_target_sha"] = head
    src = repo / "src.py"
    src.write_text("VALUE = 2\n", encoding="utf-8")
    commit(repo, "functional content after review")
    assert verification.verification_status(
        repo, CHANGE, base=base_sha
    ).startswith("stale (attestation functional content digest")
    receipt["reviewer"] = "native"
    assert any("outside execution" in reason for _, reason in
               attestation_module.validate_attestation(repo, head,
                                                       CHANGE, attestation, manifest()))


@pytest.mark.parametrize("selected,executor,model,family,level,observed_model,observed_effort", [
    ("claude", "claude", "sonnet", "anthropic", "accepted-explicit-settings", "claude-sonnet-4-5", None),
    ("codex", "codex", "gpt-6.1-sol", "openai", "observed-model-and-effort", "gpt-6.1-sol", "high"),
    ("gemini", "agy", "gemini-2.5-pro", "google", "accepted-explicit-settings", None, None),
])
def test_outside_receipt_rejects_impossible_field_combinations(
    tmp_path: Path, selected: str, executor: str, model: str, family: str,
    level: str, observed_model: str | None, observed_effort: str | None,
) -> None:
    repo = repo_with_content(tmp_path)
    git(repo, "switch", "-q", "-c", "feature")
    plan = repo / f"docs/loom/{CHANGE}/plan.md"
    plan.parent.mkdir(parents=True, exist_ok=True)
    plan.write_text(f"## Risks\nuser-decided — second-vendor selection-confirmed: {selected}\n")
    commit(repo, "select outside review")
    evidence = matching_attestation(repo)
    outside = evidence["verdicts"][1]
    outside.update(vendor=family, model=model)
    evidence["verdicts"][0]["vendor"] = "anthropic" if family != "anthropic" else "openai"
    head = git(repo, "rev-parse", "HEAD")
    outside["reviewed_sha"] = git(repo, "rev-parse", "HEAD^")
    outside["review_target_sha"] = head
    receipt = {
        "status": "completed", "executor": executor, "model": model,
        "effort": "high", "family": family, "evidence_level": level,
        "observed_model": observed_model, "observed_effort": observed_effort,
        "output_digest": "a" * 64, "reviewer": outside["reviewer"],
        "review_target_sha": head,
    }
    outside["external_review"] = receipt
    assert attestation_module.validate_attestation(repo, head, CHANGE, evidence, manifest()) == []

    alien_model = "sonnet" if family != "anthropic" else "gpt-6.1-sol"
    impossible = [
        {"evidence_level": "accepted-explicit-settings" if executor == "codex"
         else "observed-model-and-effort"},
        {"observed_model": None if executor != "agy" else "gemini-2.5-pro"},
        {"observed_effort": None if executor == "codex" else "high"},
        {"model": alien_model},
        {"effort": "unsupported"},
        {"executor": "claude" if executor != "claude" else "codex"},
    ]
    if executor == "claude":
        impossible.append({"model": "claude-opus-4", "observed_model": "claude-sonnet-4-5"})
        impossible.append({"observed_model": "claude-opus-4-1"})
    for fields in impossible:
        receipt.update(fields)
        outside["model"] = receipt["model"]
        assert any("outside execution" in reason for _, reason in
                   attestation_module.validate_attestation(repo, head, CHANGE, evidence, manifest()))
        receipt.update(model=model, effort="high", executor=executor, evidence_level=level,
                       observed_model=observed_model, observed_effort=observed_effort)
        outside["model"] = model


def test_external_dispatch_gate_integrates_runner_verdict_and_attestation(tmp_path: Path) -> None:
    repo = repo_with_content(tmp_path)
    kickoff = repo / "docs/loom/KICKOFF-DEFAULTS.md"
    kickoff.write_text("- package-tests: python3 -c pass — fixture (2026-09-08)\n")
    commit(repo, "declare fast suite")
    git(repo, "switch", "-q", "-c", "feature")
    plan = repo / f"docs/loom/{CHANGE}/plan.md"
    plan.parent.mkdir(parents=True, exist_ok=True)
    plan.write_text("## Risks\nuser-decided — second-vendor selection-confirmed: codex\n")
    commit(repo, "select outside provider")
    head = git(repo, "rev-parse", "HEAD")
    base_sha = git(repo, "rev-parse", "HEAD^")
    packet = (f"lens: docs\nreviewed_sha: {base_sha}\nreview_target_sha: {head}\n"
              "changed paths: docs/loom/"
              f"{CHANGE}/plan.md\nground truth: intent and plan\n"
              "dimensions: loom-code/skills/closing-review/references/lenses.md\n"
              "output: agents/reviewer.md YAML contract\n")
    raw = "verdict: PASS\nlens: docs\nfindings: []\n"
    header = "model: gpt-6.1-sol\nreasoning effort: high\n"
    calls = []

    def runner(argv, **kwargs):
        calls.append(argv)
        if argv[:2] == ["codex", "app-server"]:
            return subprocess.CompletedProcess(
                argv, 0, json.dumps({"id": 2, "result": {"data": [{"id": "gpt-6.1-sol"}]}}), ""
            )
        assert argv[:2] == ["codex", "exec"]
        assert argv[argv.index("-m") + 1] == "gpt-6.1-sol"
        assert "model_reasoning_effort=high" in argv
        if len(calls) == 3:
            assert kwargs["input"] == packet
            return subprocess.CompletedProcess(argv, 0, raw, header)
        return subprocess.CompletedProcess(argv, 0, "ok", header)

    result = external_review.execute(
        "codex", "gpt-6.1-sol", "high", "openai", str(repo), packet, runner=runner)
    assert result["status"] == "completed"
    assert result["evidence_level"] == "observed-model-and-effort"
    assert len(calls) == 3

    verdicts = [
        complete(repo, reviewer="native", vendor="anthropic", lens="docs"),
        {"reviewer": "outside", "vendor": "openai", "model": "gpt-6.1-sol",
         "lens": "docs", "reviewed_sha": base_sha,
         "review_target_sha": head, "verdict": "PASS",
         "findings": [], "external_review": result},
    ]
    review_input = tmp_path / "review-input.json"
    review_input.write_text(json.dumps({"verdicts": verdicts, "findings": [],
                                        "adversarial": []}), encoding="utf-8")
    assert any("required reviewer YAML" in reason for _, reason in
               finalize._finalize(repo, CHANGE, ["--input", str(review_input)], StringIO()))

    raw = (
        f"verdict: PASS\nlens: docs\nreviewed_sha: {base_sha}\n"
        f"review_target_sha: {head}\n"
        "dimension_scores:\n"
        "  omission: PASS\n  ambiguity: PASS\n  inconsistency: PASS\n"
        "  incorrect-fact: PASS\n  missing-population: PASS\n"
        "  deletion-first: PASS\nfindings: []\nnotes: []\n"
    )
    result["review_output"] = raw
    verdicts[1]["dimension_scores"] = yaml.safe_load(raw)["dimension_scores"]
    verdicts[1]["notes"] = []
    review_input.write_text(json.dumps({"verdicts": verdicts, "findings": [],
                                        "adversarial": []}), encoding="utf-8")
    assert finalize._finalize(repo, CHANGE, ["--input", str(review_input)], StringIO()) == []
    attestation = json.loads((repo / f"docs/loom/{CHANGE}/attestation.json").read_text())
    assert attestation_module.validate_attestation(
        repo, git(repo, "rev-parse", "HEAD"), CHANGE, attestation, manifest()
    ) == []
    receipt = attestation["verdicts"][1]["external_review"]
    assert receipt["output_digest"] == hashlib.sha256(raw.encode()).hexdigest()
    assert "review_output" not in receipt

    (repo / f"docs/loom/{CHANGE}/attestation.json").unlink()
    # Both rows name one lens, so only the raw output differs from its verdict.
    verdicts[0]["lens"] = verdicts[1]["lens"] = "skill"
    review_input.write_text(json.dumps({"verdicts": verdicts, "findings": [],
                                        "adversarial": []}), encoding="utf-8")
    assert any("output differs from its verdict" in reason for _, reason in
               finalize._finalize(repo, CHANGE, ["--input", str(review_input)], StringIO()))
    verdicts[0]["lens"] = verdicts[1]["lens"] = "docs"
    for malformed in (
        raw.replace("  deletion-first: PASS\n", ""),
        raw.replace("  omission: PASS", "  omission: UNKNOWN"),
        raw.replace(f"reviewed_sha: {base_sha}", "reviewed_sha: OTHER"),
        raw.replace(f"review_target_sha: {head}", "review_target_sha: OTHER"),
    ):
        result["review_output"] = malformed
        review_input.write_text(json.dumps({"verdicts": verdicts, "findings": [],
                                            "adversarial": []}), encoding="utf-8")
        assert any("required reviewer YAML" in reason or
                   "output differs from its verdict" in reason for _, reason in
                   finalize._finalize(repo, CHANGE, ["--input", str(review_input)], StringIO()))
    finding = {"severity": "important", "dimension": "omission", "anchor": "",
               "text": "issue: missing fact", "fix": "add it"}
    verdicts[1]["findings"] = [finding]
    result["review_output"] = raw.replace("findings: []", yaml.safe_dump({"findings": [finding]}).strip())
    review_input.write_text(json.dumps({"verdicts": verdicts, "findings": [],
                                        "adversarial": []}), encoding="utf-8")
    assert any("malformed reviewer findings" in reason for _, reason in
               finalize._finalize(repo, CHANGE, ["--input", str(review_input)], StringIO()))
    verdicts[1]["findings"] = []
    result["review_output"] = raw.replace("  omission: PASS", "  omission: NEEDS_REVISION")
    verdicts[1]["dimension_scores"]["omission"] = "NEEDS_REVISION"
    review_input.write_text(json.dumps({"verdicts": verdicts, "findings": [],
                                        "adversarial": []}), encoding="utf-8")
    assert any("NEEDS_REVISION dimension score without a non-nit finding" in reason for _, reason in
               finalize._finalize(repo, CHANGE, ["--input", str(review_input)], StringIO()))
    verdicts[1]["dimension_scores"]["omission"] = "PASS"
    for severities in (("fatal",), ("important", "important")):
        findings = [
            {"severity": severity, "dimension": "omission",
             "anchor": f"docs/guide.md:{index}", "text": "issue: missing fact",
             "fix": "add the fact"}
            for index, severity in enumerate(severities, 1)
        ]
        verdicts[1]["findings"] = findings
        result["review_output"] = raw.replace(
            "findings: []", yaml.safe_dump({"findings": findings}).strip()
        )
        review_input.write_text(json.dumps({"verdicts": verdicts, "findings": [],
                                            "adversarial": []}), encoding="utf-8")
        assert any("dimension score" in reason for _, reason in
                   finalize._finalize(repo, CHANGE, ["--input", str(review_input)], StringIO()))


def test_reviewer_floor_fails_closed_when_branch_base_is_unknown(tmp_path: Path) -> None:
    repo = repo_with_content(tmp_path)

    assert reviewers.required_reviewer_count(repo, CHANGE) == 2


def test_reviewer_floor_sees_both_sides_of_a_protected_file_rename(
    tmp_path: Path,
) -> None:
    repo = repo_with_content(tmp_path)
    runtime = repo / "runtime.py"
    runtime.write_text("VALUE = 1\n", encoding="utf-8")
    commit(repo, "runtime")
    git(repo, "switch", "-q", "-c", "feature")
    guide = repo / "docs/guide.md"
    guide.parent.mkdir(parents=True, exist_ok=True)
    runtime.rename(guide)
    commit(repo, "rename runtime as docs")

    assert reviewers.required_reviewer_count(repo, CHANGE) == 2


def test_reviewer_count_command_reports_the_computed_floor(
    tmp_path: Path, monkeypatch
) -> None:
    repo = repo_with_content(tmp_path)
    git(repo, "switch", "-q", "-c", "feature")
    guide = repo / "docs/guide.md"
    guide.parent.mkdir(parents=True, exist_ok=True)
    guide.write_text("Clarified usage.\n", encoding="utf-8")
    commit(repo, "docs")
    monkeypatch.chdir(repo)
    out, err = StringIO(), StringIO()

    assert reviewer_count.cmd_reviewer_count([CHANGE], out, err) == 0
    assert out.getvalue() == "1\n"
    assert err.getvalue() == ""


def test_stale_attestation_fails_closed(tmp_path: Path) -> None:
    repo = repo_with_content(tmp_path)
    attestation = matching_attestation(repo)
    (repo / "src.py").write_text("VALUE = 3\n", encoding="utf-8")
    head = commit(repo, "new behavior")
    failures = attestation_module.validate_attestation(repo, head, CHANGE, attestation, manifest())
    assert any("functional content digest" in reason for _, reason in failures)


def test_adversarial_execution_must_name_a_committed_artifact(tmp_path: Path) -> None:
    repo = repo_with_content(tmp_path)
    attestation = matching_attestation(repo)
    command = "python3 missing.py"
    attestation["executions"].append({
        "kind": "adversarial", "command": command, "artifact": "missing.py",
        "result": "pass", "command_digest": hashlib.sha256(command.encode()).hexdigest(),
    })
    failures = attestation_module.validate_attestation(
        repo, git(repo, "rev-parse", "HEAD"), CHANGE, attestation, manifest()
    )
    assert any("committed artifact" in reason for _, reason in failures)


def test_adversarial_wrapper_cannot_fake_execution(tmp_path: Path) -> None:
    repo = repo_with_content(tmp_path)
    attestation = matching_attestation(repo)
    command = "true src.py"
    attestation["executions"][1].update({
        "command": command,
        "command_digest": hashlib.sha256(command.encode()).hexdigest(),
    })
    failures = attestation_module.validate_attestation(
        repo, git(repo, "rev-parse", "HEAD"), CHANGE, attestation, manifest()
    )
    assert any("execute the artifact directly" in reason for _, reason in failures)


def test_pytest_runner_directly_executes_named_artifact() -> None:
    assert probes.command_executes_artifact(
        "python3 -m pytest tests/probe.py -q", "tests/probe.py"
    )
    for command in ("python3 -m pytest -q -x tests/probe.py",
                    "uv run --with x python -m pytest -q tests/probe.py",
                    "python3 -m pytest -pno:cacheprovider tests/probe.py",
                    "python3 -m pytest -p no:cacheprovider tests/probe.py",
                    "python3 -m pytest --tb=short tests/probe.py"):
        assert probes.command_executes_artifact(command, "tests/probe.py")
    for command in ("python3 -m pytest -q tests/other.py",
                    "python3 -m pytest --help tests/probe.py",
                    "python3 -m pytest --version tests/probe.py",
                    "python3 -m pytest tests/probe.py --collect-only",
                    "python3 -m pytest --junitxml tests/probe.py tests/other.py"):
        assert not probes.command_executes_artifact(command, "tests/probe.py")


def test_conda_adversarial_attestation_revalidates_execution(tmp_path: Path) -> None:
    repo = repo_with_content(tmp_path)
    attestation = matching_attestation(repo)
    command = "conda run -n loom-test python3 -m pytest -q src.py"
    attestation["executions"][1].update({
        "command": command,
        "command_digest": hashlib.sha256(command.encode()).hexdigest(),
    })
    head = git(repo, "rev-parse", "HEAD")
    assert attestation_module.validate_attestation(
        repo, head, CHANGE, attestation, manifest()
    ) == []

    command = "conda run -n loom-test python3 -c 0 src.py"
    attestation["executions"][1].update({
        "command": command,
        "command_digest": hashlib.sha256(command.encode()).hexdigest(),
    })
    failures = attestation_module.validate_attestation(
        repo, head, CHANGE, attestation, manifest()
    )
    assert any("execute the artifact directly" in reason for _, reason in failures)


def bare_repo(tmp_path: Path) -> Path:
    """A repository with no test-command marker and no KICKOFF-DEFAULTS, so
    that `declared_test_command` falls through to the test-file scan."""
    repo = tmp_path / "adopting"
    repo.mkdir()
    git(repo, "init", "-q")
    git(repo, "config", "user.email", "test@example.com")
    git(repo, "config", "user.name", "Test")
    (repo / "src.py").write_text("VALUE = 1\n", encoding="utf-8")
    commit(repo, "initial")
    return repo


def test_test_command_ignores_nested_worktree(tmp_path: Path) -> None:
    """Files inside a linked worktree checked out under the repository are
    another repository's; a test file there is not this repo's test suite."""
    repo = bare_repo(tmp_path)
    git(repo, "worktree", "add", "-q", "-b", "side", str(repo / "wt"))
    (repo / "wt" / "test_someone_elses.py").write_text(
        "def test_x():\n    assert True\n", encoding="utf-8"
    )

    assert probes.declared_test_command(repo) == (None, "")


def test_test_command_still_detects_own_tests(tmp_path: Path) -> None:
    repo = bare_repo(tmp_path)
    (repo / "test_own.py").write_text(
        "def test_x():\n    assert True\n", encoding="utf-8"
    )

    assert probes.declared_test_command(repo) == (
        "python3 -m pytest -q", "detected test_*.py files"
    )


UV_LOCKED_PYTEST = "uv run --locked python -m pytest -q"


def test_test_command_runs_in_locked_uv_env(tmp_path: Path) -> None:
    repo = bare_repo(tmp_path)
    (repo / "pyproject.toml").write_text("[project]\nname = 'x'\n", encoding="utf-8")
    head = commit(repo, "pyproject only")
    (repo / "uv.lock").write_text("version = 1\n", encoding="utf-8")

    assert probes.declared_test_command(repo) == (UV_LOCKED_PYTEST, "detected uv.lock")
    # Not committed at the revision: the lock in the working tree is ignored.
    assert probes.declared_test_command(repo, head) == (
        "python3 -m pytest -q", "detected pyproject.toml"
    )


def test_git_ignored_uv_lock_does_not_select_locked_env(tmp_path: Path) -> None:
    repo = bare_repo(tmp_path)
    (repo / "pyproject.toml").write_text("[project]\nname = 'x'\n", encoding="utf-8")
    (repo / ".gitignore").write_text("uv.lock\n", encoding="utf-8")
    (repo / "uv.lock").write_text("version = 1\n", encoding="utf-8")

    assert probes.declared_test_command(repo) == (
        "python3 -m pytest -q", "detected pyproject.toml"
    )


def test_declared_package_tests_win_over_uv_lock(tmp_path: Path) -> None:
    repo = bare_repo(tmp_path)
    (repo / "pyproject.toml").write_text("[project]\nname = 'x'\n", encoding="utf-8")
    assert probes.declared_test_command(repo) == (
        "python3 -m pytest -q", "detected pyproject.toml"
    )
    (repo / "uv.lock").write_text("version = 1\n", encoding="utf-8")
    kickoff = repo / "docs/loom/KICKOFF-DEFAULTS.md"
    kickoff.parent.mkdir(parents=True)
    kickoff.write_text("- package-tests: make test\n", encoding="utf-8")

    assert probes.declared_test_command(repo) == (
        "make test", "docs/loom/KICKOFF-DEFAULTS.md"
    )


def test_finalize_review_runs_and_writes_matching_attestation(tmp_path: Path) -> None:
    repo = repo_with_content(tmp_path)
    kickoff = repo / "docs/loom/KICKOFF-DEFAULTS.md"
    kickoff.write_text("- package-tests: python3 -c pass — fixture (2026-09-08)\n")
    commit(repo, "declare tests")
    probe = commit_probe(repo)
    review_input = tmp_path / "review-input.json"
    review_input.write_text(json.dumps({
        "verdicts": [complete(repo, reviewer="reviewer-1", vendor="openai", lens="code"),
                     complete(repo, reviewer="reviewer-2", vendor="other", lens="code")],
        "findings": [],
        "adversarial": [{"command": f"python3 {probe}", "artifact": probe}],
    }), encoding="utf-8")
    checker = Path(__file__).resolve().parents[1] / "scripts" / "loom_checker.py"
    result = subprocess.run(
        [sys.executable, str(checker), "finalize-review", CHANGE, "--input", str(review_input)],
        cwd=repo, capture_output=True, text=True, env=os.environ.copy(),
    )
    assert result.returncode == 0, result.stderr
    output = repo / f"docs/loom/{CHANGE}/attestation.json"
    attestation = json.loads(output.read_text(encoding="utf-8"))
    assert attestation_module.validate_attestation(
        repo, git(repo, "rev-parse", "HEAD"), CHANGE, attestation, manifest()
    ) == []
    assert [run["kind"] for run in attestation["executions"]] == [
        "package-tests", "adversarial"
    ]
    assert attestation["schema"] == "loom-attestation/v2"
    assert attestation["selection"] is None


def test_v1_attestation_still_validates_unchanged(tmp_path: Path) -> None:
    repo = repo_with_content(tmp_path)
    attestation = matching_attestation(repo)
    assert attestation["schema"] == "loom-attestation/v1"
    assert attestation_module.validate_attestation(
        repo, git(repo, "rev-parse", "HEAD"), CHANGE, attestation, manifest()
    ) == []
    attestation["selection"] = None
    assert attestation_module.validate_attestation(
        repo, git(repo, "rev-parse", "HEAD"), CHANGE, attestation, manifest()
    ) != []


def test_finalize_review_accepts_one_reviewer_for_low_risk_change(tmp_path: Path) -> None:
    repo = repo_with_content(tmp_path)
    kickoff = repo / "docs/loom/KICKOFF-DEFAULTS.md"
    kickoff.write_text("- package-tests: python3 -c pass — fixture (2026-09-08)\n")
    commit(repo, "declare tests")
    git(repo, "switch", "-q", "-c", "feature")
    guide = repo / "docs/guide.md"
    guide.parent.mkdir(parents=True, exist_ok=True)
    guide.write_text("Clarified usage.\n", encoding="utf-8")
    commit(repo, "docs")
    review_input = tmp_path / "review-input.json"
    review_input.write_text(json.dumps({
        "verdicts": [complete(repo, reviewer="reviewer-1", vendor="openai", lens="docs")],
        "findings": [],
        # The delta is one low-risk doc, so the adversarial step is auto-skipped
        # and the change records no adversarial run at all.
        "adversarial": [],
    }), encoding="utf-8")

    result = subprocess.run(
        [sys.executable, str(Path(__file__).resolve().parents[1] / "scripts" / "loom_checker.py"), "finalize-review", CHANGE,
         "--input", str(review_input)],
        cwd=repo, capture_output=True, text=True, env=os.environ.copy(),
    )

    assert result.returncode == 0, result.stderr


def test_finalize_surfaces_failed_command_output(tmp_path: Path, monkeypatch) -> None:
    repo = repo_with_content(tmp_path)
    kickoff = repo / "docs/loom/KICKOFF-DEFAULTS.md"
    (repo / "fail.py").write_text(
        'print("PACKAGE_SENTINEL")\nraise SystemExit(7)\n', encoding="utf-8"
    )
    kickoff.write_text(
        "- package-tests: python3 fail.py — fixture (2026-09-08)\n",
        encoding="utf-8",
    )
    commit(repo, "set failing package command")
    probe = commit_probe(repo)
    review_input = tmp_path / "review-input.json"
    review_input.write_text(json.dumps({
        "verdicts": [
            complete(repo, reviewer="r1", vendor="openai", lens="code"),
            complete(repo, reviewer="r2", vendor="openai", lens="skill"),
        ],
        "findings": [],
        "adversarial": [{"command": f"python3 {probe}", "artifact": probe}],
    }), encoding="utf-8")
    monkeypatch.chdir(repo)
    error = StringIO()
    assert finalize.cmd_finalize_review([CHANGE, "--input", str(review_input)], err=error) == 1
    assert "PACKAGE_SENTINEL" in error.getvalue()


@pytest.mark.parametrize("source, fixed_vendor, incumbent_vendor", [
    ("plan", "codex", "anthropic"),
    ("intent", "claude", "openai"),
    ("plan", "gemini", "openai"),
])
def test_fixed_default_cancelled_by_none(
    tmp_path: Path, monkeypatch, source: str, fixed_vendor: str, incumbent_vendor: str,
) -> None:
    repo = repo_with_content(tmp_path)
    kickoff = repo / "docs/loom/KICKOFF-DEFAULTS.md"
    kickoff_text = (
        "- package-tests: python3 -c pass — fixture (2026-09-08)\n"
        f"- second-vendor: {fixed_vendor} — fixed (2026-09-08)\n"
    )
    kickoff.write_text(kickoff_text, encoding="utf-8")
    commit(repo, "declare fixed second-vendor")
    git(repo, "switch", "-q", "-c", "feature")
    guide = repo / "docs/guide.md"
    guide.parent.mkdir(parents=True, exist_ok=True)
    guide.write_text("Clarified usage.\n", encoding="utf-8")
    if source == "plan":
        target = repo / f"docs/loom/{CHANGE}/plan.md"
        section = "Risks"
    else:
        target = repo / f"docs/loom/intent/{CHANGE}.md"
        section = "Constraints"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(
        f"## {section}\n- user-decided — second-vendor selection-confirmed: none\n",
        encoding="utf-8",
    )
    commit(repo, "cancel fixed outside review")

    assert reviewers.selected_outside_family(repo, CHANGE) is None
    assert kickoff.read_text(encoding="utf-8") == kickoff_text
    monkeypatch.chdir(repo)
    out = StringIO()
    assert reviewer_count.cmd_reviewer_count([CHANGE], out, StringIO()) == 0
    assert out.getvalue() == "1\n"

    review_input = tmp_path / "review-input.json"
    review_input.write_text(json.dumps({
        "verdicts": [complete(repo, reviewer="reviewer-1", vendor=incumbent_vendor, lens="docs")],
        "findings": [],
        "adversarial": [],
    }), encoding="utf-8")
    assert finalize._finalize(
        repo, CHANGE, ["--input", str(review_input)], StringIO()
    ) == []
    attestation = json.loads(
        (repo / f"docs/loom/{CHANGE}/attestation.json").read_text(encoding="utf-8")
    )
    assert attestation["selection"] is None
    assert attestation_module.validate_attestation(
        repo, git(repo, "rev-parse", "HEAD"), CHANGE, attestation, manifest()
    ) == []


def test_fenced_or_commented_none_ignored(tmp_path: Path) -> None:
    repo = repo_with_content(tmp_path)
    kickoff = repo / "docs/loom/KICKOFF-DEFAULTS.md"
    kickoff.write_text(
        "- package-tests: python3 -c pass — fixture (2026-09-08)\n"
        "- second-vendor: codex — fixed (2026-09-08)\n",
        encoding="utf-8",
    )
    commit(repo, "declare fixed second-vendor")
    git(repo, "switch", "-q", "-c", "feature")

    intent = repo / f"docs/loom/intent/{CHANGE}.md"
    intent.parent.mkdir(parents=True, exist_ok=True)
    intent.write_text(
        "```text\n## Constraints\n"
        "- user-decided — second-vendor selection-confirmed: none\n```\n",
        encoding="utf-8",
    )
    commit(repo, "fenced intent none")
    assert reviewers.selected_outside_family(repo, CHANGE) == "openai"

    plan = repo / f"docs/loom/{CHANGE}/plan.md"
    plan.parent.mkdir(parents=True, exist_ok=True)
    plan.write_text(
        "## Risks\n```text\n- user-decided — second-vendor selection-confirmed: none\n```\n",
        encoding="utf-8",
    )
    commit(repo, "fenced plan none")
    assert reviewers.selected_outside_family(repo, CHANGE) == "openai"

    plan.write_text(
        "## Risks\n<!--\n- user-decided — second-vendor selection-confirmed: none\n-->\n",
        encoding="utf-8",
    )
    commit(repo, "commented plan none")
    assert reviewers.selected_outside_family(repo, CHANGE) == "openai"


@pytest.mark.parametrize("fixed_vendor", ["gemini", "agy"])
def test_fixed_default_without_cancel_requires_outside(
    tmp_path: Path, monkeypatch, fixed_vendor: str,
) -> None:
    repo = repo_with_content(tmp_path)
    kickoff = repo / "docs/loom/KICKOFF-DEFAULTS.md"
    kickoff.write_text(
        "- package-tests: python3 -c pass — fixture (2026-09-08)\n"
        f"- second-vendor: {fixed_vendor} — fixed (2026-09-08)\n",
        encoding="utf-8",
    )
    commit(repo, "declare fixed gemini")
    git(repo, "switch", "-q", "-c", "feature")
    guide = repo / "docs/guide.md"
    guide.parent.mkdir(parents=True, exist_ok=True)
    guide.write_text("Clarified usage.\n", encoding="utf-8")
    commit(repo, "low-risk docs change without cancel")

    assert reviewers.selected_outside_family(repo, CHANGE) == "google"
    monkeypatch.chdir(repo)
    out = StringIO()
    assert reviewer_count.cmd_reviewer_count([CHANGE], out, StringIO()) == 0
    assert out.getvalue() == "2\n"


@pytest.mark.parametrize("line, family", [
    ("codex - our usual reviewer (2026-09-08)", "openai"),
    ("codex (2026-09-08)", "openai"),
    ("suggest - visible only", None),
    ("ask", None),
    ("codex — fixed\n<!--\n- second-vendor: gpt — retired\n-->", "openai"),
    ("codex — fixed\n\nTo stop it, write:\n\n    - second-vendor: suggest — reason", "openai"),
    ("codex — the first line governs\n- second-vendor: suggest — later", "openai"),
    ("suggest — template default\n- second-vendor: codex — our choice", "openai"),
    ("suggest — template default\n-  second-vendor : codex — spaced", "openai"),
])
def test_fixed_default_reads_the_value_before_its_reason(
    tmp_path: Path, line: str, family: str | None,
) -> None:
    repo = repo_with_content(tmp_path)
    kickoff = repo / "docs/loom/KICKOFF-DEFAULTS.md"
    kickoff.write_text(f"- second-vendor: {line}\n", encoding="utf-8")
    commit(repo, "declare second-vendor")
    assert reviewers.selected_outside_family(repo, CHANGE) == family


@pytest.mark.parametrize("value, expected", [
    ("gpt — fixed", ("'gpt'", "agy, anthropic, claude, codex, gemini, google, openai",
                     "suggest", "ask")),
    ("Codex — fixed", ("'Codex'",)),
    ("codex — fixed\n- second-vendor: gpt — later", ("'gpt'",)),
    ("", ("''",)),
    ("none — solo", ("replace it with `second-vendor: suggest`",)),
])
def test_unknown_fixed_default_is_refused_despite_a_per_change_choice(
    tmp_path: Path, monkeypatch, value: str, expected: tuple[str, ...],
) -> None:
    repo = repo_with_content(tmp_path)
    kickoff = repo / "docs/loom/KICKOFF-DEFAULTS.md"
    kickoff.write_text(f"- second-vendor: {value}\n", encoding="utf-8")
    commit(repo, "declare unknown second-vendor")
    git(repo, "switch", "-q", "-c", "feature")
    plan = repo / f"docs/loom/{CHANGE}/plan.md"
    plan.parent.mkdir(parents=True, exist_ok=True)
    plan.write_text("## Risks\nuser-decided — second-vendor selection-confirmed: codex\n",
                    encoding="utf-8")
    commit(repo, "select outside reviewer")
    monkeypatch.chdir(repo)
    with pytest.raises(UsageError) as error:
        reviewer_count.cmd_reviewer_count([CHANGE], StringIO(), StringIO())
    for text in ("docs/loom/KICKOFF-DEFAULTS.md", *expected):
        assert text in str(error.value)


@pytest.mark.parametrize("fixed_vendor, verdict_vendor", [
    ("gemini", "anthropic"), ("agy", "anthropic"), ("agy", "agy"),
])
def test_fixed_default_missing_verdict_rejected(
    tmp_path: Path, fixed_vendor: str, verdict_vendor: str,
) -> None:
    repo = repo_with_content(tmp_path)
    kickoff = repo / "docs/loom/KICKOFF-DEFAULTS.md"
    kickoff.write_text(
        kickoff.read_text(encoding="utf-8")
        + f"- second-vendor: {fixed_vendor} — fixed (2026-09-08)\n",
        encoding="utf-8",
    )
    commit(repo, "declare fixed gemini")
    git(repo, "switch", "-q", "-c", "feature")
    guide = repo / "docs/guide.md"
    guide.parent.mkdir(parents=True, exist_ok=True)
    guide.write_text("Clarified usage.\n", encoding="utf-8")
    commit(repo, "docs change")

    head = git(repo, "rev-parse", "HEAD")
    evidence = matching_attestation(repo)
    evidence["verdicts"] = [{
        "reviewer": "reviewer-1", "vendor": "openai", "model": "test",
        "lens": "docs", "verdict": "PASS", "findings": [],
    }]
    assert any("two distinct reviewers" in reason for _, reason in
               attestation_module.validate_attestation(repo, head, CHANGE, evidence, manifest()))

    evidence["verdicts"].append({
        "reviewer": "reviewer-2", "vendor": verdict_vendor, "model": "sonnet",
        "lens": "docs", "verdict": "PASS", "findings": [],
    })
    review_input = tmp_path / "review-input.json"
    review_input.write_text(json.dumps({
        "verdicts": evidence["verdicts"], "findings": [], "adversarial": [],
    }), encoding="utf-8")
    assert any("outside" in reason for _, reason in
               finalize._finalize(repo, CHANGE, ["--input", str(review_input)], StringIO()))
    assert any("selected outside vendor has no reviewer verdict" in reason for _, reason in
               attestation_module.validate_attestation(repo, head, CHANGE, evidence, manifest()))


def test_reselection_after_none_restores_vendor(tmp_path: Path) -> None:
    repo = repo_with_content(tmp_path)
    kickoff = repo / "docs/loom/KICKOFF-DEFAULTS.md"
    kickoff.write_text(
        "- package-tests: python3 -c pass — fixture (2026-09-08)\n"
        "- second-vendor: codex — fixed (2026-09-08)\n",
        encoding="utf-8",
    )
    commit(repo, "declare fixed codex")
    git(repo, "switch", "-q", "-c", "feature")
    plan = repo / f"docs/loom/{CHANGE}/plan.md"
    plan.parent.mkdir(parents=True, exist_ok=True)
    plan.write_text(
        "## Risks\n"
        "- user-decided — second-vendor selection-confirmed: none\n"
        "- user-decided — second-vendor selection-confirmed: claude\n",
        encoding="utf-8",
    )
    commit(repo, "reselect claude after none")
    assert reviewers.selected_outside_family(repo, CHANGE) == "anthropic"

    plan.write_text(
        "## Risks\n"
        "- user-decided — second-vendor selection-confirmed: claude\n"
        "- user-decided — second-vendor selection-confirmed: none\n",
        encoding="utf-8",
    )
    commit(repo, "cancel after vendor in same section")
    assert reviewers.selected_outside_family(repo, CHANGE) is None


def test_plan_selection_overrides_intent_none(tmp_path: Path) -> None:
    repo = repo_with_content(tmp_path)
    kickoff = repo / "docs/loom/KICKOFF-DEFAULTS.md"
    kickoff.write_text(
        "- package-tests: python3 -c pass — fixture (2026-09-08)\n"
        "- second-vendor: gemini — fixed (2026-09-08)\n",
        encoding="utf-8",
    )
    commit(repo, "declare fixed gemini")
    git(repo, "switch", "-q", "-c", "feature")
    intent = repo / f"docs/loom/intent/{CHANGE}.md"
    intent.parent.mkdir(parents=True, exist_ok=True)
    intent.write_text(
        "## Constraints\n- user-decided — second-vendor selection-confirmed: none\n",
        encoding="utf-8",
    )
    plan = repo / f"docs/loom/{CHANGE}/plan.md"
    plan.parent.mkdir(parents=True, exist_ok=True)
    plan.write_text(
        "## Risks\n- user-decided — second-vendor selection-confirmed: codex\n",
        encoding="utf-8",
    )
    commit(repo, "plan vendor overrides intent none")
    assert reviewers.selected_outside_family(repo, CHANGE) == "openai"

    intent.write_text(
        "## Constraints\n- user-decided — second-vendor selection-confirmed: codex\n",
        encoding="utf-8",
    )
    plan.write_text(
        "## Risks\n- user-decided — second-vendor selection-confirmed: none\n",
        encoding="utf-8",
    )
    commit(repo, "plan none overrides intent vendor")
    assert reviewers.selected_outside_family(repo, CHANGE) is None
