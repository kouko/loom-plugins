"""Finalization and attestation v2: probe caps, narrow-change skipping and
the floors every attestation keeps.

The v2 attestation keeps its `selection` key, but finalize-review always
writes `null` and validation refuses anything else: no typed confirmation
can waive a step (change 2026-10-01-remove-expert-mode).
"""
# concern: Automatic waivers must not erase verification floors.
# concern: Progress stream failures and concern-first discovery must not bypass verification.
from __future__ import annotations

import json
import io
import os
import select
import subprocess
import sys
from pathlib import Path

from loom_checker import attestation as attestation_module
from loom_checker import probes
from loom_checker import verification
from loom_checker.command_handlers import finalize as finalize_handler
from loom_checker.probes import MAX_PROBE_PROGRAMS
from loom_checker.probes import suite_collects

import pytest

CHECKER = Path(__file__).resolve().parents[1] / "scripts" / "loom_checker.py"
CHANGE = "2026-09-14-example"
# The one place finalize-review runs an adversarial artifact from, so that
# every program it executes is one `adversarial.proportionate` counted.
PROBE_0 = f"docs/loom/{CHANGE}/evidence/probes/probe_0.py"
ADVERSARIAL = [{"command": f"python3 {PROBE_0}", "artifact": PROBE_0}]
ACCEPTANCE_SKIP = "skipped-by-instruction: acceptance-test 2026-12-28"


@pytest.fixture(autouse=True)
def no_host_session(monkeypatch):
    """Tests never inherit the real Claude Code session running the suite."""
    for name in ("CLAUDE_CODE_SESSION_ID", "CLAUDE_CODE_SESSION_ATTENDED", "CLAUDE_CODE_ENTRYPOINT"):
        monkeypatch.delenv(name, raising=False)


def git(repo: Path, *args: str) -> str:
    return subprocess.run(
        ["git", "-C", str(repo), *args], capture_output=True, text=True, check=True
    ).stdout.strip()


def commit_all(repo: Path, message: str) -> str:
    git(repo, "add", ".")
    git(repo, "commit", "-q", "-m", message)
    return git(repo, "rev-parse", "HEAD")


def make_repo(tmp_path: Path, package: str = "python3 -c pass") -> Path:
    repo = tmp_path / "repo"
    repo.mkdir()
    git(repo, "init", "-q", "-b", "main")
    git(repo, "config", "user.email", "t@example.com")
    git(repo, "config", "user.name", "T")
    (repo / "src.py").write_text("VALUE = 1\n", encoding="utf-8")
    kickoff = repo / "docs/loom/KICKOFF-DEFAULTS.md"
    kickoff.parent.mkdir(parents=True)
    kickoff.write_text(f"- package-tests: {package} — fixture (2026-09-14)\n", encoding="utf-8")
    skip_acceptance_test(repo)  # on the trunk, so the branch delta stays `feature.py`
    commit_all(repo, "base")
    git(repo, "checkout", "-q", "-b", "feature")
    (repo / "feature.py").write_text("ENABLED = True\n", encoding="utf-8")
    commit_all(repo, "feature")
    return repo


def skip_acceptance_test(repo: Path, change_id: str = CHANGE) -> None:
    """Record the user's skip in the plan, for a fixture with no acceptance report."""
    plan = repo / f"docs/loom/{change_id}/plan.md"
    plan.parent.mkdir(parents=True, exist_ok=True)
    plan.write_text(f"# Plan\n\n## Risks\n{ACCEPTANCE_SKIP}\n", encoding="utf-8")


def make_narrow_repo(tmp_path: Path) -> Path:
    """A repo whose branch delta is mechanically narrow: one low-risk doc."""
    repo = tmp_path / "repo"
    repo.mkdir()
    git(repo, "init", "-q", "-b", "main")
    git(repo, "config", "user.email", "t@example.com")
    git(repo, "config", "user.name", "T")
    (repo / "src.py").write_text("VALUE = 1\n", encoding="utf-8")
    kickoff = repo / "docs/loom/KICKOFF-DEFAULTS.md"
    kickoff.parent.mkdir(parents=True)
    kickoff.write_text("- package-tests: python3 -c pass — fixture (2026-09-23)\n", encoding="utf-8")
    commit_all(repo, "base")
    git(repo, "checkout", "-q", "-b", "feature")
    guide = repo / "docs/guide.md"
    guide.write_text("# guide\n", encoding="utf-8")
    commit_all(repo, "doc")
    return repo


def review_input(tmp_path: Path, verdicts: list, adversarial: list) -> Path:
    path = tmp_path / "review-input.json"
    path.write_text(json.dumps(
        {"verdicts": verdicts, "findings": [], "adversarial": adversarial}
    ), encoding="utf-8")
    return path


def reviewed(repo: Path, verdicts: list) -> list:
    """The bare `PASSING` rows as complete reviews of the repo's HEAD; any
    other row is returned as it is."""
    head = git(repo, "rev-parse", "HEAD")
    return [dict(row, reviewed_sha=head, review_target_sha=head, dimension_scores=CODE_SCORES)
            if row in PASSING else row for row in verdicts]


def reviewed_input(repo: Path, input_path: Path) -> Path:
    """A copy of the input whose `PASSING` rows are complete reviews."""
    supplied = json.loads(input_path.read_text(encoding="utf-8"))
    supplied["verdicts"] = reviewed(repo, supplied["verdicts"])
    path = input_path.with_name(f"reviewed-{input_path.name}")
    path.write_text(json.dumps(supplied), encoding="utf-8")
    return path


def finalize(
    repo: Path, input_path: Path, env: dict | None = None, extra: tuple[str, ...] = (),
) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(CHECKER), "finalize-review", CHANGE,
         "--input", str(reviewed_input(repo, input_path)), *extra],
        capture_output=True, text=True, cwd=str(repo), env=dict(os.environ, **(env or {})),
    )


def written(repo: Path) -> dict:
    return json.loads((repo / f"docs/loom/{CHANGE}/attestation.json").read_text(encoding="utf-8"))


def validate(repo: Path, attestation: dict) -> list:
    return attestation_module.validate_attestation(
        repo, git(repo, "rev-parse", "HEAD"), CHANGE, attestation, None
    )


PASSING = [
    {"reviewer": "r1", "vendor": "openai", "model": "m", "lens": "code", "verdict": "PASS", "findings": []},
    {"reviewer": "r2", "vendor": "other", "model": "m", "lens": "code", "verdict": "PASS", "findings": []},
]

# Every dimension of the reviewer contract's `code` lens (agents/reviewer.md).
CODE_SCORES = dict.fromkeys((
    "security", "architecture", "correctness", "naming", "tests", "refactoring",
    "cross-task-coherence", "external-surface-grounding", "principles-conformance",
    "architecture-conformance", "deliberate-simplification", "deletion-first",
), "PASS")


