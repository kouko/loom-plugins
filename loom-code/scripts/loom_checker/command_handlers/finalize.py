from __future__ import annotations

from loom_checker.attestation import ATTESTATION_SCHEMA
from loom_checker.attestation import _command_digest
from loom_checker.attestation import adversarial_route
from loom_checker.attestation import artifact_path_form_failure
from loom_checker.attestation import reused_swift_confirmation_failure
from loom_checker.attestation import validate_attestation
from loom_checker.xcresult import acquire_native_result, native_result_failure
from loom_checker.command_handlers.package_tests import _common_dir
from loom_checker.command_handlers.package_tests import matching_suite_run
from loom_checker.digest import functional_content_digest
from loom_checker.helpers import TRUNK_BRANCH_NAMES
from loom_checker.helpers import UsageError
from loom_checker.helpers import artifact_path
from loom_checker.helpers import artifact_text
from loom_checker.helpers import dirty_tree_reason
from loom_checker.helpers import git_maybe
from loom_checker.helpers import git_ok
from loom_checker.helpers import git_text
from loom_checker.helpers import load_manifest
from loom_checker.helpers import read_text
from loom_checker.helpers import repo_root
from loom_checker.helpers import report
from loom_checker.probes import NO_PACKAGE_TESTS
from loom_checker.probes import declared_test_timeout, run_test_command, timed_out_message
from loom_checker.probes import argv_for
from loom_checker.probes import check_adversarial_proportionate
from loom_checker.probes import collected_nothing
from loom_checker.probes import committed_probe_programs
from loom_checker.probes import declared_test_command
from loom_checker.probes import declared_tests
from loom_checker.probes import direct_pytest_style_failure
from loom_checker.probes import graduated_probe_programs
from loom_checker.probes import missing_adversarial_execution
from loom_checker.probes import stored_probe_programs
from loom_checker.probes import probe_directory
from loom_checker.probes import runs_pytest
from loom_checker.probes import suite_collection
from loom_checker.review_model import model_line, observe_model
from loom_checker.review_model import private_name_failure, published_name
from loom_checker.reviewers import _from_family
from loom_checker.reviewers import acceptance_test_skipped
from loom_checker.reviewers import auto_skipped_steps
from loom_checker.reviewers import committed_branch_delta
from loom_checker.reviewers import planned_lens_problems
from loom_checker.reviewers import required_reviewer_count
from loom_checker.reviewers import returned_verdict_failure
from loom_checker.reviewers import reviewer_label
from loom_checker.reviewers import attach_outside_receipt
from loom_checker.reviewers import outside_composition_problems
from loom_checker.reviewers import selected_outside_family
from loom_checker.rule_checks.evidence_coverage import acceptance_coverage
from loom_checker.rule_checks.commit_identity import report_tested_commit
from loom_checker.rule_checks.intent_version import check_intent_version
from loom_checker.rule_checks.publish import validate_model_labels
from dataclasses import dataclass
from dataclasses import field
from pathlib import Path
from typing import Iterator
import json
import os
import re
import subprocess
import sys
import tempfile


_DURATIONS = (
    (re.compile(r"""(\btime=)(["'])[^"']*\2"""), r"\1\2<duration>\2"),
    (re.compile(r"""(\bduration_ms["']?\s*[:=]\s*)\d+(?:\.\d+)?"""), r"\1<duration>"),
    (re.compile(r"\b\d{1,2}:\d{2}(?::\d{2})?(?:\.\d+)?\b"), "<duration>"),
    (re.compile(r"\b\d+(?:\.\d+)?\s*(?:ms|seconds?|secs?|s)\b"), "<duration>"),
)


def _without_durations(line: str) -> str:
    """`line` with every duration value replaced by one placeholder: the
    probe's output was quoted from an earlier run, and only timings differ."""
    for pattern, placeholder in _DURATIONS:
        line = pattern.sub(placeholder, line)
    return line


def _quotes_whole_lines(quote: str, output: str, stem: str) -> bool:
    """`quote` is one or more complete, non-blank lines that appear in a row
    in `output` and together name the artifact's file stem. Duration values
    are ignored; every other character, counts included, must match."""
    wanted = [_without_durations(line.strip()) for line in quote.splitlines()]
    if not wanted or any(not line for line in wanted) or stem not in quote:
        return False
    lines = [_without_durations(line.strip()) for line in output.splitlines()]
    return any(lines[start:start + len(wanted)] == wanted
               for start in range(len(lines) - len(wanted) + 1))


_ANSI = re.compile(r"\x1b\[[0-9;]*m")
# pytest's final summary line wording (`N passed, M deselected in 0.01s`, with
# `=` rules unless `-q`). pytest documents the outcome words but not this line
# as a stable format, so re-check on a pytest upgrade; last checked against
# pytest 9.1.1:
# https://docs.pytest.org/en/stable/how-to/output.html#producing-a-detailed-summary-report
_PYTEST_SUMMARY = re.compile(
    r"^=*\s*((?:\d+ \w+)(?:, \d+ \w+)*) in \d+(?:\.\d+)?s\b.*$"
)


