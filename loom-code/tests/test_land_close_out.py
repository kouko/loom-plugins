# concern: A close-out could merge a change whose verification never passed, because only prose stood between the request and the merge.
"""`land --accepted-by <name> --close-out`: the merge a close-out request
runs refuses, before any remote call other than the default-branch lookup a
checkout without a local trunk ref needs, unless the verification status of
the committed content is `valid` and every Acceptance status the attestation
recorded is `works`. It refuses when the spec defines a UI flow, which no
recorded status covers, when the probe programs cannot be counted from
committed data, and when the fork it verified against is not the PR base's.
Without a report, only a committed instruction to skip the acceptance test,
or a delta narrow enough that the review policy skips it, lets the merge go
on. Land never reads the report's Markdown and executes no repository code.

Reuses the land merge fixtures: the repository is real, every git and gh
network call goes through the recorded fake.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import test_verification_status as verification_fixtures
from loom_checker import digest
from loom_checker.command_handlers import land
from loom_checker.helpers import load_manifest
from test_land_merge import git, invoke, lookup_only, no_merge


def report(verdicts, head: str, table=None) -> str:
    """The template's report, one row per verdict, tried on `head`; `table`
    replaces its Verdict table."""
    rows = "\n".join(f"| {n} | Line {n} | {v} | It did what line {n} asks. | — |"
                     for n, v in enumerate(verdicts, start=1))
    return (
        "# Change — what I tried and what happened\n\n"
        f"Tried on 2026-12-21, in a clean copy of the project at {head}.\n\n"
        "## What you asked for, one line at a time\n\n"
        + (table or "| # | What you asked for | Verdict | What happened | Re-run |\n"
                    f"|---|---|---|---|---|\n{rows}\n")
    )


def prepare(*, verdicts=None, code=True, risks="", constraints="", spec=None, attestation=None,
            valid=True, table=None, hold=False, probed=True, no_program=False, probe=False):
    """A committed change. With `verdicts`, the intent carries one Acceptance
    line per verdict and a report records them, in `table` when given; a
    production file (so the delta is not narrow) unless `code` is False;
    plan Risks and intent Constraints lines; a spec whose UI flows section
    holds `spec`; and an attestation file when given. With `valid`, a real
    complete v2 attestation of the committed content, its package command
    declared on the trunk, recording `verdicts` as the statuses; `hold`
    leaves it beside the repository, uncommitted, at `HELD`; without
    `probed` it records no adversarial execution for the production file, or,
    with `no_program`, a no-program adversarial outcome; `probe` commits a
    graduated probe the package suite collects."""
    def write(repo: Path) -> None:
        store = repo / "docs" / "loom" / "change"
        intent = repo / "docs" / "loom" / "intent" / "change.md"
        if valid:
            verification_fixtures.write(repo, "docs/loom/KICKOFF-DEFAULTS.md",
                                        "- package-tests: python3 -m pytest -q — fixture (2026-12-21)\n")
            git(repo, "add", "docs/loom/KICKOFF-DEFAULTS.md")
            git(repo, "commit", "-qm", "declare the package command")
            git(repo, "branch", "-f", "main", "HEAD")
        if verdicts is not None:
            intent.write_text(intent.read_text(encoding="utf-8") + "\n## Acceptance\n" + "".join(
                f"{n}. Line {n} works.\n" for n in range(1, len(verdicts) + 1)), encoding="utf-8")
        if constraints:
            intent.write_text(intent.read_text(encoding="utf-8")
                              + f"\n## Constraints\n{constraints}\n", encoding="utf-8")
        if code:
            (repo / "tool.py").write_text("print('tool')\n", encoding="utf-8")
        if probe:
            verification_fixtures.write(repo, PROBE, "# concern: the tool stops printing\n"
                                        "def test_tool() -> None:\n    assert True\n")
        if risks:
            (store / "plan.md").write_text(f"# Plan\n\n## Risks\n{risks}\n", encoding="utf-8")
        if spec is not None:
            (store / "spec.md").write_text(f"# Spec\n\n## UI flows\n{spec}\n", encoding="utf-8")
        head = "abc1234"
        if attestation is None and valid:
            head = verification_fixtures.commit(repo, "reviewed work")
        if verdicts is not None:
            (store / "acceptance-test-report.md").write_text(report(verdicts, head, table),
                                                             encoding="utf-8")
        if attestation is not None:
            (store / "attestation.json").write_text(attestation, encoding="utf-8")
        elif valid:
            payload = verification_fixtures.attestation(repo)
            [package, adversarial] = payload["executions"]
            payload["executions"] = [package]  # a narrow delta runs no program
            if code and probed:
                command = "python3 tool.py"
                payload["executions"].append(dict(
                    adversarial, command=command, artifact="tool.py",
                    command_digest=hashlib.sha256(command.encode()).hexdigest()))
            if no_program:
                payload["executions"].append(
                    {"kind": "adversarial", "no_program": "nothing worth committing"})
            payload.update(
                schema="loom-attestation/v2", selection=None, intent_confirmed_sha=None,
                tested_commit=head, reviewed_commit=head,
                acceptance_status=[{"acceptance": n, "status": v.replace(" ", "_")}
                                   for n, v in enumerate(verdicts or (), start=1)],
                content_digest=digest.functional_content_digest(
                    repo, head, "change", load_manifest()))
            held = repo.parent / HELD if hold else store / "attestation.json"
            held.write_text(json.dumps(payload), encoding="utf-8")
            if hold:  # the candidate commit still needs a change of its own
                verification_fixtures.write(repo, "docs/loom/change/evidence/notes.md", "held\n")
    return write


HELD = "held-attestation.json"
PROBE = "tests/test_probe.py"


def close_out(tmp_path: Path, monkeypatch, **change):
    monkeypatch.setattr(verification_fixtures, "CHANGE", "change")
    return invoke(tmp_path, monkeypatch, "--accepted-by", "kouko", "--close-out",
                  prepare=prepare(**change))


def merged(rc, out, err, calls, name="") -> None:
    assert rc == 0, (name, err)
    assert len(calls.merge_calls()) == 1, name
    assert "Merged PR #7 as a1b2c3d\n" in out and "merged anyway" not in out, name


def refused_before_merge(rc, out, err, calls, reason, name="") -> None:
    assert rc == 1, (name, out)
    assert err.startswith("BLOCK land.merge: close-out refused: " + reason), (name, err)
    assert lookup_only(calls) and "Merged PR" not in out, name


# A2 negative: land_close_out_refuses_unpassed_row_or_stale_attestation
def test_land_close_out_refuses_unpassed_row_or_stale_attestation(
    tmp_path: Path, monkeypatch
) -> None:
    for name, change, reason in (
        ("absent-attestation", {"verdicts": ("works",), "valid": False}, "verification absent"),
        ("stale-attestation", {"verdicts": ("works",), "valid": False,
                               "attestation": '{"change_id": "change"}'},
         "verification stale ("),
    ):
        refused_before_merge(*close_out(tmp_path / name, monkeypatch, **change)[:4], reason, name)
        monkeypatch.undo()


# A6 positive: land_close_out_merges_when_recorded_statuses_all_work
def test_land_close_out_merges_when_recorded_statuses_all_work(
    tmp_path: Path, monkeypatch
) -> None:
    for name, change in (
        ("all-works", {"verdicts": ("works", "works")}),
        ("spec-without-ui-flow", {"verdicts": ("works",), "spec": "N/A — no interface"}),
    ):
        merged(*close_out(tmp_path / name, monkeypatch, **change)[:4], name)
        monkeypatch.undo()


# A6 negative: land_close_out_refuses_recorded_non_works_status
def test_land_close_out_refuses_recorded_non_works_status(tmp_path: Path, monkeypatch) -> None:
    for name, verdicts, reason in (
        ("partly", ("works", "partly"), "Acceptance 2 is recorded partly, not works"),
        ("not-verified", ("not verified", "works"), "Acceptance 1 is recorded not_verified"),
        ("nothing-recorded", (), "the attestation records no Acceptance status"),
    ):
        refused_before_merge(*close_out(tmp_path / name, monkeypatch, verdicts=verdicts)[:4],
                             reason, name)
        monkeypatch.undo()
    # An added column puts `fails` under Verdict one cell later than the
    # template; an attestation recording `works` from the shifted cell is stale.
    shifted = ("| # | What you asked for | Previous verdict | Verdict | What happened | Re-run |\n"
               "|---|---|---|---|---|---|\n"
               "| 1 | Line 1 | works | works | ok | — |\n| 2 | Line 2 | works | fails | x | — |\n")
    refused_before_merge(*close_out(tmp_path / "added-column", monkeypatch,
                                    verdicts=("works", "works"), table=shifted)[:4],
                         "verification stale (", "added-column")


# A6 boundary: land_close_out_refuses_spec_with_ui_flow
def test_land_close_out_refuses_spec_with_ui_flow(tmp_path: Path, monkeypatch) -> None:
    flow = "- runs `tool` in a terminal → prints the greeting and exits 0"
    for name, verdicts, reason in (
        ("all-works", ("works",), "the spec defines a UI flow"),
        # A recorded failure is named before the flow the maintainer must accept.
        ("line-2-fails", ("works", "fails"), "Acceptance 2 is recorded fails, not works"),
    ):
        refused_before_merge(*close_out(tmp_path / name, monkeypatch, verdicts=verdicts,
                                        spec=flow)[:4], reason, name)
        monkeypatch.undo()


def before_verification(monkeypatch, step) -> None:
    """Run `step` after land has selected its candidate commit, before verifying it."""
    real = land.verification_status

    def status(*args, **kwargs):
        step()
        return real(*args, **kwargs)
    monkeypatch.setattr(land, "verification_status", status)


# A2 negative: land_close_out_refuses_head_moved_after_candidate
def test_land_close_out_refuses_head_moved_after_candidate(tmp_path: Path, monkeypatch) -> None:
    def attest() -> None:  # the attestation lands only after the candidate commit
        repo = Path.cwd()
        (repo / "docs/loom/change/attestation.json").write_text(
            (repo.parent / HELD).read_text(encoding="utf-8"), encoding="utf-8")
        verification_fixtures.commit(repo, "attest later")

    monkeypatch.setattr(verification_fixtures, "CHANGE", "change")
    before_verification(monkeypatch, attest)
    refused_before_merge(*invoke(tmp_path / "attested-later", monkeypatch, "--accepted-by",
                                 "kouko", "--close-out", prepare=prepare(code=False, hold=True))[:4],
                         "verification absent", "attested-later")
    monkeypatch.undo()

    def evidence() -> None:  # verified content, then a commit the merge would not carry
        verification_fixtures.write(Path.cwd(), "docs/loom/change/evidence/late.md", "late\n")
        verification_fixtures.commit(Path.cwd(), "late evidence")

    before_verification(monkeypatch, evidence)
    rc, out, err, calls, _ = close_out(tmp_path / "moved", monkeypatch, code=False)
    assert rc == 1 and no_merge(calls), out
    assert "HEAD or branch changed" in err, err
    monkeypatch.undo()

    # Branch only: the same commit on another branch is still a move.
    before_verification(monkeypatch, lambda: git(Path.cwd(), "switch", "-qc", "other"))
    rc, out, err, calls, _ = close_out(tmp_path / "branch-moved", monkeypatch, code=False)
    assert rc == 1 and no_merge(calls), out
    assert "HEAD or branch changed" in err, err


# A7 negative: land_close_out_verification_ignores_checkout_on_unrelated_history
def test_land_close_out_verification_ignores_checkout_on_unrelated_history(
    tmp_path: Path, monkeypatch
) -> None:
    """The checkout sits on history unrelated to the trunk while land verifies
    and returns before the movement guard: the attestation, which records no
    adversarial execution for a production change, still reads stale."""
    real = land.verification_status

    def status(repo: Path, *args, **kwargs):
        git(repo, "switch", "-q", "--orphan", "unrelated")
        verification_fixtures.write(repo, "elsewhere.txt", "unrelated\n")
        git(repo, "add", "elsewhere.txt")
        git(repo, "commit", "-qm", "unrelated history")
        try:
            return real(repo, *args, **kwargs)
        finally:
            git(repo, "switch", "-q", "feature")
    monkeypatch.setattr(land, "verification_status", status)
    refused_before_merge(*close_out(tmp_path, monkeypatch, verdicts=("works",),
                                    probed=False)[:4],
                         "verification stale (")


UNCOUNTABLE = "probe programs cannot be counted from committed data"


def refused_as_recorded_result(result, detail: str, name="") -> None:
    """Refused before the merge in the recorded-result class: re-running
    closing-review cannot change a count committed data cannot decide."""
    rc, out, err, calls = result[:4]
    refused_before_merge(rc, out, err, calls, f"{UNCOUNTABLE} ({detail})", name)
    assert not err.startswith("BLOCK land.merge: close-out refused: verification"), err
    assert f"; next: {RECORDED_RESULT_NEXT}" in err and "closing-review" not in err, err


RECORDED_RESULT_NEXT = ("Stop the close-out before the merge, report this blocker and ask "
                        "the maintainer the acceptance question about it; never merge "
                        "outside land.")


# A2 negative: land_close_out_next_hint_follows_the_refusal_class
def test_land_close_out_next_hint_follows_the_refusal_class(tmp_path: Path, monkeypatch) -> None:
    """A verification refusal sends the close-out back to closing-review; a
    recorded result names the stop and the acceptance question instead."""
    _rc, _out, err, _calls, _ = close_out(tmp_path / "absent", monkeypatch,
                                          verdicts=("works",), valid=False)
    assert "; next: Obtain missing or stale verification through closing-review" in err, err
    monkeypatch.undo()
    refused_as_recorded_result(close_out(tmp_path / "uncountable", monkeypatch,
                                         verdicts=("works",), probed=False, no_program=True,
                                         probe=True), PROBE)
    monkeypatch.undo()
    _rc, _out, err, _calls, _ = close_out(tmp_path / "partly", monkeypatch,
                                          verdicts=("works", "partly"))
    assert f"; next: {RECORDED_RESULT_NEXT}" in err, err


# A7 negative: land_close_out_counts_probes_by_the_candidate_suite
def test_land_close_out_counts_probes_by_the_candidate_suite(tmp_path: Path, monkeypatch) -> None:
    """The candidate commits a graduated probe and a no-program outcome.
    Whether a suite collects it needs the suite run, which land never does, so
    an uncommitted pytest.ini hiding it changes nothing: land refuses."""
    def hide_probe() -> None:  # the checkout's suite collects a local test instead
        verification_fixtures.write(Path.cwd(), "pytest.ini",
                                    f"[pytest]\naddopts = --ignore={PROBE}\n")
        verification_fixtures.write(Path.cwd(), "tests/test_local.py",
                                    "def test_local() -> None:\n    assert True\n")
    before_verification(monkeypatch, hide_probe)
    refused_as_recorded_result(close_out(tmp_path, monkeypatch, verdicts=("works",),
                                         probed=False, no_program=True, probe=True), PROBE)


# A7 negative: land_close_out_never_collects_the_suite
def test_land_close_out_never_collects_the_suite(tmp_path: Path, monkeypatch) -> None:
    """PYTEST_ADDOPTS that would hide the committed probe from any collection
    leaves the refusal unchanged, because land decides from committed data."""
    def write(repo: Path) -> None:
        verification_fixtures.write(repo, "tests/test_local.py",
                                    "def test_local() -> None:\n    assert True\n")
        prepare(verdicts=("works",), probed=False, no_program=True, probe=True)(repo)
    monkeypatch.setenv("PYTEST_ADDOPTS", f"--ignore={PROBE}")
    monkeypatch.setattr(verification_fixtures, "CHANGE", "change")
    refused_as_recorded_result(
        invoke(tmp_path, monkeypatch, "--accepted-by", "kouko", "--close-out", prepare=write),
        PROBE)


# A7 negative: land_close_out_forks_from_the_pr_base_only
def test_land_close_out_forks_from_the_pr_base_only(tmp_path: Path, monkeypatch) -> None:
    """A stale origin/HEAD names a ref that already holds the production
    commit, so the delta from it would look narrow; land forks from
    origin/main, the PR base, where the production commit is in the delta and
    the attestation, which records no adversarial run, is stale."""
    def write(repo: Path) -> None:
        prepare(code=False)(repo)
        # The production commit sits below the reviewed work; rebuild the
        # branch so it is first, and point the stale remote ref at it.
        attestation = repo / "docs/loom/change/attestation.json"
        payload = json.loads(attestation.read_text())
        attestation.unlink()
        reviewed = git(repo, "rev-parse", "HEAD")
        git(repo, "reset", "-q", "--hard", "main")
        verification_fixtures.write(repo, "tool.py", "print('tool')\n")
        production = verification_fixtures.commit(repo, "production")
        git(repo, "update-ref", "refs/remotes/origin/develop", production)
        git(repo, "symbolic-ref", "refs/remotes/origin/HEAD", "refs/remotes/origin/develop")
        git(repo, "cherry-pick", "--allow-empty", reviewed)
        # The attestation names the content it reviewed, now with tool.py.
        head = git(repo, "rev-parse", "HEAD")
        payload.update(tested_commit=head, reviewed_commit=head,
                       content_digest=digest.functional_content_digest(
                           repo, head, "change", load_manifest()))
        attestation.write_text(json.dumps(payload))

    monkeypatch.setattr(verification_fixtures, "CHANGE", "change")
    refused_before_merge(*invoke(tmp_path, monkeypatch, "--accepted-by", "kouko",
                                 "--close-out", prepare=write)[:4], "verification stale (")


# A7 negative: land_refuses_without_the_fetched_pr_base
def test_land_refuses_without_the_fetched_pr_base(tmp_path: Path, monkeypatch) -> None:
    """Without origin/<PR base>, or with a committed delta from it that
    cannot be read, land refuses at the top, naming the fetch."""
    real = land._candidate_fork

    def missing(repo: Path, *args):
        git(repo, "update-ref", "-d", "refs/remotes/origin/main")
        return real(repo, *args)

    def unreadable(*args):
        monkeypatch.setattr(land, "committed_branch_delta", lambda *a, **k: None)
        return real(*args)
    for name, fork in (("missing", missing), ("unreadable", unreadable)):
        for mode in ((), ("--close-out",)):
            monkeypatch.setattr(land, "_candidate_fork", fork)
            rc, out, err, calls, _ = invoke(tmp_path / name / str(len(mode)), monkeypatch,
                                            "--accepted-by", "kouko", *mode)
            assert rc == 1 and "fetch origin/main first" in err, (name, mode, err)
            assert lookup_only(calls) and "Merged PR" not in out, (name, mode, calls.calls)
            monkeypatch.undo()


# A6 positive: land_close_out_merges_with_recorded_skip_and_no_report
def test_land_close_out_merges_with_recorded_skip_and_no_report(
    tmp_path: Path, monkeypatch
) -> None:
    skip = "skipped-by-instruction: acceptance-test 2026-12-21"
    for name, change in (("plan-risks", {"risks": skip}), ("intent-constraints", {"constraints": skip})):
        merged(*close_out(tmp_path / name, monkeypatch, **change)[:4], name)
        monkeypatch.undo()


# A6 negative: land_close_out_refuses_report_absent_without_skip
def test_land_close_out_refuses_report_absent_without_skip(tmp_path: Path, monkeypatch) -> None:
    # Also what finalize writes when every line was settled mechanically:
    # nothing recorded tells that omission from a missing report.
    refused_before_merge(*close_out(tmp_path, monkeypatch)[:4],
                         "no acceptance report and no recorded skip")


# A6 boundary: land_close_out_merges_narrow_change_auto_skip
def test_land_close_out_merges_narrow_change_auto_skip(tmp_path: Path, monkeypatch) -> None:
    merged(*close_out(tmp_path, monkeypatch, code=False)[:4])