def test_finalize_progress_before_child_exit(tmp_path: Path) -> None:
    repo = make_repo(tmp_path, "python3 wait.py")
    release = tmp_path / "release"
    (repo / "wait.py").write_text(
        "from pathlib import Path\nimport time\n"
        f"while not Path({str(release)!r}).exists():\n    time.sleep(0.01)\n",
    )
    write_probes(repo, 1)
    input_path = reviewed_input(repo, review_input(tmp_path, PASSING, ADVERSARIAL))
    process = subprocess.Popen(
        [sys.executable, str(CHECKER), "finalize-review", CHANGE, "--input", str(input_path)],
        cwd=repo, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
    )
    try:
        assert select.select([process.stderr], [], [], 10)[0], "no progress before child exit"
        first = process.stderr.readline()
        assert first == "finalize-review: package-tests started\n"
        assert process.poll() is None
        release.touch()
        stdout, stderr = process.communicate(timeout=20)
    finally:
        release.touch()
        try:
            process.communicate(timeout=10)
        except subprocess.TimeoutExpired:
            process.kill()
            process.communicate(timeout=10)
    assert process.returncode == 0, stderr
    lines = (first + stderr).splitlines()
    assert lines[:-1] == [
        f"finalize-review: {stage} {state}"
        for stage in ("package-tests", "adversarial") for state in ("started", "passed")
    ]
    assert lines[-1].startswith("Suggested next step: ")
    assert lines[-1].removeprefix("Suggested next step: ").strip()
    assert (first + stderr).count("Suggested next step:") == 1
    assert stdout.startswith("wrote ")


def test_finalize_exit_zero_invalid_evidence(tmp_path: Path) -> None:
    repo = make_repo(tmp_path)
    write_probes(repo, 1)
    (repo / PROBE_0).write_text(
        "# concern: skipped tests must not pass\nimport pytest\n"
        "@pytest.mark.skip\ndef test_skipped():\n    assert True\n",
    )
    commit_all(repo, "skip the probe")
    result = finalize(repo, review_input(tmp_path, PASSING, [
        {"command": f"python3 -m pytest {PROBE_0}", "artifact": PROBE_0},
    ]))
    assert result.returncode == 1
    assert "shows no passed test" in result.stderr
    assert "finalize-review: adversarial failed\n" in result.stderr
    assert "finalize-review: adversarial passed" not in result.stderr
    assert result.stdout == ""
    assert not (repo / f"docs/loom/{CHANGE}/attestation.json").exists()


def test_finalize_stdout_unchanged(tmp_path: Path) -> None:
    repo = make_repo(tmp_path)
    write_probes(repo, 1)
    result = finalize(repo, review_input(tmp_path, PASSING, ADVERSARIAL))
    assert result.returncode == 0, result.stderr
    assert result.stdout == (
        f"wrote docs/loom/{CHANGE}/attestation.json for {written(repo)['content_digest']}\n"
    )


@pytest.mark.parametrize("failure", [None, "exit", "timeout", "execution"])
@pytest.mark.parametrize("broken", ["write", "flush"])
def test_finalize_progress_stream_failure(tmp_path: Path, monkeypatch, failure, broken) -> None:
    repo = make_repo(tmp_path)
    write_probes(repo, 1)
    input_path = reviewed_input(repo, review_input(tmp_path, PASSING, ADVERSARIAL))
    monkeypatch.chdir(repo)
    attempts = []

    class BrokenProgress(io.StringIO):
        def write(self, text):
            if broken == "write" and text.startswith("finalize-review:"):
                raise BrokenPipeError("progress unavailable")
            return super().write(text)

        def flush(self):
            if broken == "flush":
                raise OSError("progress unavailable")

    run = finalize_handler.run_test_command

    def child(*args, **kwargs):
        attempts.append(args[0])
        if failure == "timeout":
            raise subprocess.TimeoutExpired(args[0], 1)
        if failure == "execution":
            raise OSError("child unavailable")
        if failure == "exit":
            return subprocess.CompletedProcess(args[0], 7, "failed child log")
        return run(*args, **kwargs)

    monkeypatch.setattr(finalize_handler, "run_test_command", child)
    out, err = io.StringIO(), BrokenProgress()
    result = finalize_handler.cmd_finalize_review([CHANGE, "--input", str(input_path)], out, err)
    assert result == (1 if failure else 0)
    assert len(attempts) == (1 if failure else 2)
    assert (repo / f"docs/loom/{CHANGE}/attestation.json").exists() == (failure is None)
    if failure:
        assert "BLOCK finalize.package-tests" in err.getvalue()
        assert "finalize-review: package-tests passed" not in err.getvalue()
        assert out.getvalue() == ""


# --- Acceptance 3 -----------------------------------------------------------

@pytest.mark.parametrize("change_kind", ["no-intent", "narrow", "executable"])
def test_mechanical_verification_without_a_report_keeps_evidence_boundaries(
    tmp_path: Path, change_kind: str,
) -> None:
    """Without a report, a checker-narrow change finalizes and claims no
    acceptance status, while an executable change is refused. A malformed
    report is refused in both."""
    with_intent = change_kind != "no-intent"
    executable = change_kind == "executable"
    repo = make_reported_repo(tmp_path) if with_intent else make_narrow_repo(tmp_path)
    report = repo / f"docs/loom/{CHANGE}/acceptance-test-report.md"
    if with_intent:
        report.unlink()
    if executable:
        (repo / "feature.py").write_text(
            "from pathlib import Path\nENABLED = True\n"
            "assert ENABLED and Path('docs/guide.md').is_file()\n",
        )
        (repo / "docs/loom/KICKOFF-DEFAULTS.md").write_text(
            "- package-tests: python3 feature.py — fixture (2026-11-02)\n",
        )
        write_probes(repo, 1)
    elif with_intent:
        commit_all(repo, "mechanical evidence needs no independent report")
    head = git(repo, "rev-parse", "HEAD")

    if executable:
        from loom_checker.reviewers import auto_skipped_steps
        assert "acceptance-test" not in auto_skipped_steps(repo, CHANGE, head)
    verdicts = PASSING if executable else PASSING[:1]
    probes = ADVERSARIAL if executable else []
    supplied = review_input(tmp_path, verdicts, probes)
    result = finalize(repo, supplied)

    if executable:
        for refused in (result, finalize(repo, supplied, extra=("--check",))):
            assert refused.returncode == 1
            [block] = [line for line in refused.stderr.splitlines() if line.startswith("BLOCK ")]
            assert block.startswith("BLOCK finalize.acceptance: ")
            assert "acceptance test report is missing" in block
            assert f"docs/loom/{CHANGE}/acceptance-test-report.md" in block
            assert "run independent acceptance testing and commit the report" in block
            assert "package-tests started" not in refused.stderr  # refused before any run
        assert not (repo / f"docs/loom/{CHANGE}/attestation.json").exists()
    else:
        assert result.returncode == 0, result.stderr
        attestation = written(repo)
        assert [run["kind"] for run in attestation["executions"]] == ["package-tests"]
        assert attestation["selection"] is None  # no typed confirmation was bound
        if with_intent:
            assert attestation["tested_commit"] == attestation["reviewed_commit"] == head
            assert attestation["acceptance_status"] == []  # no independent test claimed
            assert not report.exists()
        assert validate(repo, attestation) == []
        claimed = dict(attestation, acceptance_status=[{"acceptance": 1, "status": "works"}])
        assert validate(repo, claimed)
    if with_intent:
        report.write_text(
            f"{MODEL_LINES}\nTried on 2026-11-02, in a clean copy of the project at {head}.\n\n"
            "| 1 | the guide exists | maybe | incomplete | re-tested |\n",
        )
        commit_all(repo, "a present report still needs valid evidence")
        refused = finalize(repo, review_input(tmp_path, verdicts, probes))
        assert refused.returncode == 1
        assert "intake.attestation-coverage" in refused.stderr