def _pytest_summary_failure(command: str, output: str) -> str | None:
    """Why a pytest probe that exited 0 is not shown to have run its own
    tests, read from pytest's final summary line (`2 passed, 1 deselected in
    0.01s`): a deselecting filter (argv, config or plugin), no passed test, or
    no summary line at all -- an unreadable run is refused, never attested."""
    lines = [_ANSI.sub("", line).strip() for line in output.splitlines()]
    summary = next((match for line in reversed(lines)
                    if (match := _PYTEST_SUMMARY.match(line))), None)
    if summary is None:
        return (f"`{command}` exited 0, but its output has no pytest summary line "
                f"(such as `1 passed in 0.01s`), so loom cannot tell that the probe's "
                f"tests ran; drop `-qq` or any option that hides the summary")
    counts = {word: int(number) for number, word in
              (part.split(" ", 1) for part in summary.group(1).split(", "))}
    if counts.get("deselected", 0):
        return (f"`{command}` exited 0, but pytest deselected {counts['deselected']} "
                f"test(s) (`{summary.group(1)}`); a filter from the command, config or a "
                f"plugin kept the probe's own tests from running")
    if not counts.get("passed", 0):
        return (f"`{command}` exited 0, but its pytest summary (`{summary.group(1)}`) "
                f"shows no passed test")
    return None


# A pytest plugin loaded into the probe run (`-p`, appended to PYTEST_ADDOPTS)
# that records the absolute file of every test that passed (not skipped, not
# xfailed/xpassed). Nodeids are relative to a rootdir pytest picks from the
# nearest ini file and does not print under `-q`, so a nodeid's file part
# cannot be told apart from another file of the same name; `item.path` can.
_PASSES_PLUGIN = "_loom_probe_passes"
_PASSES_ENV = "LOOM_PROBE_PASSES_FILE"
# Relied on from pytest: the `pytest_runtest_makereport(item, call)` hook as a
# `hookwrapper` whose `yield` gives an outcome with `get_result()` returning the
# TestReport (`when`, `passed`, and `wasxfail` set only for xfail/xpass), and
# `item.path` (a pathlib.Path; `item.fspath` is the legacy fallback):
# https://docs.pytest.org/en/stable/reference/reference.html#pytest.hookspec.pytest_runtest_makereport
# https://docs.pytest.org/en/stable/reference/reference.html#pytest.TestReport
# https://docs.pytest.org/en/stable/reference/reference.html#pytest.Item
_PASSES_SOURCE = f'''import os
import pytest


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.passed and not hasattr(report, "wasxfail"):
        with open(os.environ["{_PASSES_ENV}"], "a", encoding="utf-8") as handle:
            handle.write(str(getattr(item, "path", None) or item.fspath) + "\\n")
'''


def _pytest_probe_env(directory: Path) -> dict[str, str]:
    """The environment a pytest probe runs under: the caller's, plus the
    passes plugin on PYTHONPATH and in PYTEST_ADDOPTS (both appended).

    Relied on from pytest: `PYTEST_ADDOPTS` is split like a shell line and
    prepended to the command-line arguments, and `-p NAME` imports plugin
    module NAME (found through PYTHONPATH) early:
    https://docs.pytest.org/en/stable/reference/reference.html#envvar-PYTEST_ADDOPTS
    https://docs.pytest.org/en/stable/how-to/plugins.html#requiring-loading-plugins-in-a-test-module-or-conftest-file"""
    (directory / f"{_PASSES_PLUGIN}.py").write_text(_PASSES_SOURCE, encoding="utf-8")
    env = dict(os.environ)
    env["PYTHONPATH"] = os.pathsep.join(
        part for part in (str(directory), env.get("PYTHONPATH", "")) if part)
    env["PYTEST_ADDOPTS"] = f"{env.get('PYTEST_ADDOPTS', '')} -p {_PASSES_PLUGIN}".strip()
    env[_PASSES_ENV] = str(directory / "passes.txt")
    return env


def _pytest_own_pass_failure(command: str, repo: Path, artifact: str, directory: Path) -> str | None:
    """Why a pytest probe run shows no passing test from the artifact's own
    file: the plugin's record names none, or is missing (refused, not guessed)."""
    record = directory / "passes.txt"
    target = (repo / artifact).resolve()
    try:
        files = record.read_text(encoding="utf-8").splitlines()
    except OSError:
        files = []
    if any(Path(line).resolve() == target for line in files if line.strip()):
        return None
    return (f"`{command}` exited 0, but it shows no passed test from {artifact}: every "
            f"pass came from another file (added by the command, config or a plugin), "
            f"or loom could not record which tests passed")


