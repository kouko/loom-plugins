"""finalize-review accepts a reviewer verdict only in the reviewer's own format.

Every input here is written out in full and handed straight to the command:
the shared `finalize` test helper completes bare rows, which would hide the
refusals under test.
"""
# concern: Made-up reviewer names with PASS must not produce an attestation.
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

import pytest
import yaml

from loom_checker.reviewers import outside_composition_problems
from test_selection_finalize import CHANGE
from test_selection_finalize import CHECKER
from test_review_model import CLAUDE, GATEWAY, SESSION, VIA_CUSTOM, _log, _text
from test_selection_finalize import CODE_SCORES
from test_selection_finalize import commit_all
from test_selection_finalize import git
from test_selection_finalize import make_narrow_repo
from test_selection_finalize import make_reported_repo
from test_selection_finalize import no_host_session  # noqa: F401
from test_selection_finalize import review_input
from test_selection_finalize import unlogged
from test_selection_finalize import validate
from test_selection_finalize import written

DOCS_SCORES = dict.fromkeys(
    ("omission", "ambiguity", "inconsistency", "incorrect-fact",
     "missing-population", "deletion-first"), "PASS")
RETRY = "original output or a real review"
FINALIZATION = CHECKER.parents[1] / "skills/closing-review/references/finalization.md"


REASON = "Left for later: the guide is a stub until the release."
ANN = unlogged({"reviewer": "ann", "vendor": "openai", "model": "m"})
CJK_REASON = "指南還是草稿，等到發行時再修。"


def run(repo: Path, tmp_path: Path, verdicts: list, *flags: str,
        **extra) -> subprocess.CompletedProcess:
    path = review_input(tmp_path, verdicts, [])
    path.write_bytes(json.dumps({**json.loads(path.read_bytes()), **extra}).encode())
    return subprocess.run(
        [sys.executable, str(CHECKER), "finalize-review", CHANGE, "--input", str(path), *flags],
        capture_output=True, text=True, cwd=str(repo),
    )


def report_reason(repo: Path) -> None:
    """Commit an acceptance report, tried at HEAD, that carries REASON and CJK_REASON
    across two lines each, below a comment opener shown as inline code."""
    report = repo / f"docs/loom/{CHANGE}/acceptance-test-report.md"
    tried = re.sub(r"at [0-9a-f]{7}\.", f"at {git(repo, 'rev-parse', 'HEAD')[:7]}.",
                   report.read_text(encoding="utf-8"))
    report.write_text(f"{ANN}\n{tried}\nA comment starts with `<!--`.\n\n"
                      f"- {REASON.replace(' stub ', ' stub' + chr(10) + '  ')}\n"
                      f"- {CJK_REASON.replace('等到', '等到' + chr(10) + '  ')}\n",
                      encoding="utf-8")
    commit_all(repo, "report the reason")


def verdict(repo: Path, name: str = "ann", **fields) -> dict:
    """A complete docs verdict on HEAD, as `agents/reviewer.md` returns it."""
    return {"reviewer": name, "vendor": "openai", "model": "m", "verdict": "PASS",
            "lens": "docs", "reviewed_sha": git(repo, "rev-parse", "main"),
            "review_target_sha": git(repo, "rev-parse", "HEAD"),
            "dimension_scores": dict(DOCS_SCORES), "findings": [], **fields}


def finding(severity: str, anchor: str = "docs/guide.md:1") -> dict:
    return {"severity": severity, "dimension": "omission", "anchor": anchor,
            "text": "issue: a missing fact", "fix": "Add the fact"}


def refused(repo: Path, result: subprocess.CompletedProcess, *reasons: str) -> None:
    assert result.returncode == 1, result.stdout
    [block] = [line for line in result.stderr.splitlines() if line.startswith("BLOCK ")]
    assert block.startswith("BLOCK finalize.verdicts: ")
    assert all(reason in block for reason in reasons), block
    assert not (repo / f"docs/loom/{CHANGE}/attestation.json").exists()