@pytest.mark.parametrize(("name", "section", "line", "accepted"), [
    ("intent", "Constraints", ACCEPTANCE_SKIP, True),
    ("plan", "Risks", ACCEPTANCE_SKIP, True),
    ("plan", "Risks", "skipped-by-instruction: acceptance-test 2026/12/28", False),
    ("plan", "Risks", "skipped-by-instruction: reviewers 2026-12-28", False),
    ("plan", "Risks", f"<!--\n{ACCEPTANCE_SKIP}\n-->", False),
    ("plan", "Risks", f"```text\n{ACCEPTANCE_SKIP}\n```", False),
    ("plan", "Simplicity check", ACCEPTANCE_SKIP, False),
], ids=["intent", "plan", "date-form", "other-step", "comment", "fence", "other-section"])
def test_only_a_recorded_skip_finalizes_without_a_report(
    tmp_path: Path, name: str, section: str, line: str, accepted: bool,
) -> None:
    repo = make_reported_repo(tmp_path)
    (repo / f"docs/loom/{CHANGE}/acceptance-test-report.md").unlink()
    write_probes(repo, 1)
    if name == "intent":
        path = repo / f"docs/loom/intent/{CHANGE}.md"
        text = path.read_text(encoding="utf-8")
        assert f"## {section}\n" in text
        path.write_text(text.replace(f"## {section}\n", f"## {section}\n{line}\n"),
                        encoding="utf-8")
    else:
        (repo / f"docs/loom/{CHANGE}/plan.md").write_text(
            f"# Plan\n\n## {section}\n{line}\n", encoding="utf-8")
    commit_all(repo, "record")

    result = finalize(repo, review_input(tmp_path, PASSING, ADVERSARIAL))

    assert result.returncode == (0 if accepted else 1), result.stderr
    assert ("BLOCK finalize.acceptance: " in result.stderr) is not accepted
    if not accepted:
        assert ("if the user asked to skip it, commit that request as "
                "`skipped-by-instruction: acceptance-test <YYYY-MM-DD>` on its own line "
                "under the plan's Risks or the intent's Constraints") in result.stderr


def unlogged(*reviewers: tuple[str, str, str]) -> str:
    """The label line of each (reviewer, vendor, model) that no session log shows."""
    return "".join(
        f"Reviewer model: {reviewer} — unconfirmed: no execution log of this review was found; "
        f"reported as {vendor} {model}, not checked\n" for reviewer, vendor, model in reviewers)


# For the reviewers that tests give to a repository with a report.
MODEL_LINES = unlogged(("r1", "openai", "m"), ("r2", "other", "m"), ("ann", "openai", "m"))


def make_reported_repo(tmp_path: Path) -> Path:
    """A narrow delta that also carries a confirmed intent and an acceptance
    report naming the commit its evidence was produced on."""
    repo = make_narrow_repo(tmp_path)
    intent = repo / f"docs/loom/intent/{CHANGE}.md"
    intent.parent.mkdir(parents=True, exist_ok=True)
    intent.write_text(
        "# A change\n"
        "originator: tester\n"
        "kind: engineering\n"
        "needs-design: no — internal\n"
        "status: confirmed 2026-09-23\n"
        "\n## Problem\nx\n\n## Proposed outcome\ny\n\n"
        "## Acceptance\n1. the guide exists\n\n"
        "## Constraints\n- none\n\n## Out of scope\n- none\n\n"
        "## Open questions\n- none\n",
        encoding="utf-8",
    )
    tested = commit_all(repo, "intent")
    report = repo / f"docs/loom/{CHANGE}/acceptance-test-report.md"
    report.parent.mkdir(parents=True, exist_ok=True)
    report.write_text(
        f"# A change — what I tried and what happened\n\n{MODEL_LINES}\n"
        f"Tried on 2026-09-23, in a clean copy of the project at {tested[:7]}.\n\n"
        "| # | What you asked for | Verdict | What happened | Re-run |\n"
        "|---|---|---|---|---|\n"
        "| 1 | the guide exists | works | it is there | — |\n",
        encoding="utf-8",
    )
    commit_all(repo, "acceptance report")
    return repo


def test_finalize_binds_the_report_verdicts_into_acceptance_status(
    tmp_path: Path,
) -> None:
    """The generated acceptance_status carries the report's Verdict cells in
    the validator's vocabulary, and the tested/reviewed bookkeeping names
    the tree the evidence was produced on and the tree being finalized."""
    repo = make_reported_repo(tmp_path)

    result = finalize(repo, review_input(tmp_path, PASSING[:1], []))

    assert result.returncode == 0, result.stderr
    attestation = written(repo)
    tested = git(repo, "rev-parse", "HEAD~1")
    assert attestation["tested_commit"] == tested[:7]
    assert attestation["reviewed_commit"] == git(repo, "rev-parse", "HEAD")
    assert attestation["intent_confirmed_sha"] is None  # no pin in the fixture intent
    assert attestation["acceptance_status"] == [{"acceptance": 1, "status": "works"}]
    assert validate(repo, attestation) == []