def _runner_evidence(
    repo: Path, change_id: str, head_sha: str, manifest: dict, reviewers: set[str],
    command: str, artifact: str, how: dict, output: str,
) -> tuple[dict, str | None]:
    """The `evidence` fields for a passing non-pytest/shell adversarial run, or
    the reason it is refused: a listed row's own count of passing tests, else
    a verdict reviewer's confirmation bound to this content and this output."""
    row = how["row"]
    if how["route"] == "parsed":
        passed = row.passed(output, artifact)
        if passed is not None and passed >= 1:
            return {"evidence": "parsed", "passed": passed}, None
        if passed == 0:
            return {}, (f"`{command}` exited 0, but its {row.name} output shows no passing, "
                        f"non-skipped test from {artifact} (zero tests, all skipped, or tests "
                        f"from another file); a reviewer confirmation cannot stand in for it")
        reason = f"loom cannot read its {row.name} output"
    else:
        reason = "no listed runner claims it, so loom cannot read its result"
    stem = Path(artifact).stem
    needed = (f"`{command}` exited 0, but {reason}; attesting it needs a reviewer "
              f"confirmation on its adversarial input item, `confirmation: {{reviewer, "
              f"reviewed_sha, quote}}`, from one of this round's verdict reviewers who read "
              f"this run's output at HEAD's content, quoting one or more whole lines of the "
              f"output below that name `{stem}`")
    confirmation = how["confirmation"]
    if confirmation is None:
        return {}, needed
    if (not isinstance(confirmation, dict)
            or any(not isinstance(confirmation.get(key), str) or not confirmation[key].strip()
                   for key in ("reviewer", "reviewed_sha", "quote"))):
        return {}, f"the reviewer confirmation is malformed. {needed}"
    reviewer = confirmation["reviewer"].strip()
    if reviewer not in reviewers:
        return {}, f"the confirmation's reviewer {reviewer!r} gave no verdict this round. {needed}"
    head_digest = functional_content_digest(repo, head_sha, change_id, manifest)
    sha = confirmation["reviewed_sha"].strip()
    resolved = (git_maybe(repo, "rev-parse", "--verify", "--quiet", f"{sha}^{{commit}}")
                if re.fullmatch(r"[0-9a-f]{7,64}", sha) else None)
    if (head_digest is None or not resolved
            or functional_content_digest(repo, resolved, change_id, manifest) != head_digest):
        return {}, (f"the confirmation's reviewed_sha {sha} does not have HEAD's functional "
                    f"content, so it confirms another run. {needed}")
    reused_swift = how.get("reused_swift", False)
    if reused_swift:
        failure = reused_swift_confirmation_failure(repo, head_sha, artifact, confirmation)
        if failure:
            return {}, failure
    if not _quotes_whole_lines(confirmation["quote"], output, "" if reused_swift else stem):
        return {}, (f"the confirmation's quote is not one or more whole, non-blank lines of "
                    f"this run's output naming `{stem}`. {needed}")
    recorded = {
        "reviewer": reviewer, "reviewed_sha": sha,
        "content_digest": head_digest, "quote": confirmation["quote"],
    }
    if reused_swift:
        recorded["source_to_test"] = confirmation["source_to_test"]
    return {"evidence": "reviewer", "confirmation": recorded}, None


def cmd_finalize_review(args: list[str], out=sys.stdout, err=sys.stderr) -> int:
    """Run functional verification once and generate content-bound evidence;
    with `--check`, only validate the review input; with `--after-sync`, keep
    the committed review of a change that a trunk sync left as it was."""
    if not args:
        raise UsageError("finalize-review needs a change-id.")
    change_id, *rest = args
    repo = repo_root(Path.cwd())
    if "--after-sync" in rest:
        # Imported here: that procedure runs its suite through this module.
        from loom_checker.command_handlers.after_sync import finalize_after_sync
        rest.remove("--after-sync")
        findings = finalize_after_sync(repo, change_id, rest, out, err)
    elif "--check" in rest:
        rest.remove("--check")
        findings = _check_input(repo, change_id, rest, out)
    else:
        findings = _finalize(repo, change_id, rest, out, err)
    if findings:
        return report(findings, err)
    return 0


@dataclass
class _ValidatedInput:
    """What `_input_problems` establishes from a review input on its way."""

    head_sha: str
    manifest: dict = field(default_factory=dict)
    verdicts: list = field(default_factory=list)
    reviewers: set[str] = field(default_factory=set)
    findings: list = field(default_factory=list)
    package_command: str | None = None
    no_program: list = field(default_factory=list)
    supplied: list[str] = field(default_factory=list)
    adversarial: list[tuple[str, str, dict]] = field(default_factory=list)
    digest: str = ""


def _read_review_input(rest: list[str]) -> dict:
    if len(rest) != 2 or rest[0] != "--input":
        raise UsageError("finalize-review expects `--input <review-input.json>`.")
    try:
        review_input = json.loads(read_text(Path(rest[1])))
    except (OSError, ValueError, RecursionError) as exc:
        raise UsageError(f"cannot read review input: {exc}") from exc
    if not isinstance(review_input, dict):
        raise UsageError("review input must be a JSON object.")
    return review_input


def _check_input(repo: Path, change_id: str, rest: list[str], out) -> list[tuple[str, str]]:
    """Report every problem in a planned review input, running no command it names."""
    review_input = _read_review_input(rest)
    valid = _ValidatedInput(git_text(repo, "rev-parse", "HEAD"))
    problems = list(_input_problems(repo, change_id, review_input, valid, planned=True))
    for command, artifact, how in valid.adversarial:
        if how["route"] in {"reviewer", "native"}:
            out.write(f"NOTICE: `{command}` needs a reviewer confirmation for {artifact} "
                      f"when finalize-review runs\n")
    if not problems:
        out.write("finalize-review --check: the review input is valid. "
                  "No suite, adversarial program or reviewer ran (pytest may have listed "
                  "tests, which imports them), and no attestation or record was written. "
                  "This is not review evidence.\n")
    return problems


