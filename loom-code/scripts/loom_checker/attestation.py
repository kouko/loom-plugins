from __future__ import annotations

from loom_checker.digest import functional_content_digest
from loom_checker.helpers import git_ok
from loom_checker.helpers import load_manifest
from loom_checker.helpers import artifact_text
from loom_checker.probe_results import Row
from loom_checker.probe_results import claiming_row
from loom_checker.probes import argv_for
from loom_checker.probes import command_executes_artifact
from loom_checker.probes import command_names_artifact
from loom_checker.probes import declared_test_command
from loom_checker.probes import missing_adversarial_execution
from loom_checker.probes import stored_probe_programs
from loom_checker.probes import probe_directory
from loom_checker.reviewers import auto_skipped_steps
from loom_checker.reviewers import required_reviewer_count
from loom_checker.reviewers import outside_verdict_failure
from loom_checker.reviewers import selected_outside_family
from loom_checker.rule_checks.intent_version import pinned_confirmation
from pathlib import Path
import hashlib
import posixpath
import re


ATTESTATION_SCHEMA_V1 = "loom-attestation/v1"
ATTESTATION_SCHEMA = "loom-attestation/v2"


ATTESTATION_KEYS_V1 = {
    "schema", "change_id", "content_digest", "executions", "verdicts", "findings"
}
# v2 bookkeeping fields: the tree the evidence was produced at, the tree it
# was reviewed at, the intent version it was verified against, and the
# per-Acceptance coverage status. They live on the attestation because it is
# publication metadata (excluded from the functional digest), so recording
# them never invalidates the content they describe.
ATTESTATION_BOOKKEEPING = {
    "intent_confirmed_sha", "tested_commit", "reviewed_commit", "acceptance_status",
}
ATTESTATION_KEYS_V2_LEGACY = ATTESTATION_KEYS_V1 | {"selection"}
ATTESTATION_KEYS = ATTESTATION_KEYS_V2_LEGACY | ATTESTATION_BOOKKEEPING
KEYS_BY_SCHEMA = {ATTESTATION_SCHEMA_V1: ATTESTATION_KEYS_V1, ATTESTATION_SCHEMA: ATTESTATION_KEYS}
NEW_CONFIRMATION_FIELDS = "a pinned canonical intent confirmation requires the complete v2 bookkeeping fields"
# Finalize writes it, holding the content digest, only when it finalizes
# without an acceptance test report: no independent report is required. A
# complete v2 record without it predates the record and reads as not recorded.
REPORT_NOT_REQUIRED = "acceptance_report_not_required"


def attestation_shape_matches(attestation: object) -> bool:
    """Accept exact v1, historical v2, or complete bookkeeping-v2 shapes.

    Historical v2 predates all four bookkeeping fields. A partial extension
    is neither historical nor complete and stays invalid. A complete record
    may also carry the report-not-required record.
    """
    if not isinstance(attestation, dict):
        return False
    schema = attestation.get("schema")
    if not isinstance(schema, str) or schema not in KEYS_BY_SCHEMA:
        return False
    keys = set(attestation)
    return keys == KEYS_BY_SCHEMA[schema] or (
        schema == ATTESTATION_SCHEMA
        and keys in (ATTESTATION_KEYS_V2_LEGACY, ATTESTATION_KEYS | {REPORT_NOT_REQUIRED})
    )


def _command_digest(command: str) -> str:
    return hashlib.sha256(command.encode("utf-8")).hexdigest()


ARTIFACT_PATH_FORM = "adversarial artifact must be a plain repository path (no `./`, `..` or `//`)"


def artifact_path_form_failure(artifact: str) -> str | None:
    """Refuse an artifact path whose spelling could leave the change's store:
    `git cat-file` normalises `./a/../b`, so a store `startswith` check alone
    would accept a path that resolves outside it.

    Relied on: git resolves a `<rev>:<path>` object name's path relative to
    the tree, so `.`/`..` segments are not literal names:
    https://git-scm.com/docs/gitrevisions#_specifying_revisions"""
    if (artifact.startswith(("./", "../")) or ".." in artifact.split("/")
            or posixpath.normpath(artifact) != artifact):
        return ARTIFACT_PATH_FORM
    return None