def test_made_up_reviewers_with_only_pass_are_refused(tmp_path: Path) -> None:
    repo = make_narrow_repo(tmp_path)
    refused(repo, run(repo, tmp_path, [
        {"reviewer": "a123", "vendor": "test", "verdict": "PASS"},
        {"reviewer": "b456", "vendor": "test", "verdict": "PASS"},
    ]), "reviewer 'a123'", "lens", RETRY)


@pytest.mark.parametrize("fields, reason", [
    ({"lens": " "}, "lens"),
    ({"lens": "vibes"}, "lens"),
    ({"lens": "plan", "dimension_scores": {"deletion-first": "PASS"}}, "lens"),
    ({"dimension_scores": {k: v for k, v in DOCS_SCORES.items() if k != "missing-population"}},
     "dimension scores"),
    ({"dimension_scores": dict(DOCS_SCORES, omission="N/A —  ")}, "dimension scores"),
    ({"reviewed_sha": ""}, "reviewed_sha"),
    ({"review_target_sha": "HEAD"}, "review target"),
    ({"model": None}, "model"),  # delivery later rejects an attestation without it
], ids=["blank-lens", "unknown-lens", "plan-lens", "missing-score", "blank-na-reason",
        "no-base", "symbolic-target", "no-model"])
def test_incomplete_verdict_is_refused_by_reviewer_and_kind(
    tmp_path: Path, fields: dict, reason: str,
) -> None:
    repo = make_narrow_repo(tmp_path)
    result = run(repo, tmp_path, [verdict(repo, "ann"), verdict(repo, "bob", **fields)])
    refused(repo, result, "reviewer 'bob'", reason, RETRY)
    assert "missing-population" not in result.stderr  # no list to fill in


def test_unnamed_reviewer_is_refused_by_position(tmp_path: Path) -> None:
    repo = make_narrow_repo(tmp_path)
    refused(repo, run(repo, tmp_path, [verdict(repo), verdict(repo, "", findings=None)]),
            "reviewer verdict 2", "findings", RETRY)


@pytest.mark.parametrize("lens", ["", "plan"])
def test_check_refuses_a_lens_closing_review_does_not_have(tmp_path: Path, lens: str) -> None:
    repo = make_narrow_repo(tmp_path)
    planned = {"reviewer": "ann", "vendor": "openai", "lens": "docs"}
    assert run(repo, tmp_path, [planned], "--check").returncode == 0
    refused(repo, run(repo, tmp_path, [dict(planned, lens=lens)], "--check"),
            "reviewer 'ann'", "review lens")


@pytest.mark.parametrize("overall, omission, severities, reason", [
    ("PASS", "PASS_WITH_NOTES", ["important"], "overall verdict"),
    ("PASS_WITH_NOTES", "PASS", ["important"], "dimension score"),
    ("PASS_WITH_NOTES", "NEEDS_REVISION", ["important", "important"], "overall verdict"),
    ("PASS_WITH_NOTES", "PASS_WITH_NOTES", [], None),
    ("PASS_WITH_NOTES", "PASS", ["nit"], None),
    ("PASS", "N/A — no guide\nin this repo\n", [], None),
], ids=["mild-verdict", "mild-score", "blocked", "stricter-score", "stricter-verdict",
        "wrapped-na-reason"])
def test_verdict_may_be_stricter_than_its_findings_never_milder(
    tmp_path: Path, overall: str, omission: str, severities: list[str], reason: str | None,
) -> None:
    repo = make_narrow_repo(tmp_path)
    result = run(repo, tmp_path, [verdict(
        repo, verdict=overall, dimension_scores=dict(DOCS_SCORES, omission=omission),
        findings=[finding(severity) for severity in severities])])
    if reason:
        refused(repo, result, "reviewer 'ann'", reason, RETRY)
    else:
        assert result.returncode == 0, result.stderr