def _recorded_intent_pin(intent_text: str | None) -> str | None:
    """The confirmation pin an attestation records from the intent."""
    pin = re.search(
        r"^intent_confirmed_sha:\s*([0-9a-f]{7,64})\s*$",
        intent_text or "", re.IGNORECASE | re.MULTILINE,
    )
    return pin.group(1).lower() if pin else None


def _input_problems(
    repo: Path, change_id: str, review_input: dict, valid: _ValidatedInput, planned: bool,
) -> Iterator[tuple[str, str]]:
    """Yield each problem of a review input, filling `valid` along the way.

    The real run stops at the first problem; `--check` (``planned``) drains
    them all, so code after a `yield` runs only for the check. ``planned``
    verdict entries are reviewers not yet dispatched, so no verdict or outside
    execution is asked of them.
    """
    head_sha = valid.head_sha
    dirty = dirty_tree_reason(repo)
    if dirty:
        yield "finalize.clean-tree", dirty
    if committed_branch_delta(repo, change_id, head_sha) is None:
        yield ("finalize.delta",
               "cannot recompute this branch's committed delta, so which "
               "steps a narrow change would skip cannot be established; "
               "finalize review in a checkout that resolves the trunk "
               f"({', '.join(sorted(TRUNK_BRANCH_NAMES))} or origin/HEAD), or fetch it")
        return
    valid.manifest = load_manifest()
    digest = functional_content_digest(repo, head_sha, change_id, valid.manifest)
    if digest is None:
        yield "finalize.digest", "cannot compute functional content digest"
        return
    valid.digest = digest
    # Also checked with the finished attestation; asked here so that a missing
    # confirmation costs neither a review nor a program run.
    intent_text = artifact_text(valid.manifest, "intent", change_id, repo, commit=head_sha)
    yield from check_intent_version(
        valid.manifest, repo, change_id, {},
        {"intent_confirmed_sha": _recorded_intent_pin(intent_text)}, commit=head_sha)
    skip = auto_skipped_steps(repo, change_id, head_sha)
    if (artifact_text(valid.manifest, "acceptance-test-report", change_id, repo,
                      commit=head_sha) is None
            and not acceptance_test_skipped(repo, change_id, head_sha)):
        path = artifact_path(valid.manifest, "acceptance-test-report", change_id, repo)
        yield ("finalize.acceptance",
               f"the acceptance test report is missing: {path.relative_to(repo).as_posix()} is not committed at HEAD; "
               "run independent acceptance testing and commit the report; "
               "if the user asked to skip it, commit that request as "
               "`skipped-by-instruction: acceptance-test <YYYY-MM-DD>` on its own line "
               "under the plan's Risks or the intent's Constraints")
    for problem in _verdict_problems(repo, change_id, review_input, skip, valid, planned):
        yield "finalize.verdicts", problem
    valid.findings = review_input.get("findings", [])
    adversarial = review_input.get("adversarial", [])
    if not isinstance(valid.findings, list) or not isinstance(adversarial, list):
        yield "finalize.schema", "findings and adversarial must be lists"
        if not isinstance(adversarial, list):
            return
    records = [item for item in adversarial if isinstance(item, dict) and "no_program" in item]
    if any(set(item) != {"no_program"} for item in records):
        yield "finalize.adversarial", "a no-program record carries only its reason"
    adversarial = [item for item in adversarial if item not in records]
    valid.no_program = [item["no_program"] for item in records]
    missing = missing_adversarial_execution(
        len(adversarial), skip, valid.no_program,
        stored_probe_programs(repo, head_sha, change_id) if valid.no_program else 0,
    )
    if missing:
        yield "finalize.adversarial", missing
    if "package-tests" not in skip:
        valid.package_command, missing = _package_command(repo)
        if missing:
            yield missing
    try:
        declared_test_timeout(repo)
    except ValueError as exc:
        yield "finalize.test-timeout", str(exc)
    for item in adversarial:
        for problem in _adversarial_item_problems(repo, change_id, item, valid, planned):
            yield "finalize.adversarial", problem
    graduated = graduated_probe_programs(repo, head_sha, change_id)
    yield from check_adversarial_proportionate(
        repo, head_sha, change_id, valid.supplied, graduated)
    # finalize only: attestations already written are not re-judged.
    for command, artifact, how in valid.adversarial:
        if how["route"] == "direct":
            source = git_maybe(repo, "show", f"{head_sha}:{artifact}") or ""
            pytest_style = direct_pytest_style_failure(command, artifact, source)
            if pytest_style:
                yield "finalize.adversarial", pytest_style
            elif not runs_pytest(command) and declared_tests(repo, artifact, source, command):
                yield ("finalize.adversarial", f"{artifact} holds tests that a bare python run "
                       f"never calls; record `python -m pytest {artifact}`")
    if "adversarial" not in skip:
        python = next((command for command, artifact, how in valid.adversarial
                       if how["route"] == "direct" and artifact.endswith(".py")), "python3")
        own = {*committed_probe_programs(repo, head_sha, change_id), *graduated}
        unsupplied = [path for path in sorted(own.difference(valid.supplied)) if declared_tests(
            repo, path, git_maybe(repo, "show", f"{head_sha}:{path}"), python) is not False]
        if unsupplied:
            yield ("finalize.adversarial",
                   f"every adversarial program this change stored or graduated must be "
                   f"supplied; missing: {', '.join(unsupplied)} (a new suite test with a "
                   f"`concern:` line counts as one; supply it with its command)")
    try:
        dropped = sorted(set(_failed_programs(repo, digest)).difference(valid.supplied))
    except ValueError as exc:
        yield "finalize.adversarial", str(exc)
        return
    if dropped:
        yield ("finalize.adversarial",
               f"{', '.join(dropped)} ran and did not pass on this same content but is not "
               f"supplied; supply it again or fix it through Build "
               f"(recorded in {_failed_programs_path(repo, digest)})")