@pytest.mark.parametrize(("old_pin", "restore"), [
    (False, False), (True, False), (False, True), (True, True), (False, "merge"),
])
def test_finalizer_anchors_the_latest_confirmed_intent(
    tmp_path: Path, old_pin: bool, restore: bool | str,
) -> None:
    from loom_checker.helpers import load_manifest
    from loom_checker.rule_checks.intent_version import check_intent_version, intent_identity

    repo = make_reported_repo(tmp_path)
    intent = repo / f"docs/loom/intent/{CHANGE}.md"
    message = f"docs(loom): intent {CHANGE} confirmed\n\nneeds-design: no — internal"
    if old_pin:
        pin = intent_identity(intent)
        intent.write_text(intent.read_text().replace(
            "status: confirmed 2026-09-23\n", f"status: confirmed 2026-09-23\nintent_confirmed_sha: {pin}\n",
        ))
        commit_all(repo, message)
    old_text = intent.read_text()
    historical = git(repo, "rev-parse", "HEAD")
    historical_pin = intent_identity(intent) if old_pin else None
    if restore == "merge":
        git(repo, "branch", "old-intent")
    new_text = "\n".join(line for line in old_text.splitlines() if not line.startswith("intent_confirmed_sha:")) + "\n"
    intent.write_text(new_text.replace("the guide exists", "the updated guide exists"))
    new_pin = intent_identity(intent)
    intent.write_text(intent.read_text().replace(
        "status: confirmed 2026-09-23\n", f"status: confirmed 2026-09-23\nintent_confirmed_sha: {new_pin}\n",
    ))
    confirmed = commit_all(repo, message)
    # The newer confirmation on HEAD cannot change an explicitly older tree.
    assert check_intent_version(load_manifest(), repo, CHANGE, {},
                                {"intent_confirmed_sha": historical_pin}, commit=historical) == []
    if restore == "merge":
        git(repo, "checkout", "-q", "old-intent")
        (repo / "other.md").write_text("# unrelated work\n")
        commit_all(repo, "unrelated work on older intent")
        git(repo, "checkout", "-q", "feature")
        git(repo, "merge", "--no-ff", "--no-commit", "old-intent")
        intent.write_text(old_text)
        commit_all(repo, "merge with the older intent restored")
    elif restore:
        intent.write_text(old_text)
        commit_all(repo, "restore the entire older intent")
    assert check_intent_version(load_manifest(), repo, CHANGE, {},
                                {"intent_confirmed_sha": new_pin}, commit=confirmed) == []
    tested = git(repo, "rev-parse", "HEAD")
    report = repo / f"docs/loom/{CHANGE}/acceptance-test-report.md"
    report.write_text(
        f"{MODEL_LINES}\nTried on 2026-11-02, in a clean copy of the project at {tested}.\n\n"
        "| 1 | the guide exists | works | observed | re-tested |\n",
    )
    commit_all(repo, "test the current intent version")
    result = finalize(repo, review_input(tmp_path, PASSING[:1], []))
    if restore:
        assert result.returncode == 1, result.stdout
        assert "intake.intent-version" in result.stderr
    else:
        assert result.returncode == 0, result.stderr
        assert written(repo)["intent_confirmed_sha"] == new_pin
        assert validate(repo, written(repo)) == []


def test_unrecorded_reconfirmation_is_refused_before_any_execution(tmp_path: Path) -> None:
    from loom_checker.rule_checks.intent_version import intent_identity

    repo = make_reported_repo(tmp_path)
    intent = repo / f"docs/loom/intent/{CHANGE}.md"
    subject = f"docs(loom): intent {CHANGE} confirmed"
    unpinned = intent.read_text()

    def pinned(text: str) -> str:
        intent.write_text(text)
        status = "status: confirmed 2026-09-23\n"
        return text.replace(status, f"{status}intent_confirmed_sha: {intent_identity(intent)}\n")

    original = pinned(unpinned)
    updated = pinned(unpinned.replace("the guide exists", "the updated guide exists"))
    intent.write_text(original)
    commit_all(repo, subject)
    supplied = review_input(tmp_path, PASSING[:1], [])
    unchanged = finalize(repo, supplied, extra=("--check",))
    assert unchanged.returncode == 0, unchanged.stderr

    intent.write_text(updated)
    (repo / "docs/guide.md").write_text("# updated guide\n")
    commit_all(repo, "docs: update the guide")
    for refused in (finalize(repo, supplied, extra=("--check",)), finalize(repo, supplied)):
        assert refused.returncode == 1, refused.stdout
        assert "intake.intent-version" in refused.stderr
        assert f"`{subject}`" in refused.stderr
        assert "finalize-review: package-tests" not in refused.stderr

    # The recovery the message gives for an update that is already committed.
    intent.write_text(original)
    commit_all(repo, "docs: put the confirmed intent back")
    # The right subject with the old pin is refused, and the message says how to renew it.
    intent.write_text(original.replace("the guide exists", "the updated guide exists"))
    commit_all(repo, subject)
    stale = finalize(repo, supplied, extra=("--check",))
    assert stale.returncode == 1, stale.stdout
    for text in ("has an invalid intent pin", "| git hash-object --stdin`", "`needs-design:` line"):
        assert text in stale.stderr
    intent.write_text(updated)
    commit_all(repo, subject)
    recovered = finalize(repo, supplied, extra=("--check",))
    assert recovered.returncode == 0, recovered.stderr


def trunkless_clone(origin: Path, tmp_path: Path, branch: str = "feature") -> Path:
    """The same commit, cloned the way CI fetches one branch: no trunk, so
    the committed delta cannot be recomputed at all."""
    clone = tmp_path / "clone"
    subprocess.run(
        ["git", "clone", "-q", "--single-branch", "--branch", branch, "--no-tags",
         str(origin), str(clone)],
        capture_output=True, text=True, check=True,
    )
    git(clone, "remote", "remove", "origin")
    return clone


def test_finalize_refuses_a_wide_delta_whose_delta_cannot_be_read(tmp_path: Path) -> None:
    """Finalize MAKES the evidence, so it may not read "cannot tell" as "every
    step is skipped". A checkout that resolves no trunk cannot know the delta
    is wide, and the permissive reading let a change touching production code
    finalize with no adversarial execution at all."""
    origin = make_repo(tmp_path)
    clone = trunkless_clone(origin, tmp_path)
    # Precondition: the delta really is unreadable here, and really is wide there.
    from loom_checker.reviewers import committed_branch_delta

    assert committed_branch_delta(clone, CHANGE) is None
    assert committed_branch_delta(origin, CHANGE)[0] == {"feature.py"}

    refused = finalize(clone, review_input(tmp_path, PASSING, []))

    assert refused.returncode == 1, refused.stdout
    assert "finalize.delta" in refused.stderr
    assert not (clone / f"docs/loom/{CHANGE}/attestation.json").exists()


def test_finalize_and_attestation_refuse_alike_with_one_message(tmp_path: Path) -> None:
    """Acceptance 10: one predicate, one message, both call sites."""
    from loom_checker.probes import missing_adversarial_execution

    reason = missing_adversarial_execution(0, set())
    assert reason and missing_adversarial_execution(1, set()) is None
    assert missing_adversarial_execution(0, {"adversarial"}) is None

    repo = make_repo(tmp_path)
    write_probes(repo, 1)
    refused = finalize(repo, review_input(tmp_path, PASSING, []))
    assert refused.returncode == 1
    assert f"BLOCK finalize.adversarial: {reason}" in refused.stderr

    accepted = finalize(repo, review_input(
        tmp_path, PASSING, ADVERSARIAL
    ))
    assert accepted.returncode == 0, accepted.stderr
    attestation = written(repo)
    stripped = dict(attestation, executions=[
        run for run in attestation["executions"] if run["kind"] != "adversarial"
    ])
    assert [msg for _, msg in validate(repo, stripped)] == [reason]


NO_PROGRAM = {"no_program": "every attack failed and no repository test covers it"}


def test_a_recorded_no_program_outcome_finalizes_and_revalidates(tmp_path: Path) -> None:
    """Intent 2026-10-26 Acceptance 1: no program, a recorded reason, no deadlock."""
    repo = make_repo(tmp_path)

    accepted = finalize(repo, review_input(tmp_path, PASSING, [NO_PROGRAM]))

    assert accepted.returncode == 0, accepted.stderr
    attestation = written(repo)
    assert attestation["executions"][1:] == [{"kind": "adversarial", **NO_PROGRAM}]
    assert validate(repo, attestation) == []