@pytest.mark.parametrize("severities, unfixed, reasons", [
    (["important"], {"ann": REASON.replace(" the ", "\n the  ")}, None),
    (["important"], {}, ("reviewer 'ann'", "docs/guide.md:1", "through Build", "`unfixed`")),
    (["important"], {"ann": "Another reason."},
     ("reviewer 'ann'", "docs/guide.md:1", "through Build", "acceptance test report")),
    (["important"], {"ann": " \n"}, ("unfixed", "'ann'", "nonblank")),
    (["important"], {"ann": 1}, ("unfixed", "'ann'", "nonblank")),
    (["important"], [REASON], ("unfixed", "object")),
    (["important"], {"ann": REASON, "bob": REASON}, ("unfixed", "'bob'", "no important finding")),
    (["nit"], {"ann": REASON}, ("unfixed", "'ann'", "no important finding")),
    (["fatal"], {"ann": REASON}, ("not passing: reviewer 'ann'",)),
    (["important", "important"], {"ann": REASON}, ("not passing: reviewer 'ann'",)),
    ([["important"], ["important"]], {"ann": REASON}, ("reviewer 'ann'",)),
    (["important"], {"ann": CJK_REASON}, None),
], ids=["important-with-reason-in-report-finalizes", "important-without-reason-refused",
        "reason-absent-from-report-refused", "blank-reason", "non-string-reason",
        "not-an-object", "unknown-reviewer", "leftover-reason",
        "fatal-refused-despite-reason", "two-important-refused-despite-reason",
        "same-reviewer-two-rows-one-reason-refused", "wrapped-cjk-reason-finalizes"])
def test_lone_important_finding_needs_its_reason_in_the_report(
    tmp_path: Path, severities: list, unfixed: object, reasons: tuple[str, ...] | None,
) -> None:
    repo = make_reported_repo(tmp_path)
    report_reason(repo)
    rows = severities if isinstance(severities[0], list) else [severities]
    overall = "PASS_WITH_NOTES" if rows[0] in (["important"], ["nit"]) else "NEEDS_REVISION"
    result = run(repo, tmp_path, [verdict(
        repo, verdict=overall, dimension_scores=dict(DOCS_SCORES, omission=overall),
        findings=[finding(severity, f"docs/guide.md:{line}") for severity in row],
    ) for line, row in enumerate(rows, 1)], unfixed=unfixed)
    if reasons:
        refused(repo, result, *reasons)
    else:
        assert result.returncode == 0, result.stderr
        assert "unfixed" not in written(repo)


def test_lone_important_finding_without_a_report_is_refused_once_returned(tmp_path: Path) -> None:
    repo = make_narrow_repo(tmp_path)
    rows = [verdict(repo, verdict="PASS_WITH_NOTES", findings=[finding("important")],
                    dimension_scores=dict(DOCS_SCORES, omission="PASS_WITH_NOTES"))]
    assert run(repo, tmp_path, rows, "--check").returncode == 0
    refused(repo, run(repo, tmp_path, rows, unfixed={"ann": REASON}),
            "reviewer 'ann'", "docs/guide.md:1", "commit an acceptance test report")


@pytest.mark.parametrize("overall, omission, severities, expected", [
    ("NEEDS_REVISION", "NEEDS_REVISION", [], "has a NEEDS_REVISION dimension score without a non-nit finding"),
    ("NEEDS_REVISION", "NEEDS_REVISION", ["nit"], "has a NEEDS_REVISION dimension score without a non-nit finding"),
    ("NEEDS_REVISION", "PASS", [], "has an overall NEEDS_REVISION verdict without a non-nit finding"),
    ("NEEDS_REVISION", "PASS", ["nit"], "has an overall NEEDS_REVISION verdict without a non-nit finding"),
    ("NEEDS_REVISION", "NEEDS_REVISION", ["important"], None),
    ("NEEDS_REVISION", "NEEDS_REVISION", ["fatal"], None),
    ("PASS_WITH_NOTES", "PASS_WITH_NOTES", [], None),
], ids=["dim-empty", "dim-nit", "overall-empty", "overall-nit", "dim-important", "dim-fatal", "pwn-empty"])
def test_needs_revision_requires_non_nit_finding(
    overall: str, omission: str, severities: list[str], expected: str | None,
) -> None:
    scripts_dir = str(CHECKER.parent)
    if scripts_dir not in sys.path:
        sys.path.insert(0, scripts_dir)
    from loom_checker.reviewers import _review_content_failure

    review = {
        "lens": "docs",
        "reviewed_sha": "abc1234",
        "verdict": overall,
        "dimension_scores": dict(DOCS_SCORES, omission=omission),
        "findings": [finding(s) for s in severities],
    }
    assert _review_content_failure(review) == expected