def _package_command(repo: Path) -> tuple[str | None, tuple[str, str] | None]:
    """The declared package command, and the finding when none can run."""
    command, source = declared_test_command(repo)
    if command is None or command.strip().lower() == NO_PACKAGE_TESTS:
        return command, ("finalize.package-tests", f"no executable package command ({source})")
    return command, None


def _verdict_problems(
    repo: Path, change_id: str, review_input: dict, skip: set[str],
    valid: _ValidatedInput, planned: bool,
) -> Iterator[str]:
    verdicts = review_input.get("verdicts", [] if "reviewers" in skip else None)
    if not isinstance(verdicts, list) or (not verdicts and "reviewers" not in skip):
        yield "review input has no verdicts"
        verdicts = []
    if planned:
        if any(not isinstance(v, dict) for v in verdicts):
            yield "every planned reviewer must be an object with reviewer, vendor and lens"
        verdicts = [v for v in verdicts if isinstance(v, dict)]
    else:
        blocking = [reviewer_label(v, position) for position, v in enumerate(verdicts, 1)
                    if not isinstance(v, dict)
                    or v.get("verdict") not in ("PASS", "PASS_WITH_NOTES")]
        if blocking:
            yield f"every reviewer verdict must pass; not passing: {', '.join(blocking)}"
    # The label is read here, never supplied, and the record can be public.
    verdicts = [{key: published_name(value) if key in ("vendor", "model") else value
                 for key, value in v.items() if key != "model_check"} for v in verdicts]
    for position, verdict in enumerate(verdicts, 1):
        failure = private_name_failure(verdict.get("reviewer"))
        if failure:
            yield f"reviewer verdict {position} {failure}"
    valid.reviewers = {str(v.get("reviewer", "")).strip() for v in verdicts}
    valid.reviewers.discard("")
    reviewer_floor = (0 if "reviewers" in skip
                      else required_reviewer_count(repo, change_id, valid.head_sha))
    if len(valid.reviewers) < reviewer_floor:
        needed = "two" if reviewer_floor == 2 else "one"
        yield f"{needed} distinct reviewers are required"
    family = selected_outside_family(repo, change_id, valid.head_sha)
    # A wrong composition stops the real run here, so past this line a selected
    # outside family has exactly one verdict.
    yield from outside_composition_problems(verdicts, family)
    if planned:
        yield from planned_lens_problems(verdicts)
        return
    target = {"repo": repo, "change_id": change_id,
              "content_digest": valid.digest, "manifest": valid.manifest}
    valid.verdicts, outside_failure = attach_outside_receipt(
        verdicts, family, valid.head_sha, **target)
    retry = ("get this reviewer's original output or a real review of the current "
             "content, and never fill in the fields yourself")
    if outside_failure:
        [outside] = _from_family(verdicts, family)
        label = reviewer_label(outside, verdicts.index(outside) + 1)
        yield f"{label}: {outside_failure}; {retry}"
    for position, verdict in enumerate(verdicts, 1):
        failure = returned_verdict_failure(verdict, valid.head_sha, **target)
        if failure:
            yield f"{reviewer_label(verdict, position)} {failure}; {retry}"
    for verdict in valid.verdicts:
        verdict["model_check"] = observe_model(verdict, verdicts=valid.verdicts)
    yield from outside_composition_problems(valid.verdicts, family)
    report_text = artifact_text(valid.manifest, "acceptance-test-report", change_id, repo,
                                commit=valid.head_sha)
    yield from _unfixed_problems(verdicts, review_input.get("unfixed", {}), report_text)
    labels = list(map(model_line, valid.verdicts))
    unlike = (validate_model_labels(report_text, labels, report=True)
              if report_text is not None else None)
    if unlike:
        yield unlike