def adversarial_route(command: str, artifact: str, repo: Path,
                      revision: str = "HEAD") -> tuple[str, Row | None]:
    """How an adversarial argv is decided, from commit `revision` alone, as one of:

    - `direct`: a Python/pytest or bash/sh program, or a directly executed
      artifact -- today's rules, no runner evidence;
    - `parsed`: a listed runner row in its accepted form (the row returned);
    - `reviewer`: an argv no row claims, which needs a reviewer confirmation;
    - `unnamed` / `not-executed`: today's refusals of a `direct` argv;
    - `not-accepted`: a row claims it but does not accept it (the row
      returned) -- refused whether or not a confirmation is supplied.
    """
    try:
        argv = argv_for(command)
    except ValueError:
        argv = None
    row = claiming_row(argv) if argv else None
    if row is not None:
        if not row.accepts(argv, artifact, repo, revision):
            return "not-accepted", row
        if row.name == "go":
            from dataclasses import replace
            from loom_checker.probe_results import _env_stripped
            from loom_checker.probe_results import _go_passed
            from loom_checker.probe_results import go_package_form_name
            # Accepted, so the commit declares this name: bind it from the argv.
            name = go_package_form_name(_env_stripped(argv), artifact)
            if name is not None:
                row = replace(row, passed=lambda output, target: _go_passed(output, target, name))
        return "parsed", row
    if (argv is None or Path(artifact).suffix.lower() in {".py", ".sh"}
            or command_executes_artifact(command, artifact)):
        if not command_names_artifact(command, artifact):
            return "unnamed", None
        if not command_executes_artifact(command, artifact):
            return "not-executed", None
        return "direct", None
    return "reviewer", None


def reused_swift_confirmation_failure(repo: Path, revision: str, artifact: str,
                                      confirmation: dict) -> str | None:
    """Check the bounded Swift quote format; the reviewer owns source mapping.

    This checks declarations and positive result lines, not Swift semantics or
    build membership. Unsupported display names/parameterized output fail closed.
    """
    mapping = confirmation.get("source_to_test")
    if (Path(artifact).suffix != ".swift" or not isinstance(mapping, dict)
            or set(mapping) != {"suite", "test"}
            or any(not isinstance(value, str) or not re.fullmatch(r"[A-Za-z_]\w*", value)
                   for value in mapping.values())):
        return "unsupported collection needs a Swift source_to_test mapping (suite and test)"
    suite, test = mapping["suite"], mapping["test"]
    from loom_checker.helpers import git_maybe
    source = git_maybe(repo, "show", f"{revision}:{artifact}") or ""
    declaration = re.compile(r"\bfunc\s+" + re.escape(test) + r"\s*\(")
    if (not re.search(r"\b(?:struct|class|enum)\s+" + re.escape(suite) + r"\b", source)
            or not declaration.search(source)):
        return "source_to_test does not name declarations in the committed artifact"
    quote = confirmation.get("quote", "")
    if not isinstance(quote, str):
        return "source_to_test quote must be text"
    # XCTest qualifies the individual result by suite; Swift Testing prints
    # separate individual and suite results, so require both in the same quote.
    xctest = re.search(r"(?m)^Test Case '-\[[\w.]*\b" + re.escape(suite)
                       + r" " + re.escape(test) + r"\]' passed \([0-9.]+ seconds\)\.?$", quote)
    swift_test = re.search(r"(?m)^[✔􁁛] Test " + re.escape(test)
                          + r"\(\) passed after [0-9.]+ seconds\.$", quote)
    swift_suite = re.search(r"(?m)^[✔􁁛] Suite " + re.escape(suite)
                           + r" passed after [0-9.]+ seconds\.$", quote)
    if swift_test and swift_suite:
        # Swift Testing's separate lines do not qualify the method by suite.
        # Only a unique declaration can use that bounded output form safely.
        listing = git_maybe(repo, "ls-tree", "-rz", "--name-only", revision)
        if listing is None:
            return "committed Swift declarations could not be read"
        count = 0
        for path in listing.split("\0"):
            if not path.endswith(".swift"):
                continue
            text = git_maybe(repo, "show", f"{revision}:{path}")
            if text is None:
                return "committed Swift declarations could not be read"
            count += len(declaration.findall(text))
        if count != 1:
            return "Swift Testing result is ambiguous across committed declarations"
    if not (xctest or (swift_test and swift_suite)):
        return "source_to_test quote needs the named suite and a passing, non-skipped test"
    return None