@pytest.mark.parametrize("adversarial, stored, reason", [
    ([{"no_program": "  "}], False, "a no-program outcome needs a reason on one line, with no surrounding whitespace or HTML comment"),
    ([{"no_program": "reason \n"}], False, "a no-program outcome needs a reason on one line, with no surrounding whitespace or HTML comment"),
    ([{"no_program": "a <!-- x --> b"}], False, "a no-program outcome needs a reason on one line, with no surrounding whitespace or HTML comment"),
    ([{"no_program": "a b"}], False, "a no-program outcome needs a reason on one line, with no surrounding whitespace or HTML comment"),
    ([{"no_program": "a\x0cb"}], False, "a no-program outcome needs a reason on one line, with no surrounding whitespace or HTML comment"),
    ([NO_PROGRAM, *ADVERSARIAL], False,
     "a no-program outcome contradicts another adversarial record or a program stored for this change"),
    ([], False,
     "the adversarial step left no outcome: record its programs, or a no-program outcome with its reason"),
    ([NO_PROGRAM], True,
     "a no-program outcome contradicts another adversarial record or a program stored for this change"),
], ids=["blank-reason", "untrimmed-reason", "commented-reason", "line-separator-reason", "form-feed-reason", "beside-a-program", "no-record", "beside-a-stored-program"])
def test_a_no_program_outcome_needs_a_reason_and_no_program(
    tmp_path: Path, adversarial: list, stored: bool, reason: str,
) -> None:
    repo = make_repo(tmp_path)
    if stored:
        write_probes(repo, 1)

    refused = finalize(repo, review_input(tmp_path, PASSING, adversarial))

    assert refused.returncode == 1
    assert "BLOCK finalize.adversarial" in refused.stderr
    assert reason in refused.stderr
    assert not (repo / f"docs/loom/{CHANGE}/attestation.json").exists()


def write_probes(repo: Path, count: int, concern: bool = True) -> None:
    """Commit `count` probe programs for this change, replacing any earlier set."""
    directory = repo / f"docs/loom/{CHANGE}/evidence/probes"
    if directory.is_dir():
        for stale in directory.iterdir():
            stale.unlink()
    directory.mkdir(parents=True, exist_ok=True)
    head = "# concern: a boundary input the code never rejects\n" if concern else ""
    for index in range(count):
        (directory / f"probe_{index}.py").write_text(
            f'"""Probe {index}."""\n{head}assert True\n', encoding="utf-8"
        )
    commit_all(repo, f"probes {count}")


def run_with_probes(repo: Path, tmp_path: Path) -> subprocess.CompletedProcess:
    return finalize(repo, review_input(
        tmp_path, PASSING, ADVERSARIAL
    ))


def test_cap_probe_programs_pass_and_one_more_is_refused(tmp_path: Path) -> None:
    """Policy boundary: five probe programs pass and a sixth is refused."""
    repo = make_repo(tmp_path)
    write_probes(repo, 5)
    stored = [PROBE_0.replace("probe_0", f"probe_{index}") for index in range(5)]
    accepted = finalize(repo, review_input(
        tmp_path, PASSING,
        [{"command": f"python3 {path}", "artifact": path} for path in stored],
    ))
    assert accepted.returncode == 0, accepted.stderr

    write_probes(repo, 6)
    refused = run_with_probes(repo, tmp_path)
    assert refused.returncode == 1
    assert "BLOCK adversarial.proportionate" in refused.stderr
    assert "6 probe programs" in refused.stderr


def test_probe_program_without_a_concern_line_is_refused(tmp_path: Path) -> None:
    """Acceptance 4: every committed probe program names what it defends against."""
    repo = make_repo(tmp_path)
    write_probes(repo, 2, concern=False)

    refused = run_with_probes(repo, tmp_path)

    assert refused.returncode == 1
    assert "BLOCK adversarial.proportionate" in refused.stderr
    assert "concern:" in refused.stderr
    assert "probe_0.py" in refused.stderr


def test_a_shell_probe_program_counts_against_the_cap(tmp_path: Path) -> None:
    """The protocol says "program", not "Python file": a `.sh` probe is run
    like any other and is counted like any other."""
    repo = make_repo(tmp_path)
    write_probes(repo, 1)
    directory = repo / f"docs/loom/{CHANGE}/evidence/probes"
    for index in range(MAX_PROBE_PROGRAMS):
        (directory / f"shell_{index}.sh").write_text(
            "# concern: a boundary the code never rejects\nexit 0\n", encoding="utf-8"
        )
    commit_all(repo, "shell probes")

    refused = run_with_probes(repo, tmp_path)

    assert refused.returncode == 1
    assert "BLOCK adversarial.proportionate" in refused.stderr
    assert f"{1 + MAX_PROBE_PROGRAMS} probe programs" in refused.stderr


def test_an_extension_less_program_is_counted_and_keeps_a_delta_wide(
    tmp_path: Path,
) -> None:
    """A closed suffix list is a list of the names a program may be given. An
    executable with no extension -- a shebang, or git's 100755 mode -- is run
    like any other program, and used to escape the cap, the `concern:` line and
    the delta-width rule at once."""
    from loom_checker.reviewers import auto_skipped_steps

    repo = make_narrow_repo(tmp_path)
    runner = repo / f"docs/loom/{CHANGE}/evidence/probes/run"
    runner.parent.mkdir(parents=True, exist_ok=True)
    runner.write_text("#!/bin/sh\nexit 0\n", encoding="utf-8")
    runner.chmod(0o755)
    skip_acceptance_test(repo)
    head = commit_all(repo, "an extension-less probe program")

    from loom_checker.probes import committed_probe_programs

    assert committed_probe_programs(repo, head, CHANGE) == [
        f"docs/loom/{CHANGE}/evidence/probes/run"
    ]
    assert "adversarial" not in auto_skipped_steps(repo, CHANGE, head)

    refused = finalize(repo, review_input(tmp_path, PASSING, []))
    assert refused.returncode == 1
    assert "BLOCK finalize.adversarial" in refused.stderr


def test_a_program_in_the_store_outside_the_probe_directory_is_refused(
    tmp_path: Path,
) -> None:
    """A program one directory up is executed by finalize-review and counted
    by nothing, so the rule refuses it where it sits."""
    repo = make_repo(tmp_path)
    write_probes(repo, 1)
    stray = repo / f"docs/loom/{CHANGE}/helper.py"
    stray.write_text("# concern: stated, and in the wrong place\nassert True\n", encoding="utf-8")
    commit_all(repo, "stray program")

    refused = run_with_probes(repo, tmp_path)

    assert refused.returncode == 1
    assert "BLOCK adversarial.proportionate" in refused.stderr
    assert f"docs/loom/{CHANGE}/helper.py" in refused.stderr