def _unfixed_problems(
    verdicts: list[dict], unfixed: object, report_text: str | None,
) -> Iterator[str]:
    """Why an important finding in these accepted verdicts is unhandled: a
    reviewer's only one needs its reason for not being fixed in the committed
    acceptance test report, where the user reads it; two or more, counted over
    all the reviewer's rows, must be fixed. The reason is looked for in the
    report's raw text, ignoring whitespace (a wrapped Chinese or Japanese line
    has none); whether the reader sees it is not judged here."""
    important: dict[str, list[str]] = {}
    for verdict in verdicts:
        for finding in verdict["findings"]:
            if finding["severity"] == "important":
                important.setdefault(verdict["reviewer"].strip(), []).append(finding["anchor"])
    for reviewer, anchors in important.items():
        if len(anchors) > 1:
            yield (f"reviewer {reviewer!r} has {len(anchors)} important findings, at "
                   f"{', '.join(anchors)}; two or more from one reviewer send the change back "
                   f"whatever `unfixed` says, so fix them through Build")
    if not isinstance(unfixed, dict):
        yield "`unfixed` must be an object mapping a reviewer id to the reason for not fixing"
        return
    for reviewer, reason in unfixed.items():
        if not isinstance(reason, str) or not reason.strip():
            yield f"`unfixed` needs a nonblank reason string for reviewer {reviewer!r}"
        if reviewer not in important:
            yield (f"`unfixed` names reviewer {reviewer!r}, who has no important finding in "
                   f"this input; remove the leftover reason")
    reported = "".join((report_text or "").split())
    for reviewer, [anchor] in important.items():
        reason = unfixed.get(reviewer)
        if reason is not None and "".join(reason.split()) in reported:
            continue
        gap = ("no reason in `unfixed`" if reason is None else
               "an `unfixed` reason that the acceptance test report at HEAD does not contain")
        record = ("commit an acceptance test report carrying the reason for not fixing it"
                  if report_text is None else
                  "write the reason for not fixing it in the acceptance test report, commit it")
        yield (f"reviewer {reviewer!r} has an important finding at {anchor} with {gap}; "
               f"fix the finding through Build, or {record} and give the same text in "
               f"`unfixed` under this reviewer")


def _adversarial_item_problems(
    repo: Path, change_id: str, item: object, valid: _ValidatedInput, planned: bool,
) -> Iterator[str]:
    """Yield one adversarial input's static problems; an input without any is
    appended to `valid.adversarial` with how its result will be decided."""
    if not isinstance(item, dict):
        yield "malformed adversarial input"
        return
    command = str(item.get("command", "")).strip()
    artifact = str(item.get("artifact", "")).strip()
    if not command or not artifact:
        yield "adversarial input needs command and artifact"
        return
    path_failure = artifact_path_form_failure(artifact)
    if path_failure:
        yield path_failure
        return
    refused = True
    try:
        route, row = adversarial_route(command, artifact, repo)
    except ValueError as exc:
        # The real run reports an unreadable argv as an internal error (exit 2).
        if not planned:
            raise
        route, row = "", None
        yield f"`{command}` cannot run: {exc}"
    else:
        if route == "unnamed":
            yield "command must name its artifact argument"
        elif route == "not-executed":
            yield "command must execute the artifact directly"
        elif route == "not-accepted":
            yield (f"`{command}` is a {row.name} command but not in its accepted form "
                   f"for {artifact}: use the documented artifact-bound command and "
                   f"machine-readable output; a reviewer confirmation "
                   f"cannot stand in for it")
        else:
            refused = False
    if not git_ok(repo, "cat-file", "-e", f"{valid.head_sha}:{artifact}"):
        yield "artifact must exist in the selected commit"
        return
    valid.supplied.append(artifact)
    reused_swift = False
    if not artifact.startswith(probe_directory(change_id)):
        collected, collection_error = suite_collection(repo, artifact)
        if collected is None and collection_error:
            yield f"package suite collection unavailable: {collection_error}"
            return
        if collected is False or (collected is None and Path(artifact).suffix != ".swift"):
            # A graduated test must be collected by the package suite
            # and counted against the adversarial cap.
            yield (f"adversarial artifact must be committed under "
                   f"{probe_directory(change_id)} or be a program the "
                   f"package suite already runs")
            return
        reused_swift = Path(artifact).suffix == ".swift"
        if reused_swift:
            route, row = "reviewer", None
    how = {"route": route, "row": row, "confirmation": item.get("confirmation"),
           "reused_swift": reused_swift}
    if "native_result" in item:
        if command != "native-xcresult" or Path(artifact).suffix != ".swift":
            yield "native_result requires native-xcresult and a Swift artifact"
            return
        how = {"route": "native", "selection": item["native_result"],
               "confirmation": item.get("confirmation")}
    if not refused:
        valid.adversarial.append((command, artifact, how))


def _failed_programs_path(repo: Path, digest: str) -> Path:
    return _common_dir(repo) / "loom" / "failed-programs" / f"{digest}.json"


def _failed_programs(repo: Path, digest: str) -> list[str]:
    """The programs that ran and did not pass on this functional content, in
    any worktree and under any change-id; ValueError when the list is not
    readable, so a damaged list never counts as an empty one."""
    path = _failed_programs_path(repo, digest)
    try:
        programs = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return []
    except (OSError, ValueError, RecursionError) as exc:
        raise ValueError(f"cannot read the failed-program list {path}: {exc}") from exc
    if not isinstance(programs, list) or any(
        not isinstance(program, str) or not program for program in programs
    ):
        raise ValueError(f"the failed-program list {path} is malformed: "
                         f"it must be a JSON list of program paths")
    return programs