@pytest.mark.parametrize("lines, accepted", [
    ("1-3", True), ("3-3", True), ("3-1", False), ("0-3", False), ("1-", False),
])
def test_mixed_lenses_and_line_range_anchors(tmp_path: Path, lines: str, accepted: bool) -> None:
    repo = make_narrow_repo(tmp_path)
    result = run(repo, tmp_path, [
        verdict(repo, "ann", lens="code", dimension_scores=dict(CODE_SCORES)),
        verdict(repo, "bob", findings=[finding("nit", f"docs/guide.md:{lines}")]),
    ])
    if accepted:
        assert result.returncode == 0, result.stderr
    else:
        refused(repo, result, "reviewer 'bob'", "findings", RETRY)


def test_resumed_round_with_only_unresolved_findings_is_accepted(tmp_path: Path) -> None:
    """The fix removed one of two findings; the target is the fixed HEAD."""
    repo = make_reported_repo(tmp_path)
    (repo / "docs/guide.md").write_text("# guide\n\nThe missing fact.\n", encoding="utf-8")
    commit_all(repo, "fix round")
    report_reason(repo)
    result = run(repo, tmp_path, [verdict(
        repo, verdict="PASS_WITH_NOTES", findings=[finding("important")],
        dimension_scores=dict(DOCS_SCORES, omission="PASS_WITH_NOTES — one finding left"))],
        unfixed={"ann": REASON})
    assert result.returncode == 0, result.stderr


def outside(row: dict) -> dict:
    """`row` as returned by a completed Claude run, raw output included."""
    raw = {key: value for key, value in row.items() if key not in {"reviewer", "vendor", "model"}}
    return dict(row, vendor="anthropic", model="sonnet", external_review={
        "status": "completed", "reason": None, "executor": "claude",
        "requested_model": "sonnet", "requested_effort": "high",
        "requested_family": "anthropic", "evidence_level": "accepted-explicit-settings",
        "observed_model": "claude-sonnet-4-5", "observed_effort": None,
        "review_output": yaml.safe_dump(raw)})


def select_outside(repo: Path, label: str = ANN) -> str:
    """Select an outside Claude review of `repo`, then commit a report with the
    label lines of `ann` and `out`; the commit to review."""
    intent = repo / f"docs/loom/intent/{CHANGE}.md"
    intent.write_text(intent.read_text(encoding="utf-8").replace(
        "## Constraints\n- none",
        "## Constraints\n- user-decided — second-vendor selection-confirmed: claude"),
        encoding="utf-8")
    reviewed = commit_all(repo, "select an outside reviewer")
    report = repo / f"docs/loom/{CHANGE}/acceptance-test-report.md"
    report.write_text(
        label + "\n" + unlogged({"reviewer": "out", "vendor": "anthropic", "model": "sonnet"}) +
        f"\nTried on 2026-09-23, in a clean copy of the project at {reviewed}.\n\n"
        "| 1 | the guide exists | works | it is there | — |\n", encoding="utf-8")
    commit_all(repo, "report only")
    return reviewed


@pytest.mark.parametrize("stale", [None, "ann", "out"])
def test_review_survives_report_commits_but_not_code_commits(
    tmp_path: Path, stale: str | None,
) -> None:
    """`stale` names the reviewer who judged the content before the last change."""
    repo = make_reported_repo(tmp_path)
    before = git(repo, "rev-parse", "HEAD")
    reviewed = select_outside(repo)
    rows = {name: verdict(repo, name, review_target_sha=before if name == stale else reviewed,
                          verdict="PASS_WITH_NOTES", findings=[finding("nit", "docs/guide.md:1-1")])
            for name in ("ann", "out")}

    result = run(repo, tmp_path, [rows["ann"], outside(rows["out"])])

    if stale:
        refused(repo, result, f"reviewer '{stale}'", "review target", RETRY)
    else:
        assert result.returncode == 0, result.stderr
        assert validate(repo, written(repo)) == []


