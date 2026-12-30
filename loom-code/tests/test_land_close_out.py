# concern: A close-out could merge a change whose verification or acceptance never passed, because only prose stood in the way.
"""`land --accepted-by <name> --close-out` refuses unless verification is
valid and every recorded Acceptance status is `works`; ordinary land ignores
all of it. Reuses the land merge fixtures: a real repository, with every git
and gh network call going through the recorded fake."""
from __future__ import annotations

import hashlib
import json
from io import StringIO
from pathlib import Path

import pytest

import test_verification_status as verified
from loom_checker import digest
from loom_checker.command_handlers import land
from loom_checker.helpers import load_manifest
from test_land_merge import REMINDER, git, invoke

SKIP = "skipped-by-instruction: acceptance-test 2026-12-21"
STORE = "docs/loom/change"
REVIEW_NEXT = "; next: Obtain missing or stale verification through loom-code:closing-review"
REPORT_NEXT = "; next: Run loom-code:closing-review with acceptance testing for the missing report"
ASK_NEXT = "; next: Stop before the merge and ask the maintainer the acceptance question"


def change(*, verdicts=None, code=True, attest=True, risks="", constraints="", spec="",
           flows=()):
    """Prepare a change with a real, valid attestation of its content.

    `verdicts` gives one Acceptance line and report row each, None no report;
    `flows` gives the verdicts of UI-1, UI-2 and so on;
    `code` adds a production file, so the delta is not narrow."""
    def prepare(repo: Path) -> None:
        verified.write(repo, "docs/loom/KICKOFF-DEFAULTS.md",
                       "- package-tests: python3 -m pytest -q — fixture (2026-12-21)\n")
        git(repo, "add", "docs/loom/KICKOFF-DEFAULTS.md")
        git(repo, "commit", "-qm", "declare the package command")
        git(repo, "branch", "-f", "main", "HEAD")
        intent = repo / "docs/loom/intent/change.md"
        lines = "".join(f"{n}. Line {n} works.\n" for n in range(1, len(verdicts or ()) + 1))
        intent.write_text(intent.read_text(encoding="utf-8")
                          + f"\n## Acceptance\n{lines}\n## Constraints\n{constraints}\n",
                          encoding="utf-8")
        verified.write(repo, f"{STORE}/plan.md", f"# Plan\n\n## Risks\n{risks}\n")
        if spec:
            verified.write(repo, f"{STORE}/spec.md", f"# Spec\n\n## UI flows\n{spec}\n")
        if code:
            verified.write(repo, "tool.py", "print('tool')\n")
        head = verified.commit(repo, "reviewed work")
        results = [*enumerate(verdicts or (), start=1),
                   *((f"UI-{n}", v) for n, v in enumerate(flows, start=1))]
        if verdicts is not None:
            rows = "".join(f"| {n} | Line {n} | {v} | Seen. | — |\n"
                           for n, v in results)
            verified.write(repo, f"{STORE}/acceptance-test-report.md",
                           "# Change — what I tried and what happened\n\n"
                           f"Tried on 2026-12-21, in a clean copy of the project at {head}.\n\n"
                           "## What you asked for, one line at a time\n\n"
                           "| # | What you asked for | Verdict | What happened | Re-run |\n"
                           f"|---|---|---|---|---|\n{rows}")
        if not attest:
            verified.write(repo, f"{STORE}/evidence/notes.md", "unverified\n")
            return
        payload = verified.attestation(repo, skip=[])
        [package, adversarial] = payload["executions"]
        command = "python3 tool.py"
        adversarial.update(command=command, artifact="tool.py",
                           command_digest=hashlib.sha256(command.encode()).hexdigest())
        payload.update(
            change_id="change", selection=None, tested_commit=head,
            executions=[package, adversarial] if code else [package],
            acceptance_status=[{"acceptance": n, "status": v.replace(" ", "_")}
                               for n, v in results],
            content_digest=digest.functional_content_digest(repo, head, "change", load_manifest()))
        verified.write(repo, f"{STORE}/attestation.json", json.dumps(payload))
    return prepare