def _failed_run(repo: Path, digest: str, kind: str, artifact: str,
                reason: str) -> list[tuple[str, str]]:
    """The findings for a command that ran and did not pass; an adversarial
    program is also added to its content's failed list.

    Ceiling: two finalizations of the same content that fail different
    programs in the same instant can lose one entry, never corrupt the list.
    Upgrade path: hold a file lock across the read and the replace."""
    findings = [(f"finalize.{kind}", reason)]
    if kind != "adversarial":
        return findings
    path = _failed_programs_path(repo, digest)
    try:
        programs = sorted({*_failed_programs(repo, digest), artifact})
        path.parent.mkdir(parents=True, exist_ok=True)
        _write_json(path, programs)
    except (OSError, ValueError) as exc:
        findings.append(("finalize.adversarial",
                         f"could not record {artifact} as failed in {path}: {exc}"))
    return findings


def _write_json(target: Path, value: object) -> None:
    """Replace `target` atomically, so a reader never sees a partial file."""
    with tempfile.NamedTemporaryFile(
        "w", encoding="utf-8", dir=target.parent, prefix=f".{target.name}.", delete=False,
    ) as handle:
        json.dump(value, handle, indent=2, ensure_ascii=False)
        handle.write("\n")
        temporary = Path(handle.name)
    temporary.replace(target)


class _NeverStarted(Exception):
    """The command was not launched or collected no test: it judged no program."""


def _run_command(
    repo: Path, change_id: str, head_sha: str, manifest: dict, reviewers: set[str],
    kind: str, command: str, artifact: str, how: dict,
) -> tuple[dict, str | None]:
    """Run one command and judge it: its evidence fields, and why it did not
    pass or None. Raises `_NeverStarted` when the launch failed or pytest found
    no test; any other exception happened after the program started."""
    try:
        holder = tempfile.TemporaryDirectory()
    except OSError as exc:
        raise _NeverStarted(str(exc)) from exc
    with holder as directory:
        scratch = Path(directory)
        try:
            argv = argv_for(command)
            pytest_probe = (kind == "adversarial" and how["route"] == "direct"
                            and runs_pytest(command))
            # With undecodable bytes replaced, only the launch raises these two.
            completed = run_test_command(
                argv, repo, declared_test_timeout(repo), errors="replace",
                env=_pytest_probe_env(scratch) if pytest_probe else None,
            )
        except (ValueError, OSError) as exc:
            raise _NeverStarted(str(exc)) from exc
        except subprocess.TimeoutExpired as exc:
            return {}, timed_out_message(command, exc.timeout)
        output = completed.stdout or ""
        evidence: dict = {}
        failure = None
        if pytest_probe and collected_nothing(completed.returncode, output):
            raise _NeverStarted(f"`{command}` exited 5: pytest collected no test")
        if completed.returncode != 0:
            failure = f"`{command}` exited {completed.returncode}"
        elif kind == "adversarial" and how["route"] != "direct":
            evidence, failure = _runner_evidence(
                repo, change_id, head_sha, manifest, reviewers, command, artifact,
                how, output,
            )
        elif pytest_probe:
            failure = (_pytest_summary_failure(command, output)
                       or _pytest_own_pass_failure(command, repo, artifact, scratch))
    detail = output.strip()
    if failure and detail:
        failure += f"\n{detail[-4000:]}"
    return evidence, failure


def suite_work(repo: Path, change_id: str, head_sha: str, command: str) -> tuple:
    """The package suite as one `run_work` entry, reusing a matching recorded run."""
    reused = matching_suite_run(repo, change_id, head_sha, command)
    return "package-tests", command, "", {"reused": reused} if reused else {}


