# concern: A close-out could merge a change whose verification never passed, because only prose stood between the request and the merge.
"""`land --accepted-by <name> --close-out`: the merge a close-out request
runs refuses, before any remote call, unless the verification status of the
committed content is `valid` and every Acceptance status the attestation
recorded is `works`. It refuses when the spec defines a UI flow, which no
recorded status covers. Without a report, only a committed instruction to
skip the acceptance test, or a delta narrow enough that the review policy
skips it, lets the merge go on. Land never reads the report's Markdown.

Reuses the land merge fixtures: the repository is real, every git and gh
network call goes through the recorded fake.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import test_verification_status as verification_fixtures
from loom_checker import digest
from loom_checker.helpers import load_manifest
from test_land_merge import git, invoke, no_merge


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


def prepare(*, verdicts=None, code=True, risks="", spec=None, attestation=None, valid=True,
            table=None):
    """A committed change. With `verdicts`, the intent carries one Acceptance
    line per verdict and a report records them, in `table` when given; a
    production file (so the delta is not narrow) unless `code` is False;
    plan Risks lines; a spec whose UI flows section holds `spec`; and an
    attestation file when given. With `valid`, a real complete v2
    attestation of the committed content, its package command declared on
    the trunk, recording `verdicts` as the statuses."""
    def write(repo: Path) -> None:
        store = repo / "docs" / "loom" / "change"
        if valid:
            verification_fixtures.write(repo, "docs/loom/KICKOFF-DEFAULTS.md",
                                        "- package-tests: python3 -m pytest -q — fixture (2026-12-21)\n")
            git(repo, "add", "docs/loom/KICKOFF-DEFAULTS.md")
            git(repo, "commit", "-qm", "declare the package command")
            git(repo, "branch", "-f", "main", "HEAD")
        if verdicts is not None:
            intent = repo / "docs" / "loom" / "intent" / "change.md"
            intent.write_text(intent.read_text(encoding="utf-8") + "\n## Acceptance\n" + "".join(
                f"{n}. Line {n} works.\n" for n in range(1, len(verdicts) + 1)), encoding="utf-8")
        if code:
            (repo / "tool.py").write_text("print('tool')\n", encoding="utf-8")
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
            if code:
                command = "python3 tool.py"
                payload["executions"].append(dict(
                    adversarial, command=command, artifact="tool.py",
                    command_digest=hashlib.sha256(command.encode()).hexdigest()))
            payload.update(
                schema="loom-attestation/v2", selection=None, intent_confirmed_sha=None,
                tested_commit=head, reviewed_commit=head,
                acceptance_status=[{"acceptance": n, "status": v.replace(" ", "_")}
                                   for n, v in enumerate(verdicts or (), start=1)],
                content_digest=digest.functional_content_digest(
                    repo, head, "change", load_manifest()))
            (store / "attestation.json").write_text(json.dumps(payload), encoding="utf-8")
    return write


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
    assert calls.calls == [] and no_merge(calls) and "Merged PR" not in out, name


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
    refused_before_merge(*close_out(tmp_path, monkeypatch, verdicts=("works",), spec=flow)[:4],
                         "the spec defines a UI flow")


# A6 positive: land_close_out_merges_with_recorded_skip_and_no_report
def test_land_close_out_merges_with_recorded_skip_and_no_report(
    tmp_path: Path, monkeypatch
) -> None:
    merged(*close_out(tmp_path, monkeypatch,
                      risks="skipped-by-instruction: acceptance-test 2026-12-21")[:4])


# A6 negative: land_close_out_refuses_report_absent_without_skip
def test_land_close_out_refuses_report_absent_without_skip(tmp_path: Path, monkeypatch) -> None:
    # Also what finalize writes when every line was settled mechanically:
    # nothing recorded tells that omission from a missing report.
    refused_before_merge(*close_out(tmp_path, monkeypatch)[:4],
                         "no acceptance report and no recorded skip")


# A6 boundary: land_close_out_merges_narrow_change_auto_skip
def test_land_close_out_merges_narrow_change_auto_skip(tmp_path: Path, monkeypatch) -> None:
    merged(*close_out(tmp_path, monkeypatch, code=False)[:4])