LISTED = "- UI-1 — run `tool` → prints a greeting\n- **UI-2** press q → leaves"


def stale(repo: Path) -> None:
    change(verdicts=("works",))(repo)
    verified.write(repo, "tool.py", "print('changed after review')\n")


def crlf_blob(repo: Path) -> None:
    """The committed intent holds CRLF; with autocrlf, git still calls the checkout clean."""
    change(verdicts=("works",), constraints="Keep it.\r")(repo)
    git(repo, "config", "core.autocrlf", "true")
    assert git(repo, "status", "--porcelain", "docs/loom/intent/change.md") == ""


def close_out(tmp_path: Path, monkeypatch, prepare):
    return invoke(tmp_path, monkeypatch, "--accepted-by", "kouko", "--close-out",
                  prepare=prepare)[:4]


# A6 positive: land_close_out_merges_when_recorded_statuses_all_work
@pytest.mark.parametrize("prepare", [
    pytest.param(change(verdicts=("works", "works")), id="all-work"),
    pytest.param(change(verdicts=("works",), spec="N/A — no interface\n\n## Notes\n- q → quits"),
                 id="no-ui-flow"),
    pytest.param(change(risks=SKIP), id="skip-in-plan"),
    pytest.param(change(constraints=SKIP), id="skip-in-intent"),
    pytest.param(change(code=False), id="narrow-change"),
    pytest.param(crlf_blob, id="crlf-intent-with-autocrlf"),
    # A7 positive: close_out_merges_when_every_flow_works
    *[pytest.param(change(verdicts=("works",), spec=spec, flows=("works", "works")),
                   id=f"flows-{name}")
      for name, spec in (
          ("list", f"### Surface: a terminal\n{LISTED}\n  - q again → no effect"),
          ("table-and-diagram", f"{LISTED}\n\n  | case | sees |\n  |---|---|\n  | back | UI-1 |\n\n"
                                "\t```mermaid\n\tflowchart TD\n\t  list --> shell\n\t```"))],
])
def test_land_close_out_merges_when_recorded_facts_pass(
    tmp_path: Path, monkeypatch, prepare
) -> None:
    rc, out, err, calls = close_out(tmp_path, monkeypatch, prepare)
    assert rc == 0, err
    assert len(calls.merge_calls()) == 1
    assert "Merged PR #7 as a1b2c3d\n" in out and "merged anyway" not in out