def _evidence_failure(execution: dict, route: str, reviewers: set[str], digest: str) -> str | None:
    """Recompute what an adversarial execution's `evidence` may say."""
    evidence = execution.get("evidence")
    if route == "direct":
        return None if evidence is None else "a pytest, shell or direct execution carries runner evidence"
    passed = execution.get("passed")
    if route == "parsed" and evidence == "parsed":
        if isinstance(passed, int) and not isinstance(passed, bool) and passed >= 1:
            return None
        return "parsed adversarial evidence shows no passing test"
    if evidence != "reviewer":
        return "adversarial execution records neither a parsed passing result nor a reviewer confirmation"
    confirmation = execution.get("confirmation")
    if (not isinstance(confirmation, dict)
            or set(confirmation) - {"source_to_test"} != {"reviewer", "reviewed_sha", "content_digest", "quote"}
            or any(not isinstance(confirmation.get(key), str) or not confirmation[key].strip()
                   for key in ("reviewer", "reviewed_sha", "content_digest", "quote"))):
        return "adversarial reviewer confirmation is malformed"
    if confirmation["reviewer"].strip() not in reviewers:
        return "adversarial confirmation reviewer is not one of the verdict reviewers"
    if confirmation["content_digest"] != digest:
        return "adversarial confirmation was given for other functional content"
    return None


def check_attestation_evidence(
    repo: Path, head_sha: str, change_id: str, attestation: dict,
    manifest: dict | None = None,
) -> list[tuple[str, str]]:
    """Recompute the new evidence invariants on one explicitly selected tree.

    Exact historical shapes keep their original validation and digest policy;
    complete bookkeeping records use these same checks at both real callers.
    """
    # Existing validation callers may override digest policy alone.
    contract = dict(load_manifest(), **(manifest or {}))
    if not ATTESTATION_BOOKKEEPING.intersection(attestation):
        if pinned_confirmation(contract, repo, change_id, commit=head_sha) is not None:
            return [("intake.commit-identity", NEW_CONFIRMATION_FIELDS)]
        return []
    # Local imports keep capability modules independently importable: the
    # commit-identity capability also consumes the schema constants above.
    from loom_checker.parsing import parse_document
    from loom_checker.rule_checks.evidence_coverage import check_attestation_coverage
    from loom_checker.rule_checks.commit_identity import check_commit_identity
    from loom_checker.rule_checks.intent_version import check_intent_version
    from loom_checker.rule_checks.plan_boundary_tests import check_plan_boundary_tests

    intent = artifact_text(contract, "intent", change_id, repo, commit=head_sha)
    _, sections = parse_document(intent or "")
    failures = check_attestation_coverage(
        contract, repo, change_id, sections, attestation, commit=head_sha,
        # Both callers already require successful functional executions and
        # reviewer evidence. The station decides whether independent testing
        # is needed; absence alone cannot recompute that semantic decision.
        allow_missing_report=True,
    )
    failures += check_commit_identity(contract, repo, change_id, sections, attestation, commit=head_sha)
    failures += check_intent_version(contract, repo, change_id, sections, attestation, commit=head_sha)
    failures += check_plan_boundary_tests(contract, repo, change_id, sections, attestation, commit=head_sha)
    return failures