def log_review(tmp_path: Path, monkeypatch, row: dict, model: str) -> None:
    """A session whose only log shows `model` returning this verdict."""
    monkeypatch.setenv("CLAUDE_CODE_SESSION_ID", SESSION)
    monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(tmp_path / ".claude"))
    returned = {key: value for key, value in row.items()
                if key not in {"reviewer", "vendor", "model", "model_check"}}
    _log(tmp_path, "a1", _text(model, yaml.safe_dump(returned)))


def test_false_claude_claim_is_corrected_from_the_log(tmp_path: Path, monkeypatch) -> None:
    """One reviewer stays enough for a narrow change, whatever model ran it."""
    repo = make_reported_repo(tmp_path)
    row = verdict(repo, "local", vendor="anthropic", model=CLAUDE,
                  model_check={"status": "confirmed", "names": [CLAUDE], "reason": None})
    log_review(tmp_path, monkeypatch, row, "qwen3-coder")
    label = "Reviewer model: local — not Claude (qwen3-coder)"
    report = repo / f"docs/loom/{CHANGE}/acceptance-test-report.md"
    text = report.read_text(encoding="utf-8")
    assert run(repo, tmp_path, [row], "--check").returncode == 0

    report.write_text(f"{text}\n## Notes\n{label}\n", encoding="utf-8")
    commit_all(repo, "label below the first heading")
    result = run(repo, tmp_path, [row])
    refused(repo, result, "acceptance test report", "above its first `## ` heading")
    assert label in result.stderr.splitlines()
    assert "package-tests started" not in result.stderr

    report.write_text(f"{label}\n\n{text}", encoding="utf-8")
    commit_all(repo, "label on top")
    result = run(repo, tmp_path, [row])
    assert result.returncode == 0, result.stderr
    assert written(repo)["verdicts"][0]["model_check"] == {
        "status": "other", "names": ["qwen3-coder"], "reason": None}
    assert validate(repo, written(repo)) == []


@pytest.mark.parametrize("logged, claims, stale, forbidden", [
    (CLAUDE, {"ann": CLAUDE, "codex": "gpt-5"}, "", "codex — confirmed Claude"),
    ("qwen3", {"ann": CLAUDE}, f"Reviewer model: ann — confirmed Claude ({CLAUDE})",
     "confirmed Claude"),
    ("qwen3", {"ann": f"{GATEWAY}/qwen3"}, "", "gw.example.net"),
], ids=["one-log-backs-one-review", "stale-label-beside-the-true-one", "address-in-claimed-model"])
def test_finalize_review_misleading_or_private_label_input_is_not_recorded(
    tmp_path: Path, monkeypatch, logged: str, claims: dict, stale: str, forbidden: str,
) -> None:
    """The session has one log, that of `ann`; the other reviewers left none."""
    repo = make_reported_repo(tmp_path)
    rows = [verdict(repo, name, model=model) for name, model in claims.items()]
    log_review(tmp_path, monkeypatch, rows[0], logged)
    result = "confirmed Claude" if logged == CLAUDE else "not Claude"
    report = repo / f"docs/loom/{CHANGE}/acceptance-test-report.md"
    report.write_text("\n\n".join(
        [f"Reviewer model: {name} — {result} ({logged})" for name in claims] +
        [stale, report.read_text(encoding="utf-8")]), encoding="utf-8")
    commit_all(repo, "copy the labels")

    outcome = run(repo, tmp_path, rows)

    if outcome.returncode:
        assert "BLOCK finalize.verdicts" in outcome.stderr
        return
    recorded = report.read_text(encoding="utf-8") + json.dumps(written(repo))
    assert forbidden not in recorded