# A6 negative: land_close_out_refuses_each_recorded_blocker
# A6 boundary: land_close_out_refuses_report_without_recorded_status
@pytest.mark.parametrize("prepare, reason, hint", [
    pytest.param(change(verdicts=("works",), attest=False), "verification absent",
                 REVIEW_NEXT, id="absent"),
    pytest.param(stale, "verification stale (", REVIEW_NEXT, id="stale"),
    pytest.param(change(verdicts=("works", "not verified")),
                 "Acceptance 2 is recorded not_verified, not works", ASK_NEXT, id="not-works"),
    pytest.param(change(verdicts=()), "the attestation records no Acceptance status",
                 ASK_NEXT, id="nothing-recorded"),
    pytest.param(change(verdicts=("works",), spec="- run `tool` in a terminal → prints a greeting"),
                 "the spec defines a UI flow", ASK_NEXT, id="ui-flow"),
    *[pytest.param(change(verdicts=("works",), spec=f"N/A\n{flow}"),
                   "the spec defines a UI flow", ASK_NEXT, id=f"ui-flow-under-na-{name}")
      for name, flow in (("arrow", "- run `tool` in a terminal → prints a greeting"),
                         ("prose", "The user runs `tool` and sees a greeting."))],
    pytest.param(change(verdicts=("works",), spec="The user runs `tool` and sees a greeting."),
                 "the spec defines a UI flow", ASK_NEXT, id="ui-flow-prose"),
    # A7 negative: close_out_names_the_failed_or_unnumbered_flow
    pytest.param(change(verdicts=("works",), spec=LISTED, flows=("works", "fails")),
                 "Acceptance UI-2 is recorded fails, not works", ASK_NEXT, id="flow-failed"),
    *[pytest.param(change(verdicts=("works",), spec=f"{LISTED}\n{rest}", flows=("works", "works")),
                   f"the spec defines a UI flow with no `UI-<n>` id of its own: {named!r}",
                   ASK_NEXT, id=f"flow-unnumbered-{name}")
      for name, rest, named in (
          ("item", "- press b → back to UI-1", "- press b → back to UI-1"),
          ("row", "\n| case | sees |\n|-|-|\n| back | UI-1 |", "| case | sees |"),
          ("heading", "\n### Press b → goes back", "### Press b → goes back"),
          ("repeated-id", "- UI-1 — press b → goes back", "- UI-1 — press b → goes back"),
          ("prose-returning", "\nPress d → deletes, back to UI-1", "Press d → deletes, back to UI-1"),
          ("prose-double-arrow", "\nPress d ⇒ deletes", "Press d ⇒ deletes"),
          ("indented-block", "\nDeleting:\n\n    press d → deletes", "press d → deletes"),
          ("other-id-caption", "\nUnlike UI-1, deleting:\n```\nlist --> trash\n```", "list --> trash"),
          ("indented-after-rule", "\n---\n\n    press d → deletes", "press d → deletes"))],
    # A fence opened on a list item's own line closes there and hides no later section.
    pytest.param(change(verdicts=("works",), spec="\n## Current state\n- ```sh\n  tool\n  ```\n\n"
                                                  "## UI flows\n- press d → deletes"),
                 "the spec defines a UI flow", ASK_NEXT, id="ui-flow-after-item-fence"),
    # A quoted `## ` line inside a fence does not end the section, so UI-3 owes a row.
    pytest.param(change(verdicts=("works",), flows=("works", "works"),
                        spec=f"{LISTED}\n\n```markdown\n## Notes\n```\n\n- UI-3 — press d → deletes"),
                 "verification stale (", REVIEW_NEXT, id="flow-after-quoted-heading"),
    # A8 positive: close_out_still_refuses_each_recorded_blocker
    pytest.param(change(verdicts=("works",), spec=LISTED, flows=("works",)),
                 "verification stale (", REVIEW_NEXT, id="flow-unrecorded"),
    pytest.param(change(risks=SKIP, spec=LISTED),
                 "the spec defines a UI flow with no recorded status: UI-1, UI-2", ASK_NEXT,
                 id="flow-skipped-report"),
    pytest.param(change(risks=f"```\n{SKIP}\n```"), "no acceptance test report and no recorded skip",
                 REPORT_NEXT, id="quoted-skip"),
    pytest.param(change(), "no acceptance test report and no recorded skip", REPORT_NEXT,
                 id="no-report"),
])
def test_land_close_out_refuses_each_recorded_blocker(
    tmp_path: Path, monkeypatch, prepare, reason, hint
) -> None:
    rc, out, err, calls = close_out(tmp_path, monkeypatch, prepare)
    assert rc == 1, out
    assert err.startswith(f"BLOCK land.merge: close-out refused: {reason}"), err
    assert hint in err, err
    assert calls.calls == []


# A6 positive: wrapped_na_reason_is_not_called_a_flow
def test_wrapped_na_reason_is_not_called_a_flow(tmp_path: Path, monkeypatch) -> None:
    prepare = change(verdicts=("works",), spec="N/A — the change edits prose, so there is\nno interface")
    rc, _out, err, calls = close_out(tmp_path, monkeypatch, prepare)
    assert rc == 1 and calls.calls == []
    assert ("close-out refused: the spec defines a UI flow or its UI flows section is more than "
            "one `N/A` line") in err, err
    assert "naming everything still open" in err, err