def validate_attestation(
    repo: Path, head_sha: str, change_id: str, attestation: object,
    manifest: dict | None = None,
) -> list[tuple[str, str]]:
    """Validate generated evidence without executing the recorded programs.

    A v2 attestation keeps its `selection` key, and the key must be null: no
    typed confirmation can waive a step any more, so a recorded selection
    matches nothing. Only the automatic narrow-change simplification skips."""
    rule = "push.attestation"
    if not isinstance(attestation, dict):
        return [(rule, "attestation has an unknown or incomplete schema")]
    schema = attestation.get("schema")
    if not isinstance(schema, str) or schema not in KEYS_BY_SCHEMA:
        return [(rule, f"unsupported attestation schema {schema!r}")]
    if not attestation_shape_matches(attestation):
        return [(rule, "attestation has an unknown or incomplete schema")]
    if attestation.get("change_id") != change_id:
        return [(rule, "attestation change_id does not match its path")]
    if not ATTESTATION_BOOKKEEPING.intersection(attestation):
        contract = dict(load_manifest(), **(manifest or {}))
        if pinned_confirmation(contract, repo, change_id, commit=head_sha) is not None:
            return [(rule, NEW_CONFIRMATION_FIELDS)]
        # Historical v1/v2 records counted reports and evidence as content.
        # Preserve that policy rather than rewriting their recorded digest.
        contract = manifest if manifest is not None else load_manifest()
        added_metadata = {
            "docs/loom/<change-id>/acceptance-test-report.md",
            "docs/loom/<change-id>/evidence/*",
        }
        manifest = dict(contract, publication_only_paths=[
            path for path in contract.get("publication_only_paths", [])
            if path not in added_metadata
        ])
    expected = functional_content_digest(repo, head_sha, change_id, manifest)
    if expected is None or attestation.get("content_digest") != expected:
        return [(rule, "attestation functional content digest does not match the selected tree")]

    if schema == ATTESTATION_SCHEMA and attestation.get("selection") is not None:
        return [(rule, "attestation records a step selection, which nothing can bind")]
    skip = auto_skipped_steps(repo, change_id, head_sha)

    executions = attestation.get("executions")
    if not isinstance(executions, list) or (
        not executions and not {"package-tests", "adversarial"} <= skip
    ):
        return [(rule, "attestation records no successful functional executions")]
    package_runs = 0
    adversarial_runs = 0
    no_program: list = []
    recorded = attestation.get("verdicts")
    verdict_reviewers = {str(v.get("reviewer", "")).strip() for v in recorded
                         if isinstance(v, dict)} if isinstance(recorded, list) else set()
    verdict_reviewers.discard("")
    for execution in executions:
        if not isinstance(execution, dict):
            return [(rule, "attestation contains a malformed execution")]
        if "no_program" in execution:
            if set(execution) != {"kind", "no_program"} or execution.get("kind") != "adversarial":
                return [(rule, "attestation contains a malformed no-program record")]
            no_program.append(execution["no_program"])
            continue
        command = execution.get("command")
        if not isinstance(command, str) or not command.strip():
            return [(rule, "attestation execution has no command")]
        if execution.get("command_digest") != _command_digest(command):
            return [(rule, "attestation execution command digest is forged or corrupted")]
        if execution.get("result") != "pass":
            return [(rule, "attestation contains a non-passing execution")]
        if execution.get("kind") == "package-tests":
            package_runs += 1
            declared, _ = declared_test_command(repo, head_sha)
            if command != declared:
                return [(rule, "package-tests execution does not match the declared package command")]
        elif execution.get("kind") == "adversarial":
            adversarial_runs += 1
            artifact = execution.get("artifact")
            if not isinstance(artifact, str) or not artifact.strip():
                return [(rule, "adversarial execution names no artifact")]
            path_failure = artifact_path_form_failure(artifact)
            if path_failure:
                return [(rule, path_failure)]
            if "native_result" in execution or execution.get("evidence") == "native-xcresult":
                from loom_checker.xcresult import native_result_failure
                if (command != "native-xcresult" or Path(artifact).suffix != ".swift"
                        or execution.get("evidence") != "native-xcresult"):
                    return [(rule, "malformed native execution")]
                failure = native_result_failure(
                    repo, head_sha, change_id, manifest or load_manifest(), artifact,
                    execution.get("native_result"), execution.get("confirmation"), verdict_reviewers)
                if failure:
                    return [(rule, failure)]
                continue
            route, row = adversarial_route(command, artifact, repo, head_sha)
            if route == "unnamed":
                return [(rule, "adversarial command does not name its artifact")]
            if route == "not-executed":
                return [(rule, "adversarial command must execute the artifact directly")]
            if route == "not-accepted":
                return [(rule, f"adversarial command is a {row.name} command but not in its "
                               f"accepted form for its artifact")]
            if (Path(artifact).suffix == ".swift"
                    and not artifact.startswith(probe_directory(change_id))):
                route = "reviewer"
                confirmation = execution.get("confirmation", {})
                if not isinstance(confirmation, dict):
                    return [(rule, "reused Swift needs reviewer confirmation")]
                failure = reused_swift_confirmation_failure(repo, head_sha, artifact, confirmation)
                if execution.get("evidence") != "reviewer" or failure:
                    return [(rule, failure or "reused Swift needs reviewer evidence")]
            evidence_failure = _evidence_failure(execution, route, verdict_reviewers, expected)
            if evidence_failure:
                return [(rule, evidence_failure)]
            if not git_ok(repo, "cat-file", "-e", f"{head_sha}:{artifact}"):
                return [(rule, "adversarial execution names no committed artifact")]
        else:
            return [(rule, "attestation contains an unknown execution kind")]
    if package_runs > 1 or (package_runs == 0 and "package-tests" not in skip):
        return [(rule, "attestation must record exactly one package-tests execution")]
    missing = missing_adversarial_execution(
        adversarial_runs, skip, no_program,
        stored_probe_programs(repo, head_sha, change_id) if no_program else 0,
    )
    if missing:
        return [(rule, missing)]

    verdicts = attestation.get("verdicts")
    if not isinstance(verdicts, list) or (not verdicts and "reviewers" not in skip):
        return [(rule, "attestation records no reviewer verdict")]
    reviewers = {str(v.get("reviewer", "")).strip() for v in verdicts if isinstance(v, dict)}
    reviewers.discard("")
    reviewer_floor = 0 if "reviewers" in skip else required_reviewer_count(repo, change_id, head_sha)
    if len(reviewers) < reviewer_floor:
        needed = "two" if reviewer_floor == 2 else "one"
        return [(rule, f"attestation needs {needed} distinct reviewers")]
    for verdict in verdicts:
        if not isinstance(verdict, dict) or verdict.get("verdict") not in {
            "PASS", "PASS_WITH_NOTES"
        }:
            return [(rule, "attestation contains a malformed or non-passing reviewer verdict")]
    outside_failure = outside_verdict_failure(
        verdicts, selected_outside_family(repo, change_id, head_sha), head_sha,
        repo=repo, change_id=change_id, content_digest=expected, manifest=manifest,
    )
    if outside_failure:
        return [(rule, outside_failure)]
    if not isinstance(attestation.get("findings"), list):
        return [(rule, "attestation findings must be a list")]

    # Validate new optional v2 fields
    if schema == ATTESTATION_SCHEMA:
        # intent_confirmed_sha: optional, but if present must be valid SHA
        if "intent_confirmed_sha" in attestation:
            val = attestation["intent_confirmed_sha"]
            if val is not None:
                if not isinstance(val, str) or not val:
                    return [(rule, "attestation intent_confirmed_sha must be a non-empty string if present")]
                if not all(c in "0123456789abcdef" for c in val.lower()):
                    return [(rule, "attestation intent_confirmed_sha must be a valid hex SHA")]

        # tested_commit: optional, but if present must be valid SHA
        if "tested_commit" in attestation:
            val = attestation["tested_commit"]
            if val is not None:
                if not isinstance(val, str) or not val:
                    return [(rule, "attestation tested_commit must be a non-empty string if present")]
                if not all(c in "0123456789abcdef" for c in val.lower()):
                    return [(rule, "attestation tested_commit must be a valid hex SHA")]

        # reviewed_commit: optional, but if present must be valid SHA
        if "reviewed_commit" in attestation:
            val = attestation["reviewed_commit"]
            if val is not None:
                if not isinstance(val, str) or not val:
                    return [(rule, "attestation reviewed_commit must be a non-empty string if present")]
                if not all(c in "0123456789abcdef" for c in val.lower()):
                    return [(rule, "attestation reviewed_commit must be a valid hex SHA")]

        # acceptance_status: optional array
        if "acceptance_status" in attestation:
            val = attestation["acceptance_status"]
            if val is not None:
                if not isinstance(val, list):
                    return [(rule, "attestation acceptance_status must be an array if present")]
                for item in val:
                    if not isinstance(item, dict):
                        return [(rule, "attestation acceptance_status items must be objects")]
                    if "acceptance" not in item or "status" not in item:
                        return [(rule, "attestation acceptance_status items must have 'acceptance' and 'status' fields")]
                    if not isinstance(item["status"], str) or item["status"] not in {"works", "partly", "not_verified", "fails"}:
                        return [(rule, f"attestation acceptance_status has invalid status: {item['status']!r}")]

        # The not-required record: what finalize wrote without a report.
        if REPORT_NOT_REQUIRED in attestation:
            contract = dict(load_manifest(), **(manifest or {}))
            if (attestation[REPORT_NOT_REQUIRED] != expected
                    or attestation.get("acceptance_status") != []
                    or artifact_text(contract, "acceptance-test-report", change_id, repo,
                                     commit=head_sha) is not None):
                return [(rule, f"attestation {REPORT_NOT_REQUIRED} does not record finalization "
                               "of this content without an acceptance test report")]

    return check_attestation_evidence(repo, head_sha, change_id, attestation, manifest)