def test_finalize_refuses_an_adversarial_artifact_outside_the_probe_directory(
    tmp_path: Path,
) -> None:
    """`src.py` exists in the commit and the command really runs it, which was
    enough to have finalize-review execute it as a probe and count it nowhere."""
    repo = make_repo(tmp_path)
    write_probes(repo, 1)

    refused = finalize(repo, review_input(
        tmp_path, PASSING, [{"command": "python3 src.py", "artifact": "src.py"}]
    ))

    assert refused.returncode == 1
    assert "BLOCK finalize.adversarial" in refused.stderr
    # Both legal homes are named, so the refusal says where the program may go.
    assert f"docs/loom/{CHANGE}/evidence/probes/" in refused.stderr
    assert "package suite" in refused.stderr


def graduate(repo: Path, name: str = "test_graduated_probe.py") -> str:
    """Commit a probe program where the repository's own runner collects it,
    together with the runner that declares that inventory."""
    runner = repo / "scripts/run_package_tests.py"
    runner.parent.mkdir(parents=True, exist_ok=True)
    runner.write_text(
        (Path(__file__).resolve().parents[2] / "scripts/run_package_tests.py")
        .read_text(encoding="utf-8"),
        encoding="utf-8",
    )
    graduated = repo / "loom-code/tests" / name
    graduated.parent.mkdir(parents=True, exist_ok=True)
    graduated.write_text(
        "# concern: the defect this probe caught, now pinned for every change\n"
        "def test_graduated() -> None:\n    assert True\n",
        encoding="utf-8",
    )
    commit_all(repo, "graduate the probe into the suite")
    return f"loom-code/tests/{name}"


def test_ordinary_files_skip_collection(tmp_path: Path, monkeypatch) -> None:
    repo = make_repo(tmp_path)
    graduate_many(repo, 2, concern=False)
    calls = []
    monkeypatch.setattr(probes, "suite_collection", lambda *args: (calls.append(args), ""))

    assert probes.graduated_probe_programs(repo, git(repo, "rev-parse", "HEAD"), CHANGE) == []
    assert calls == []


@pytest.mark.parametrize("collected", [True, False, None])
@pytest.mark.parametrize("moved", [False, True])
def test_marked_moved_unknown_collection(tmp_path: Path, monkeypatch, collected, moved) -> None:
    repo = make_repo(tmp_path)
    artifact = graduate(repo)
    if moved:
        git(repo, "branch", "-f", "main", "HEAD")
        destination = "loom-code/tests/test_moved.py"
        git(repo, "mv", artifact, destination)
        commit_all(repo, "move existing probe")
        artifact = destination
    calls = []

    def collect(_repo, path):
        calls.append(path)
        return collected, "unavailable" if collected is None else ""

    monkeypatch.setattr(probes, "suite_collection", collect)
    actual = probes.graduated_probe_programs(repo, git(repo, "rev-parse", "HEAD"), CHANGE)
    assert actual == ([artifact] if not moved and collected is not False else [])
    assert calls == ([] if moved else [artifact])


def test_finalize_accepts_a_graduated_program_the_suite_already_runs(
    tmp_path: Path,
) -> None:
    """A probe that earned its place leaves the change's store for the package
    suite. It is still an adversarial execution, and the empty store is not a
    missing one."""
    repo = make_repo(tmp_path)
    graduated = graduate(repo)
    assert not (repo / f"docs/loom/{CHANGE}/evidence/probes").exists()

    result = finalize(repo, review_input(
        tmp_path, PASSING,
        [{"command": f"python3 -m pytest {graduated}", "artifact": graduated}],
    ))

    assert result.returncode == 0, result.stderr
    executions = written(repo)["executions"]
    assert [run["artifact"] for run in executions if run["kind"] == "adversarial"] == [
        graduated
    ]


def test_runner_honors_configured_pytest_file_names_and_ignores(tmp_path: Path) -> None:
    repo = make_repo(tmp_path, "python3 scripts/run_package_tests.py --loom-family")
    runner = repo / "scripts/run_package_tests.py"
    runner.parent.mkdir()
    runner.write_text(
        "import subprocess\nimport sys\n"
        "def loom_family_commands(repo):\n"
        "    return [[sys.executable, '-m', 'pytest', 'tests']]\n"
        "if __name__ == '__main__':\n"
        "    raise SystemExit(subprocess.call(loom_family_commands(None)[0]))\n",
        encoding="utf-8",
    )
    tests = repo / "tests"
    tests.mkdir()
    (tests / "check_kept.py").write_text(
        "def test_kept():\n    assert True\n", encoding="utf-8",
    )
    graduated = tests / "check_graduated_probe.py"
    graduated.write_text(
        "# concern: a defect now covered on every change\n"
        "def test_graduated():\n    assert True\n", encoding="utf-8",
    )
    config = repo / "pytest.ini"
    config.write_text("[pytest]\npython_files = check_*.py\n", encoding="utf-8")
    commit_all(repo, "graduate a configured pytest file")
    artifact = "tests/check_graduated_probe.py"
    input_path = review_input(tmp_path, PASSING, [
        {"command": f"python3 -m pytest {artifact}", "artifact": artifact},
    ])

    assert suite_collects(repo, artifact)
    accepted = finalize(repo, input_path)
    assert accepted.returncode == 0, accepted.stderr
    assert [run["artifact"] for run in written(repo)["executions"]
            if run["kind"] == "adversarial"] == [artifact]

    config.write_text(
        f"[pytest]\npython_files = check_*.py\naddopts = --ignore={artifact}\n",
        encoding="utf-8",
    )
    commit_all(repo, "ignore the configured pytest file")
    assert not suite_collects(repo, artifact)
    refused = finalize(repo, input_path)
    assert refused.returncode == 1
    assert "BLOCK finalize.adversarial" in refused.stderr
    assert "package suite already runs" in refused.stderr