def test_land_close_out_reads_the_committed_skip_only(tmp_path: Path, monkeypatch) -> None:
    real = land.verification_status

    def edit_after_verifying(repo: Path, *args, **kwargs):
        status = real(repo, *args, **kwargs)
        verified.write(repo, f"{STORE}/plan.md", f"# Plan\n\n## Risks\n{SKIP}\n")
        return status
    monkeypatch.setattr(land, "verification_status", edit_after_verifying)
    rc, _out, err, calls = close_out(tmp_path, monkeypatch, change())
    assert rc == 1 and "no recorded skip" in err, err
    assert calls.calls == []


def test_close_out_uncommitted_withdrawal_refuses(tmp_path: Path, monkeypatch) -> None:
    """Merge consent withdrawn in the worktree but not yet committed stops the merge."""
    def consent(repo: Path) -> None:
        intent = repo / "docs/loom/intent/change.md"
        text = intent.read_text(encoding="utf-8")
        intent.write_text(text.replace(
            "originator:", "publication: automatic, then merge — authorized 2026-12-30 by "
            "maintainer\noriginator:", 1), encoding="utf-8")
        change(verdicts=("works",))(repo)
    real = land.verification_status

    def withdraw(repo: Path, *args, **kwargs):
        intent = repo / "docs/loom/intent/change.md"
        text = intent.read_text(encoding="utf-8")
        assert text.count("automatic, then merge") == 1
        intent.write_text(text.replace("automatic, then merge", "automatic"), encoding="utf-8")
        return real(repo, *args, **kwargs)
    monkeypatch.setattr(land, "verification_status", withdraw)
    rc, out, err, calls = close_out(tmp_path, monkeypatch, consent)
    assert rc == 1, out
    assert "close-out refused: " in err and calls.merge_calls() == [], err


@pytest.mark.parametrize("old, new", [
    pytest.param("originator:", "publication: automatic, then merge — authorized 2026-12-30 by "
                 "maintainer\noriginator:", id="consent"),
    pytest.param("1. Line 1 works.", "1. Line 1 works offline too.", id="requirement"),
    pytest.param(None, None, id="missing-file"),
])
def test_close_out_says_uncommitted_consent_must_be_committed(
    tmp_path: Path, monkeypatch, old, new
) -> None:
    """Any uncommitted intent edit stops the merge, not only its `publication:` line."""
    real = land.verification_status

    def edit_intent(repo: Path, *args, **kwargs):
        intent = repo / "docs/loom/intent/change.md"
        text = intent.read_text(encoding="utf-8")
        if old is None:
            intent.unlink()
        else:
            assert text.count(old) == 1
            intent.write_text(text.replace(old, new), encoding="utf-8")
        return real(repo, *args, **kwargs)
    monkeypatch.setattr(land, "verification_status", edit_intent)
    rc, _out, err, calls = close_out(tmp_path, monkeypatch, change(verdicts=("works",)))
    assert rc == 1 and calls.merge_calls() == []
    assert "differs from HEAD's and must be committed first" in err and "revoked" not in err, err


# A5 positive: ordinary_land_ignores_unpassed_verification
# A5 negative: ordinary_land_keeps_its_call_sequence
def test_ordinary_land_ignores_every_close_out_blocker(tmp_path: Path, monkeypatch) -> None:
    prepare = change(verdicts=("fails",), attest=False, spec="- run `tool` in a terminal → greets")
    rc, out, err, calls, _ = invoke(tmp_path, monkeypatch, "--accepted-by", "kouko",
                                    prepare=prepare)
    assert rc == 0, err
    assert REMINDER in out
    before_merge = calls.calls[:calls.calls.index(calls.merge_calls()[0])]
    assert [" ".join(call[1:3]) for call in before_merge] == [
        "repo view", "api --hostname", "pr view", "pr checks", "pr view", "pr view"]


def test_close_out_flag_usage() -> None:
    for args, message in (
        (["--sweep", "--close-out"], "--close-out applies only to --accepted-by"),
        (["--accepted-by", "kouko", "--close-out", "--close-out"],
         "--close-out may appear only once"),
    ):
        err = StringIO()
        assert land.cmd_land(args, StringIO(), err) == 2, args
        assert err.getvalue() == f"land: {message}\n", args