def run_work(
    repo: Path, change_id: str, head_sha: str, manifest: dict, reviewers: set[str],
    digest: str, work: list[tuple], err,
) -> tuple[list[dict], list[tuple[str, str]]]:
    """Run each (kind, command, artifact, how) in order: (its recorded
    executions, []), or ([], why it stopped at the first that did not pass)."""
    def progress(kind: str, state: str) -> None:
        try:
            err.write(f"finalize-review: {kind} {state}\n")
            err.flush()
        except OSError:
            pass

    executions: list[dict] = []
    for kind, command, artifact, how in work:
        if how.get("route") == "native":
            try:
                native = acquire_native_result(how["selection"])
            except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError) as exc:
                return [], [("finalize.adversarial", f"native xcresult acquisition failed: {exc}")]
            failure = native_result_failure(repo, head_sha, change_id, manifest, artifact,
                                            native, how["confirmation"], reviewers)
            if failure:
                return [], _failed_run(repo, digest, kind, artifact, failure)
            executions.append({"kind": kind, "command": command, "artifact": artifact,
                               "result": "pass", "command_digest": _command_digest(command),
                               "evidence": "native-xcresult", "native_result": native,
                               "confirmation": how["confirmation"]})
            continue
        if how.get("reused"):
            record = how["reused"]
            progress(kind, f"reused the package suite run at {record['head_sha']}")
            executions.append({"kind": kind, "command": command, "artifact": artifact,
                               "result": "pass", "command_digest": _command_digest(command),
                               "reused_run": {name: record[name] for name in
                                              ("head_sha", "ran_at", "content_digest")}})
            continue
        progress(kind, "started")
        try:
            evidence, failure = _run_command(
                repo, change_id, head_sha, manifest, reviewers, kind, command, artifact, how)
        except _NeverStarted as exc:
            progress(kind, "failed")
            return [], [(f"finalize.{kind}", f"execution failed: {exc}")]
        except BaseException as exc:
            # The program started, so whatever stopped it, it did not pass.
            progress(kind, "failed")
            stopped = _failed_run(repo, digest, kind, artifact, f"execution failed: {exc}")
            if isinstance(exc, (ValueError, OSError, subprocess.TimeoutExpired)):
                return [], stopped
            raise
        if failure:
            progress(kind, "failed")
            return [], _failed_run(repo, digest, kind, artifact, failure)
        executions.append({
            "kind": kind, "command": command, "artifact": artifact,
            "result": "pass", "command_digest": _command_digest(command), **evidence,
        })
        progress(kind, "passed")
    return executions, []


def stable_tree_problems(repo: Path, head_sha: str, config_before: str) -> list[tuple[str, str]]:
    """Why the runs did not all see `head_sha`'s tree and configuration."""
    if git_text(repo, "rev-parse", "HEAD") != head_sha:
        return [("finalize.stable-tree", "HEAD moved during functional verification")]
    if git_text(repo, "status", "--porcelain"):
        return [("finalize.stable-tree", "working tree or index changed during functional verification")]
    if git_text(repo, "config", "--list", "--null") != config_before:
        return [("finalize.stable-tree", "git configuration changed during functional verification")]
    return []


def _finalize(repo: Path, change_id: str, rest: list[str], out, err=sys.stderr) -> list[tuple[str, str]]:
    review_input = _read_review_input(rest)
    head_sha = git_text(repo, "rev-parse", "HEAD")
    config_before = git_text(repo, "config", "--list", "--null")
    valid = _ValidatedInput(head_sha)
    problem = next(_input_problems(repo, change_id, review_input, valid, planned=False), None)
    if problem:
        return [problem]
    manifest, reviewers, digest = valid.manifest, valid.reviewers, valid.digest
    work = [("adversarial", *entry) for entry in valid.adversarial]
    if valid.package_command is not None:
        work.insert(0, suite_work(repo, change_id, head_sha, valid.package_command))

    executions, failed = run_work(repo, change_id, head_sha, manifest, reviewers, digest, work, err)
    if failed:
        return failed
    executions += [{"kind": "adversarial", "no_program": reason} for reason in valid.no_program]

    unstable = stable_tree_problems(repo, head_sha, config_before)
    if unstable:
        return unstable

    attestation = {
        "schema": ATTESTATION_SCHEMA, "change_id": change_id,
        "content_digest": digest, "executions": executions,
        "verdicts": valid.verdicts, "findings": valid.findings, "selection": None,
        "intent_confirmed_sha": None, "tested_commit": None,
        "reviewed_commit": head_sha, "acceptance_status": [],
    }

    # ===== EVIDENCE DRIFT GUARD CHECKS =====
    # The bookkeeping fields above are bound to the change's own artifacts:
    # intent_confirmed_sha from the intent frontmatter (recorded by
    # capture-intent at confirmation), tested_commit from the acceptance
    # test report's fixed "Tried on ... at <sha>" line. Mechanical verification
    # without an independent report uses the functional executions just
    # completed at HEAD, without claiming independent acceptance testing.
    from loom_checker.parsing import parse_document
    intent_text = artifact_text(manifest, "intent", change_id, repo, commit=head_sha)
    _intent_front, intent_sections = parse_document(intent_text or "")
    attestation["intent_confirmed_sha"] = _recorded_intent_pin(intent_text)
    report_text = artifact_text(manifest, "acceptance-test-report", change_id, repo, commit=head_sha)
    if report_text is not None:
        attestation["tested_commit"] = report_tested_commit(report_text)
        if attestation["tested_commit"] is None:
            return [("intake.commit-identity", "acceptance report needs one canonical Tried-on commit line")]
        spec_text = artifact_text(manifest, "spec", change_id, repo, commit=head_sha) or ""
        attestation["acceptance_status"] = acceptance_coverage(
            intent_sections, report_text, spec_text)
    else:
        attestation["tested_commit"] = head_sha

    # The whole validation: never write a record that would read stale at once.
    failures = validate_attestation(repo, head_sha, change_id, attestation, manifest)
    if failures:
        return failures
    # ===== END EVIDENCE DRIFT GUARD CHECKS =====

    target = artifact_path(manifest, "attestation", change_id, repo)
    target.parent.mkdir(parents=True, exist_ok=True)
    _write_json(target, attestation)
    out.write(f"wrote {target.relative_to(repo)} for {digest}\n")
    return []