def test_runnerless_pytest_suite_finalizes_a_collected_probe(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    repo = make_repo(tmp_path, "python3 -m pytest -q tests")
    (repo / "pytest.ini").write_text("[pytest]\naddopts = -q\n", encoding="utf-8")
    monkeypatch.setenv("PYTEST_ADDOPTS", "-q")
    graduated = repo / "tests/test_graduated_probe.py"
    graduated.parent.mkdir()
    graduated.write_text(
        "# concern: a defect now covered on every change\n"
        "def test_graduated() -> None:\n    assert True\n", encoding="utf-8"
    )
    commit_all(repo, "graduate into direct pytest suite")

    result = finalize(repo, review_input(tmp_path, PASSING, [
        # -v offsets the two configured -q, so pytest still prints its summary.
        {"command": "python3 -m pytest -v tests/test_graduated_probe.py",
         "artifact": "tests/test_graduated_probe.py"},
    ]))

    assert result.returncode == 0, result.stderr
    assert [run["artifact"] for run in written(repo)["executions"]
            if run["kind"] == "adversarial"] == ["tests/test_graduated_probe.py"]


def test_conda_pytest_suite_accepts_execution_and_refuses_noop(tmp_path: Path) -> None:
    binary = tmp_path / "bin"
    binary.mkdir()
    conda = binary / "conda"
    conda.write_text("#!/bin/sh\nshift 3\nexec \"$@\"\n", encoding="utf-8")
    conda.chmod(0o755)
    env = {"PATH": f"{binary}{os.pathsep}{os.environ['PATH']}"}
    repo = make_repo(tmp_path, "conda run -n loom-test python3 -m pytest -q tests")
    (repo / "pytest.ini").write_text("[pytest]\naddopts = -q\n", encoding="utf-8")
    graduated = repo / "tests/test_graduated_probe.py"
    graduated.parent.mkdir()
    graduated.write_text(
        "# concern: a defect now covered on every change\n"
        "def test_graduated() -> None:\n    assert True\n", encoding="utf-8",
    )
    commit_all(repo, "graduate into conda pytest suite")
    artifact = "tests/test_graduated_probe.py"

    refused = finalize(repo, review_input(tmp_path, PASSING, [{
        "command": f"conda run -n loom-test python3 -c 0 {artifact}",
        "artifact": artifact,
    }]), env)
    assert refused.returncode == 1
    assert "BLOCK finalize.adversarial" in refused.stderr

    accepted = finalize(repo, review_input(tmp_path, PASSING, [{
        "command": f"conda run -n loom-test python3 -m pytest {artifact}",
        "artifact": artifact,
    }]), env)
    assert accepted.returncode == 0, accepted.stderr
    assert [run["artifact"] for run in written(repo)["executions"]
            if run["kind"] == "adversarial"] == [artifact]


@pytest.mark.parametrize("directory, accepted", [("tests", True), ("checks", False)])
def test_uv_pytest_suite_finalizes_only_a_collected_graduated_probe(
    tmp_path: Path, directory: str, accepted: bool
) -> None:
    binary = tmp_path / "bin"
    binary.mkdir()
    uv = binary / "uv"
    # Drops `run` and its options, then runs the wrapped python argv.
    uv.write_text(
        "#!/bin/sh\nwhile [ $# -gt 0 ]; do case \"$1\" in python*) break;; esac; shift; done\n"
        "exec \"$@\"\n", encoding="utf-8",
    )
    uv.chmod(0o755)
    env = {"PATH": f"{binary}{os.pathsep}{os.environ['PATH']}"}
    repo = make_repo(tmp_path, "uv run --locked python3 -m pytest -q tests")
    artifact = f"{directory}/test_graduated_probe.py"
    (repo / directory).mkdir()
    (repo / artifact).write_text(
        "# concern: a defect now covered on every change\n"
        "def test_graduated() -> None:\n    assert True\n", encoding="utf-8",
    )
    commit_all(repo, "graduate into uv pytest suite")

    result = finalize(repo, review_input(tmp_path, PASSING, [{
        "command": f"uv run --locked python3 -m pytest {artifact}",
        "artifact": artifact,
    }]), env)

    if accepted:
        assert result.returncode == 0, result.stderr
        assert [run["artifact"] for run in written(repo)["executions"]
                if run["kind"] == "adversarial"] == [artifact]
    else:
        assert result.returncode == 1
        assert "BLOCK finalize.adversarial" in result.stderr


def test_runnerless_pytest_refuses_uncollected_and_broken_suites(tmp_path: Path) -> None:
    repo = make_repo(tmp_path, "python3 -m pytest -q tests")
    tests = repo / "tests"
    tests.mkdir()
    (tests / "test_kept.py").write_text(
        "def test_kept() -> None:\n    assert True\n", encoding="utf-8"
    )
    ignored = tests / "helper_probe.py"
    ignored.write_text("# concern: uncollected\nassert True\n", encoding="utf-8")
    commit_all(repo, "add uncollected neighbour")
    artifact = "tests/helper_probe.py"
    input_path = review_input(tmp_path, PASSING, [
        {"command": f"python3 {artifact}", "artifact": artifact},
    ])

    refused = finalize(repo, input_path)
    assert refused.returncode == 1
    assert "BLOCK finalize.adversarial" in refused.stderr

    ignored.rename(tests / "test_ignored.py")
    (tests / "test_ignored.py").write_text(
        "# concern: collection must succeed\n"
        "def test_ignored() -> None:\n    assert True\n", encoding="utf-8"
    )
    assert suite_collects(repo, "tests/test_ignored.py")
    (tests / "conftest.py").write_text("raise RuntimeError('collection broken')\n", encoding="utf-8")
    commit_all(repo, "break collection")
    artifact = "tests/test_ignored.py"
    assert not suite_collects(repo, artifact)
    refused = finalize(repo, review_input(tmp_path, PASSING, [
        {"command": f"python3 {artifact}", "artifact": artifact},
    ]))
    assert refused.returncode == 1
    assert "BLOCK finalize.adversarial" in refused.stderr
    assert "collection unavailable" in refused.stderr
    assert "collection broken" in refused.stderr


def test_runner_collection_uses_declared_package_environment(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    env_only = tmp_path / "env-only"
    env_only.mkdir()
    (env_only / "suite_dependency.py").write_text("VALUE = True\n", encoding="utf-8")
    binary = tmp_path / "bin"
    binary.mkdir()
    conda = binary / "conda"
    conda.write_text(
        "#!/bin/sh\nshift 3\n"
        f"export PYTHONPATH='{env_only}':\"$PYTHONPATH\"\n"
        "exec \"$@\"\n", encoding="utf-8",
    )
    conda.chmod(0o755)
    monkeypatch.setenv("PATH", f"{binary}{os.pathsep}{os.environ['PATH']}")
    repo = make_repo(
        tmp_path,
        "conda run -n loom-test python3 scripts/run_package_tests.py --loom-family",
    )
    runner = repo / "scripts/run_package_tests.py"
    runner.parent.mkdir()
    runner.write_text(
        "import suite_dependency\n"
        "def loom_family_commands(repo):\n"
        "    return [['python3', '-m', 'pytest', 'tests']]\n",
        encoding="utf-8",
    )
    tests = repo / "tests"
    tests.mkdir()
    (tests / "test_kept.py").write_text(
        "import suite_dependency\n"
        "def test_kept():\n    assert suite_dependency.VALUE\n", encoding="utf-8",
    )
    (tests / "test_ignored.py").write_text(
        "def test_ignored():\n    assert True\n", encoding="utf-8",
    )
    (repo / "pytest.ini").write_text(
        "[pytest]\naddopts = --ignore=tests/test_ignored.py\n", encoding="utf-8",
    )
    assert suite_collects(repo, "tests/test_kept.py")
    assert not suite_collects(repo, "tests/test_ignored.py")


def graduate_many(repo: Path, count: int, concern: bool = True) -> list[str]:
    """Commit `count` graduated probe programs where the runner collects them."""
    names = [f"test_graduated_{index}.py" for index in range(count)]
    for name in names:
        graduate(repo, name)
    if not concern:
        for name in names:
            path = repo / "loom-code/tests" / name
            path.write_text(
                "def test_graduated() -> None:\n    assert True\n", encoding="utf-8"
            )
        commit_all(repo, "ordinary tests, not the adversary's output")
    return [f"loom-code/tests/{name}" for name in names]


def test_a_graduated_program_spends_against_the_cap(tmp_path: Path) -> None:
    """Graduation empties the change's store, so counting only that store
    counted zero however many programs the change actually committed. A
    program that leaves the store for the suite still spends against the
    ceiling."""
    repo = make_repo(tmp_path)
    graduated = graduate_many(repo, MAX_PROBE_PROGRAMS)
    assert not (repo / f"docs/loom/{CHANGE}/evidence/probes").exists()

    accepted = finalize(repo, review_input(
        tmp_path, PASSING,
        [{"command": f"python3 -m pytest {path}", "artifact": path} for path in graduated],
    ))
    assert accepted.returncode == 0, accepted.stderr

    graduate(repo, "test_graduated_one_too_many.py")
    refused = finalize(repo, review_input(
        tmp_path, PASSING,
        [{"command": f"python3 {graduated[0]}", "artifact": graduated[0]}],
    ))

    assert refused.returncode == 1
    assert "BLOCK adversarial.proportionate" in refused.stderr
    assert f"{MAX_PROBE_PROGRAMS + 1} " in refused.stderr


def test_an_executed_artifact_outside_the_store_spends_against_the_cap(
    tmp_path: Path,
) -> None:
    """What finalize-review is about to run is the adversary's output whether
    or not the tree still holds it under the store."""
    repo = make_repo(tmp_path)
    write_probes(repo, MAX_PROBE_PROGRAMS)
    graduated = graduate(repo, "test_graduated_extra.py")

    refused = finalize(repo, review_input(
        tmp_path, PASSING,
        [{"command": f"python3 {graduated}", "artifact": graduated}],
    ))

    assert refused.returncode == 1
    assert "BLOCK adversarial.proportionate" in refused.stderr
    assert f"{MAX_PROBE_PROGRAMS + 1} " in refused.stderr


def test_an_ordinary_new_test_does_not_spend_against_the_cap(tmp_path: Path) -> None:
    """The `concern:` line is what makes a suite file the adversary's output.
    A change that adds six ordinary tests adds no probe programs."""
    repo = make_repo(tmp_path)
    graduate_many(repo, MAX_PROBE_PROGRAMS + 1, concern=False)
    write_probes(repo, 1)

    accepted = run_with_probes(repo, tmp_path)

    assert accepted.returncode == 0, accepted.stderr


def test_a_graduated_program_without_a_concern_line_is_refused_when_executed(
    tmp_path: Path,
) -> None:
    """Executing it is the claim that it is a probe, so it answers for the
    `concern:` line wherever it now lives."""
    repo = make_repo(tmp_path)
    graduated = graduate_many(repo, 1, concern=False)[0]

    refused = finalize(repo, review_input(
        tmp_path, PASSING,
        [{"command": f"python3 {graduated}", "artifact": graduated}],
    ))

    assert refused.returncode == 1
    assert "BLOCK adversarial.proportionate" in refused.stderr
    assert "concern:" in refused.stderr
    assert graduated in refused.stderr


def test_a_file_the_suite_never_collects_is_still_refused(tmp_path: Path) -> None:
    """The runner's inventory is read, not its directories trusted: a file that
    pytest would not collect is in neither home."""
    repo = make_repo(tmp_path)
    graduate(repo)
    stray = repo / "loom-code/tests/helper_probe.py"
    stray.write_text("# concern: none\nassert True\n", encoding="utf-8")
    commit_all(repo, "uncollected neighbour")

    refused = finalize(repo, review_input(
        tmp_path, PASSING,
        [{"command": "python3 loom-code/tests/helper_probe.py",
          "artifact": "loom-code/tests/helper_probe.py"}],
    ))

    assert refused.returncode == 1
    assert "BLOCK finalize.adversarial" in refused.stderr
    assert f"docs/loom/{CHANGE}/evidence/probes/" in refused.stderr
    assert "package suite" in refused.stderr


def test_reviewers_skipped_in_plain_words_leave_the_change_unattested(tmp_path: Path) -> None:
    """A plain-words skip of reviewers runs no reviewer, so finalize-review
    refuses and writes nothing; the branch status is `absent`."""
    repo = make_repo(tmp_path)
    refused = finalize(repo, review_input(tmp_path, [], []))
    assert refused.returncode == 1
    assert "finalize.verdicts" in refused.stderr
    assert not (repo / f"docs/loom/{CHANGE}/attestation.json").exists()
    assert verification.verification_status(repo, CHANGE) == "absent"


@pytest.mark.parametrize("selection", [
    "user-decided — second-vendor selection-confirmed: claude",
    "3. user-decided — second-vendor selection-confirmed: claude",
])
def test_selected_outside_review_with_skipped_reviewers_stays_unattested(
    tmp_path: Path,
    selection: str,
) -> None:
    repo = make_repo(tmp_path)
    plan = repo / f"docs/loom/{CHANGE}/plan.md"
    plan.write_text(
        f"## Risks\n{selection}\n{ACCEPTANCE_SKIP}\n",
        encoding="utf-8",
    )
    commit_all(repo, "select outside review")

    refused = finalize(repo, review_input(tmp_path, [], []))

    assert refused.returncode == 1
    assert "finalize.verdicts" in refused.stderr
    assert not (repo / f"docs/loom/{CHANGE}/attestation.json").exists()
    assert verification.verification_status(repo, CHANGE) == "absent"


def test_v2_without_selection_keeps_every_floor(tmp_path: Path) -> None:
    repo = make_repo(tmp_path)
    write_probes(repo, 1)
    assert finalize(repo, review_input(
        tmp_path, PASSING, ADVERSARIAL
    )).returncode == 0
    attestation = written(repo)
    assert attestation["schema"] == "loom-attestation/v2"
    assert attestation["selection"] is None
    assert validate(repo, attestation) == []
    for mutate in (
        lambda a: a.update(verdicts=[]),
        lambda a: a.update(executions=[x for x in a["executions"] if x["kind"] != "adversarial"]),
        lambda a: a.update(executions=[x for x in a["executions"] if x["kind"] != "package-tests"]),
    ):
        broken = json.loads(json.dumps(attestation))
        mutate(broken)
        assert validate(repo, broken) != []
    # A non-null selection can no longer match anything.
    assert validate(repo, dict(attestation, selection={"skip": []})) != []


def test_usage_error_and_dirty_tree_are_refused(tmp_path: Path) -> None:
    repo = make_repo(tmp_path)
    usage = subprocess.run(
        [sys.executable, str(CHECKER), "finalize-review", CHANGE, "--bogus"],
        capture_output=True, text=True, cwd=str(repo))
    assert usage.returncode == 2
    (repo / "dirty.txt").write_text("x", encoding="utf-8")
    dirty = finalize(repo, review_input(tmp_path, [], []))
    assert dirty.returncode == 1 and "finalize.clean-tree" in dirty.stderr