@pytest.mark.parametrize("model, address, label", [
    ("qwen3-coder", "", "not Claude (qwen3-coder)"),
    (CLAUDE, GATEWAY, VIA_CUSTOM),
    (CLAUDE, "", None),
], ids=["different-family-accepted", "unconfirmed-never-blocks", "same-family-refused"])
def test_outside_review_needs_an_incumbent_from_another_observed_family(
    tmp_path: Path, monkeypatch, model: str, address: str, label: str | None,
) -> None:
    """`ann` claims OpenAI beside a selected Anthropic reviewer."""
    repo = make_reported_repo(tmp_path)
    reviewed = select_outside(repo, f"Reviewer model: ann — {label}")
    ann, out = (verdict(repo, name, review_target_sha=reviewed) for name in ("ann", "out"))
    log_review(tmp_path, monkeypatch, ann, model)
    monkeypatch.setenv("ANTHROPIC_BASE_URL", address)

    result = run(repo, tmp_path, [ann, outside(out)])

    if label is None:
        refused(repo, result, "same vendor")
        return
    assert result.returncode == 0, result.stderr
    record = written(repo)
    assert validate(repo, record) == []
    record["verdicts"][0]["model_check"] = {
        "status": "confirmed", "names": [CLAUDE], "reason": None}
    assert "same vendor" in str(validate(repo, record))


def test_reviewer_id_with_a_path_is_refused(tmp_path: Path) -> None:
    repo = make_narrow_repo(tmp_path)
    refused(repo, run(repo, tmp_path, [verdict(repo, "/home/alice/reviewer")]), "short name")


def test_finalize_codex_agent_path_as_reviewer_id_accepts(tmp_path: Path) -> None:
    """Codex names its agents by task path; `/root` there is no folder."""
    repo = make_narrow_repo(tmp_path)
    result = run(repo, tmp_path, [verdict(repo, "/root/review_code")])
    assert result.returncode == 0, result.stderr


def test_outside_composition_gateway_named_incumbent_of_same_family_refused() -> None:
    """A gateway prefix must not turn the outside vendor's model into another vendor's."""
    seen = {"status": "other", "names": ["openrouter/openai/gpt-5.2"], "reason": None}
    rows = [{"vendor": "local", "lens": "code", "model_check": seen},
            {"vendor": "openai", "lens": "code"}]
    assert "same vendor" in str(outside_composition_problems(rows, "openai"))


def test_committed_attestation_without_scores_stays_valid(tmp_path: Path) -> None:
    repo = make_narrow_repo(tmp_path)
    assert run(repo, tmp_path, [verdict(repo)]).returncode == 0
    old = {"reviewer": "ann", "vendor": "openai", "model": "m", "lens": "docs",
           "verdict": "PASS", "findings": []}
    attestation = dict(written(repo), verdicts=[old])
    assert validate(repo, attestation) == []
    malformed = dict(old, model_check={"status": "confirmed", "names": ["qwen3"], "reason": None})
    [(_rule, reason)] = validate(repo, dict(attestation, verdicts=[malformed]))
    assert "reviewer 'ann'" in reason and "model_check" in reason
    (repo / f"docs/loom/{CHANGE}/attestation.json").unlink()
    refused(repo, run(repo, tmp_path, [old]), "reviewer 'ann'", RETRY)


@pytest.mark.parametrize("dropped", [
    None, "lens", "verdict", "reviewed_sha", "review_target_sha", "dimension_scores", "findings",
])
def test_documented_input_example_finalizes_once_filled_with_a_review(
    tmp_path: Path, dropped: str | None,
) -> None:
    """The example's own fields, and no others, carry a real review's values."""
    repo = make_narrow_repo(tmp_path)
    example = re.search(r"```json\n(.*?)```", FINALIZATION.read_text(encoding="utf-8"), re.S)
    [documented] = json.loads(example.group(1))["verdicts"]
    review = verdict(repo)
    filled = {field: review[field] for field in documented}
    if dropped:
        del filled[dropped]
    result = run(repo, tmp_path, [filled])
    if dropped:
        refused(repo, result, "reviewer 'ann'")
    else:
        assert result.returncode == 0, result.stderr
        assert (repo / f"docs/loom/{CHANGE}/attestation.json").exists()
