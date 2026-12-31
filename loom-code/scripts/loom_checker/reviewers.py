from __future__ import annotations

from loom_checker.artifact_types import _TEST_NAME_RE
from loom_checker.digest import functional_content_digest
from loom_checker.helpers import TRUNK_BRANCH_NAMES
from loom_checker.helpers import UsageError
from loom_checker.helpers import _is_host_plumbing
from loom_checker.helpers import artifact_text
from loom_checker.helpers import branch_base
from loom_checker.helpers import git_maybe
from loom_checker.helpers import git_ok
from loom_checker.helpers import git_text
from loom_checker.helpers import is_program_path
from loom_checker.helpers import load_manifest
from loom_checker.helpers import tree_programs
from loom_checker.review_model import model_family, published_name
from loom_checker.parsing import parse_document
from loom_checker.rule_checks.publish import _body_sections
from pathlib import Path
import hashlib
import re
import yaml


_LOW_RISK_DOC_EXTENSIONS = frozenset({".md", ".mdx", ".rst", ".txt"})
_VENDOR_NAMES = {"anthropic": {"anthropic", "claude"},
                 "openai": {"openai", "codex"}, "google": {"google", "gemini"}}
# `agy` selects Google but is no vendor: that CLI also runs other families'
# models, so a verdict must state its model's own vendor.
_FAMILY_BY_NAME = {"agy": "google"} | {
    name: family for family, names in _VENDOR_NAMES.items() for name in names}
_KICKOFF_DEFAULTS = "docs/loom/KICKOFF-DEFAULTS.md"
_SECOND_VENDOR = re.compile(r"-[ \t]+second-vendor[ \t]*:")
# Where the value ends: at its reason, its date or a trailing `# comment`.
_SECOND_VENDOR_END = re.compile(r"\s+(?:—|(?:–|--?|#)(?:\s|$)|\(\d{4}-\d{2}-\d{2}\))")
_DOC_DIMENSIONS = frozenset({
    "omission", "ambiguity", "inconsistency", "incorrect-fact",
    "missing-population", "deletion-first",
})
_REVIEW_DIMENSIONS = {
    "docs": _DOC_DIMENSIONS,
    "skill": _DOC_DIMENSIONS | {"user-judgment-leak"},
    "spec": _DOC_DIMENSIONS | {"spec-conformance", "design-conformance",
                               "principles-conformance", "user-judgment-leak"},
    "spec+adversarial": _DOC_DIMENSIONS | {"spec-conformance", "design-conformance",
                                           "principles-conformance", "user-judgment-leak"},
    "code": frozenset({
        "security", "architecture", "correctness", "naming", "tests",
        "refactoring", "cross-task-coherence", "external-surface-grounding",
        "principles-conformance", "architecture-conformance",
        "deliberate-simplification", "deletion-first",
    }),
    "design": frozenset({"design-conformance"}),
    "principles": frozenset({"principles-conformance"}),
    "plan": frozenset({"deletion-first"}),
}
# write-plan alone dispatches `plan`, on a draft; closing review never does.
_CLOSING_LENSES = tuple(sorted(set(_REVIEW_DIMENSIONS) - {"plan"}))


class _UniqueKeyLoader(yaml.SafeLoader):
    def construct_mapping(self, node: yaml.MappingNode, deep: bool = False) -> dict:
        self.flatten_mapping(node)
        mapping = {}
        for key_node, value_node in node.value:
            key = self.construct_object(key_node, deep=deep)
            try:
                duplicate = key in mapping
            except TypeError as exc:
                raise yaml.constructor.ConstructorError(
                    None, None, "unhashable YAML mapping key", key_node.start_mark,
                ) from exc
            if duplicate:
                raise yaml.constructor.ConstructorError(
                    None, None, "duplicate YAML mapping key", key_node.start_mark,
                )
            mapping[key] = self.construct_object(value_node, deep=deep)
        return mapping


def _valid_finding_anchor(anchor: str) -> bool:
    path, separator, quote = anchor.partition(" :: ")
    if separator:
        return bool(path.strip() and quote.strip())
    match = re.fullmatch(r"(.+):([0-9]{1,9})(?:-([0-9]{1,9}))?", anchor)
    if not match or not match.group(1).strip():
        return False
    start = int(match.group(2))
    return 0 < start <= int(match.group(3) or start)


_CANONICAL_SCORES = ("PASS", "PASS_WITH_NOTES", "NEEDS_REVISION")  # mildest first


def _score_token(score: str) -> str | None:
    """The canonical score or `N/A` that a dimension score states, or None when
    it is not in the reviewer's format. `N/A` always needs a reason."""
    if score in _CANONICAL_SCORES:
        return score
    token, _, rationale = score.partition(" — ")
    rationale = rationale.strip()
    if not rationale:
        return None
    if token == "N/A" or (token in _CANONICAL_SCORES and not re.match(
            r"(?:PASS_WITH_NOTES|NEEDS_REVISION|PASS)\b", rationale)):
        return token
    return None


def _strictness_required(severities: list[str]) -> int:
    """The mildest `_CANONICAL_SCORES` index these finding severities allow."""
    if "fatal" in severities or severities.count("important") >= 2:
        return 2
    return 1 if "important" in severities else 0


def _review_content_failure(review: dict) -> str | None:
    """Why a review's own content is not what `agents/reviewer.md` returns, as
    a phrase that follows the reviewer's name. A score or an overall verdict
    may be stricter than the findings imply, never milder."""
    lens = review.get("lens")
    expected = _REVIEW_DIMENSIONS.get(lens) if isinstance(lens, str) else None
    if expected is None:
        return "lacks required reviewer YAML: a review lens"
    if not isinstance(review.get("reviewed_sha"), str) or not review["reviewed_sha"].strip():
        return "lacks required reviewer YAML: the reviewed_sha it was given"
    scores = review.get("dimension_scores")
    if (not isinstance(scores, dict) or set(scores) != expected or
            any(not isinstance(score, str) or _score_token(score) is None
                for score in scores.values())):
        return "lacks required reviewer YAML: complete, valid dimension scores for its lens"
    findings = review.get("findings")
    if not isinstance(findings, list):
        return "lacks required reviewer YAML: a findings list"
    for finding in findings:
        if (not isinstance(finding, dict) or
                finding.get("severity") not in ("fatal", "important", "nit") or
                not isinstance(finding.get("dimension"), str) or
                finding["dimension"] not in expected or
                not isinstance(finding.get("anchor"), str) or
                not _valid_finding_anchor(finding["anchor"]) or
                not isinstance(finding.get("text"), str) or
                not finding["text"].strip() or
                not isinstance(finding.get("fix"), str) or not finding["fix"].strip()):
            return "has malformed reviewer findings"
    strictest = _strictness_required([finding["severity"] for finding in findings])
    for dimension, score in scores.items():
        token = _score_token(score)
        # N/A judges nothing, so it is as mild as PASS.
        level = 0 if token == "N/A" else _CANONICAL_SCORES.index(token)
        dim_severities = [finding["severity"] for finding in findings
                          if finding["dimension"] == dimension]
        if level < _strictness_required(dim_severities):
            return "has a dimension score milder than its findings"
        if level == 2 and not any(s in ("important", "fatal") for s in dim_severities):
            return "has a NEEDS_REVISION dimension score without a non-nit finding"
        strictest = max(strictest, level)
    if review.get("verdict") not in _CANONICAL_SCORES[strictest:]:
        return "has an overall verdict milder than its scores or findings"
    if review.get("verdict") == "NEEDS_REVISION" and not any(
            finding["severity"] in ("important", "fatal") for finding in findings):
        return "has an overall NEEDS_REVISION verdict without a non-nit finding"
    return None


def _review_yaml_failure(parsed: object, verdict: dict) -> str | None:
    """Check an outside reviewer's raw YAML against its attributed verdict."""
    if not isinstance(parsed, dict):
        return "selected outside execution lacks required reviewer YAML"
    if (any(parsed.get(key) != verdict.get(key) for key in
            ("verdict", "lens", "findings", "dimension_scores")) or
            parsed.get("notes", []) != verdict.get("notes", [])):
        return "selected outside execution output differs from its verdict"
    content_failure = _review_content_failure(parsed)
    if content_failure:
        return f"selected outside execution {content_failure}"
    if (parsed["reviewed_sha"] != verdict.get("reviewed_sha") or
            parsed.get("review_target_sha") != verdict.get("review_target_sha") or
            not isinstance(parsed.get("review_target_sha"), str)):
        return "selected outside execution lacks required reviewer YAML"
    notes = parsed.get("notes", [])
    if not isinstance(notes, list) or len(notes) > 3 or any(not isinstance(n, str) for n in notes):
        return "selected outside execution has malformed reviewer notes"
    confirmations = parsed.get("probe_confirmations", [])
    if not isinstance(confirmations, list) or any(
        not isinstance(entry, dict)
        or set(entry) - {"source_to_test", "native_run"} != {"artifact", "reviewed_sha", "quote"}
        or any(not isinstance(entry.get(key), str) or not entry[key].strip()
               for key in ("artifact", "reviewed_sha", "quote"))
        or ("source_to_test" in entry and (
            not isinstance(entry["source_to_test"], dict)
            or set(entry["source_to_test"]) != {"suite", "test"}
            or any(not isinstance(value, str) or not re.fullmatch(r"[A-Za-z_]\w*", value)
                   for value in entry["source_to_test"].values())))
        or ("native_run" in entry and (
            "source_to_test" in entry
            or not isinstance(entry["native_run"], dict)
            or set(entry["native_run"]) != {"run_id", "snapshot_digest", "artifact", "target",
                                            "test_id", "source_blob", "build_sha", "provenance", "provenance_blob"}
            or any(not isinstance(value, str) or not value.strip()
                   for value in entry["native_run"].values())
            or entry["native_run"]["artifact"] != entry["artifact"]))
        for entry in confirmations
    ):
        return "selected outside execution has malformed probe confirmations"
    attributed = verdict.get("probe_confirmations", [])
    if (any(isinstance(entry, dict) and "native_run" in entry
            for entry in confirmations + (attributed if isinstance(attributed, list) else []))
            and confirmations != attributed):
        return "selected outside execution native confirmation list differs from its verdict"
    return None


def default_outside_family(defaults: str) -> str | None:
    """The outside family that KICKOFF-DEFAULTS.md text fixes for every
    change; None when `second-vendor` is absent, `suggest` or `ask`. Any other
    unusable value raises `UsageError` instead of reading no selection.

    Every unindented `second-vendor` bullet is a setting, and the first that
    names a reviewer governs; an indented one is an example or part of another
    bullet."""
    families = []
    for line in _body_sections(defaults, strip_comments=True)[1]:
        setting = _SECOND_VENDOR.match(line)
        if setting is None:
            continue
        value = _SECOND_VENDOR_END.split(line[setting.end():], maxsplit=1)[0].strip()
        if value == "none":
            raise UsageError(
                f"`second-vendor: none` in {_KICKOFF_DEFAULTS} was removed; replace it with "
                "`second-vendor: suggest` for non-blocking, opt-in behavior.")
        if value in _FAMILY_BY_NAME:
            families.append(_FAMILY_BY_NAME[value])
        elif value not in ("suggest", "ask"):
            raise UsageError(
                f"{_KICKOFF_DEFAULTS} sets `second-vendor` to an unknown value {value!r}. "
                f"Use suggest, ask, or one of: {', '.join(sorted(_FAMILY_BY_NAME))}.")
    return families[0] if families else None


def selected_outside_family(repo: Path, change_id: str, head_sha: str | None = None) -> str | None:
    """Read an explicit outside selection from the committed review inputs.

    The last selection line in the owning section governs, else the project
    default. When either is unusable, raise `UsageError` instead of reading no
    selection, even for a default that the change overrides.
    """
    head = head_sha or git_maybe(repo, "rev-parse", "HEAD")
    if not head:
        return None
    default = default_outside_family(
        git_maybe(repo, "show", f"{head}:{_KICKOFF_DEFAULTS}") or "")

    def selection_in(record: str, section: str) -> str | None:
        for heading, lines in _body_sections(record, strip_comments=True)[0]:
            if heading.rstrip(" \t") != section:
                continue
            values = [match.group(1).strip() for line in lines if (match := re.fullmatch(
                r"(?:(?:-|[0-9]+\.)[ \t]+)?user-decided — second-vendor "
                r"selection-confirmed:(.*)", line,
            ))]
            # A draft is not a final choice, so an earlier line still governs.
            final = [value for value in values if not value.endswith("(draft)")]
            return final[-1] if final else None
        return None

    for path, section in ((f"docs/loom/{change_id}/plan.md", "Risks"),
                          (f"docs/loom/intent/{change_id}.md", "Constraints")):
        selected = selection_in(git_maybe(repo, "show", f"{head}:{path}") or "", section)
        if selected is None:
            continue
        if selected == "none":
            return None
        if selected not in _FAMILY_BY_NAME:
            raise UsageError(
                f"{path} selects an unknown outside reviewer {selected!r} under {section}. "
                f"Use one of: {', '.join(sorted(_FAMILY_BY_NAME))}; or none if the user "
                "cancelled the outside review.")
        return _FAMILY_BY_NAME[selected]
    return default


def _from_family(verdicts: list[dict], family: str) -> list[dict]:
    return [v for v in verdicts
            if str(v.get("vendor", "")).casefold() in _VENDOR_NAMES[family]]


def outside_composition_problems(verdicts: list[dict], family: str | None) -> list[str]:
    """Why these reviewers cannot satisfy the outside selection, whether they
    are planned or have returned. `outside_verdict_failure` refuses on the
    first reason; `finalize-review --check` reports all of them."""
    if family is None:
        return []
    problems = []
    outside = _from_family(verdicts, family)
    if not outside:
        problems.append("selected outside vendor has no reviewer verdict")
    if len(outside) == len(verdicts):
        problems.append("outside verdict has no distinct incumbent vendor verdict")
    lenses = {str(v.get("lens", "")).strip() for v in verdicts}
    if len(lenses) != 1 or not next(iter(lenses)):
        problems.append("outside and incumbent verdicts must use the same review lens")
    if len(outside) > 1:
        problems.append("selected outside execution needs exactly one attributed verdict")
    seen = [v.get("model_check") for v in verdicts if v not in outside]
    # Only names read from the session's logs count: an unconfirmed reviewer,
    # or one recorded before models were read, is taken at its claimed vendor.
    if seen and all(check and check["reason"] is None and
                    all(model_family(name) == family for name in check["names"])
                    for check in seen):
        problems.append(
            "the session logs show that every incumbent review ran on a model of the "
            "selected outside vendor, so both opinions come from the same vendor; get an "
            "incumbent review from a model of another vendor")
    return problems


def reviewer_label(verdict: object, position: int) -> str:
    """How a refusal names a verdict: its reviewer, else its 1-based position."""
    name = str(verdict.get("reviewer") or "").strip() if isinstance(verdict, dict) else ""
    return f"reviewer {name!r}" if name else f"reviewer verdict {position}"


def planned_lens_problems(verdicts: list[dict]) -> list[str]:
    """Why planned reviewers' lenses are not closing review's, one per lens."""
    named: dict[str, list[str]] = {}
    for position, verdict in enumerate(verdicts, 1):
        lens = verdict.get("lens")
        if lens not in _CLOSING_LENSES:
            blank = lens is None or not str(lens).strip()
            problem = "blank review lens" if blank else f"unknown review lens {lens!r}"
            named.setdefault(problem, []).append(reviewer_label(verdict, position))
    return [f"{', '.join(labels)}: {problem}; closing review uses one of "
            f"{', '.join(_CLOSING_LENSES)}" for problem, labels in named.items()]


def _target_has_head_content(
    repo: Path, target: str, head_sha: str, change_id: str, content_digest: str,
    manifest: dict | None,
) -> bool:
    """Whether the reviewed commit is in HEAD's history with HEAD's functional
    content, so that only publication records were committed after the review."""
    return (git_ok(repo, "merge-base", "--is-ancestor", target, head_sha) and
            functional_content_digest(repo, target, change_id, manifest) == content_digest)


def returned_verdict_failure(
    verdict: dict, head_sha: str, *, repo: Path, change_id: str,
    content_digest: str, manifest: dict,
) -> str | None:
    """Why a returned closing-review verdict cannot support an attestation, as
    a phrase that follows the reviewer's name. Only finalize-review asks:
    committed attestations are not re-judged by it."""
    if verdict.get("lens") not in _CLOSING_LENSES:
        return "lacks required reviewer YAML: a closing-review lens"
    failure = _review_content_failure(verdict)
    if failure:
        return failure
    for key in ("reviewer", "vendor", "model"):
        if not isinstance(verdict.get(key), str) or not verdict[key].strip():
            return f"lacks a nonblank {key} saying who actually ran the review"
    target = verdict.get("review_target_sha")
    if (not isinstance(target, str) or not re.fullmatch(r"[0-9a-f]{7,64}", target) or
            not _target_has_head_content(
                repo, target, head_sha, change_id, content_digest, manifest)):
        return ("has a review target that is missing or does not have the functional "
                "content now being finalized")
    return None


def outside_verdict_failure(
    verdicts: list[dict], family: str | None, head_sha: str, *,
    repo: Path | None = None, change_id: str | None = None,
    content_digest: str | None = None, manifest: dict | None = None,
) -> str | None:
    """A selected outside opinion must coexist with an incumbent opinion."""
    if family is None:
        return None
    problems = outside_composition_problems(verdicts, family)
    if problems:
        return problems[0]
    [verdict] = _from_family(verdicts, family)
    target = verdict.get("review_target_sha")
    if not isinstance(target, str) or not re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", target):
        return "selected outside execution has no concrete review target SHA"
    receipt = verdict.get("external_review")
    if not isinstance(receipt, dict) or set(receipt) != {
        "status", "executor", "model", "effort", "family", "evidence_level",
        "observed_model", "observed_effort", "output_digest", "reviewer",
        "review_target_sha",
    }:
        return "selected outside execution receipt is missing or malformed"
    if receipt["review_target_sha"] != target:
        return "selected outside execution review target differs from its receipt"
    if repo is None:
        if target != head_sha:
            return "selected outside execution review target does not match finalization HEAD"
    elif (change_id is None or content_digest is None or
          not _target_has_head_content(
              repo, target, head_sha, change_id, content_digest, manifest)):
        return "selected outside execution review target is stale or outside validation ancestry"
    if (receipt["status"] != "completed" or receipt["family"] != family or
            receipt["model"] != verdict.get("model") or
            receipt["reviewer"] != verdict.get("reviewer") or
            receipt["executor"] not in {"codex", "claude", "agy"} or
            not isinstance(receipt["effort"], str) or not receipt["effort"] or
            receipt["evidence_level"] not in {
                "observed-model-and-effort", "accepted-explicit-settings"
            } or not re.fullmatch(r"[0-9a-f]{64}", str(receipt["output_digest"]))):
        return "selected outside execution receipt does not match its verdict"
    # Reuse the runner's model-family classifier; a receipt is caller supplied
    # evidence and must not claim observations that its executor cannot emit.
    from external_review import EFFORTS, claude_model_matches, provider_family

    executor = receipt["executor"]
    model = receipt["model"]
    effort = receipt["effort"]
    observed_model = receipt["observed_model"]
    observed_effort = receipt["observed_effort"]
    if (not isinstance(model, str) or provider_family(model) != family or
            effort not in EFFORTS):
        return "selected outside execution receipt has an impossible model profile"
    if executor == "codex":
        valid = (family == "openai" and
                 receipt["evidence_level"] == "observed-model-and-effort" and
                 observed_model == model and observed_effort == effort)
    elif executor == "claude":
        valid = (family == "anthropic" and
                 receipt["evidence_level"] == "accepted-explicit-settings" and
                 isinstance(observed_model, str) and
                 provider_family(observed_model) == family and
                 claude_model_matches(model, observed_model) and
                 observed_effort is None)
    else:  # Antigravity lists the selected model but does not report effective settings.
        valid = (receipt["evidence_level"] == "accepted-explicit-settings" and
                 observed_model is None and observed_effort is None)
    if not valid:
        return "selected outside execution receipt has impossible executor evidence"
    return None


def attach_outside_receipt(
    verdicts: list[dict], family: str | None, head_sha: str, *,
    repo: Path | None = None, change_id: str | None = None,
    content_digest: str | None = None, manifest: dict | None = None,
) -> tuple[list[dict], str | None]:
    """Verify the runner output and keep only a digest-bound receipt."""
    if family is None:
        return verdicts, None
    prepared = [item.copy() for item in verdicts]
    outside = _from_family(prepared, family)
    if len(outside) != 1:
        return prepared, "selected outside execution needs exactly one attributed verdict"
    verdict = outside[0]
    result = verdict.get("external_review")
    if not isinstance(result, dict):
        return prepared, "selected outside execution result is missing"
    output = result.get("review_output")
    if not isinstance(output, str) or not output.strip():
        return prepared, "selected outside execution has no raw review output"
    fenced = re.fullmatch(r"\s*```(?:yaml|YAML)\r?\n(.*?)\r?\n```\s*", output, re.DOTALL)
    review_yaml = fenced.group(1) if fenced else output
    try:
        parsed = yaml.load(review_yaml, Loader=_UniqueKeyLoader)
    except yaml.YAMLError:
        return prepared, "selected outside execution output is invalid YAML"
    yaml_failure = _review_yaml_failure(parsed, verdict)
    if yaml_failure:
        return prepared, yaml_failure
    if result.get("status") != "completed" or result.get("reason") is not None:
        return prepared, "selected outside execution did not complete"
    verdict["external_review"] = {
        "status": result["status"], "executor": result.get("executor"),
        "model": published_name(result.get("requested_model")),
        "effort": result.get("requested_effort"),
        "family": result.get("requested_family"),
        "evidence_level": result.get("evidence_level"),
        "observed_model": published_name(result.get("observed_model")),
        "observed_effort": result.get("observed_effort"),
        "output_digest": hashlib.sha256(output.encode("utf-8")).hexdigest(),
        "reviewer": verdict.get("reviewer"),
        "review_target_sha": verdict.get("review_target_sha"),
    }
    return prepared, outside_verdict_failure(
        prepared, family, head_sha, repo=repo, change_id=change_id,
        content_digest=content_digest, manifest=manifest)


_REVIEW_PROTECTED_PARTS = frozenset(
    {"agents", "api", "cli", "commands", "contract", "hooks", "skills", "templates"}
)


_REVIEW_PROTECTED_NAMES = frozenset(
    {"agents.md", "architecture.md", "claude.md", "design.md", "kickoff-defaults.md", "principles.md", "skill.md"}
)


# Steps that a narrow delta auto-skips. Intent always stays (cannot be skipped).
_NARROW_AUTO_SKIP_STEPS = frozenset(
    {"spec", "plan", "acceptance-test", "adversarial"}
)


def _is_test_path(path: Path) -> bool:
    """True for a file the suite collects, or anything under a `tests` tree."""
    return bool(_TEST_NAME_RE.fullmatch(path.name)) or "tests" in {
        part.casefold() for part in path.parts
    }


def reviewer_floor_for_paths(
    paths: set[str], change_id: str, deleted: frozenset[str] | set[str] = frozenset()
) -> int:
    """Return one only for a complete, narrow, mechanically low-risk delta.

    This is a positive allowlist. Anything not recognized here, including a
    mixed delta with one protected path, keeps the default floor of two.

    ``deleted`` is the subset of ``paths`` the delta removes. Adding a test is
    low risk; removing one is the delta that deletes the evidence a later
    reviewer would read, so it keeps the default floor whatever else the
    delta touches.
    """
    if not paths:
        return 2
    for path in deleted:
        if _is_test_path(Path(path)):
            return 2
    intent_path = f"docs/loom/intent/{change_id}.md"
    change_store = f"docs/loom/{change_id}/"
    evidence_store = "docs/loom/evidence/"
    for path in paths:
        pure = Path(path)
        if pure.is_absolute() or ".." in pure.parts:
            return 2
        parts = {part.casefold() for part in pure.parts}
        name = pure.name.casefold()
        if parts.intersection(_REVIEW_PROTECTED_PARTS) or name in _REVIEW_PROTECTED_NAMES:
            return 2
        if path == intent_path or path.startswith(change_store):
            continue
        if path.startswith(evidence_store):
            continue
        if _is_test_path(pure):
            continue
        if (
            pure.suffix.casefold() in _LOW_RISK_DOC_EXTENSIONS
            and not path.startswith("docs/loom/")
        ):
            continue
        return 2
    return 1


def is_narrow_delta(
    paths: set[str], change_id: str, deleted: frozenset[str] | set[str] = frozenset(),
    executable: frozenset[str] | set[str] = frozenset(),
) -> bool:
    """Return True when the diff is narrow enough to auto-skip the steps in
    ``_NARROW_AUTO_SKIP_STEPS``.

    A narrow delta contains only the intent, plan, evidence and low-risk docs
    (`.md`/`.rst`/`.txt` outside `docs/loom/`) — no production code, no
    protected surface, no interface-surface glob, and **no file anything
    executes**, wherever it sits.

    ``adversarial`` is auto-skipped here as well, and the program test is what
    makes that safe: the justification for skipping it is that the delta
    carries no executed behaviour a probe program could make fail, so a delta
    that carries an executed file — a test, a script, a probe program under
    this change's own store, which `finalize-review` runs as a subprocess —
    is not one the justification covers. A delta that removes a test is not
    narrow either: what it changes is what the repository can still check.

    Narrowness is therefore strictly stronger than reviewer floor 1: every
    narrow delta gets floor 1, but a delta that only adds a test file gets
    floor 1 without being narrow.

    ``executable`` carries the paths a caller has already resolved against the
    tree — `helpers.tree_programs` reads git's 100755 mode and a `#!` first
    line, which is how `evidence/probes/run` says it is a program without
    taking a suffix. The name test here is the cheap half of that same
    question, and a caller with a commit in hand passes the other half in;
    `auto_skipped_steps` always does.
    """
    if any(is_program_path(path) or path in executable for path in paths):
        return False
    return reviewer_floor_for_paths(paths, change_id, deleted) == 1


def committed_branch_delta(
    repo: Path, change_id: str, head_sha: str | None = None
) -> tuple[set[str], set[str], set[str]] | None:
    """The committed branch delta as (all paths, removed, added), or None.

    This is the single path source for every rule that reasons about the
    branch's committed content: the reviewer floor, the auto-skip list, and
    anything else that must agree on the same delta. Working-tree and staged
    edits are deliberately excluded — they are not yet part of the change
    that reviewers and finalize-review will see.

    ``None`` means the delta could not be computed at all, which is not the
    same fact as an empty delta and must not be read as one. A checkout that
    holds only the branch — the ordinary CI fetch — resolves no trunk, so
    every caller has to decide for itself what "cannot tell" means for it.

    Working on the trunk is not that case. There the delta is computable and
    empty by construction, which `branch_base` refuses precisely because it
    would pass every recomputed rule; that stays an empty delta here, so the
    rules keep failing closed on it.
    """
    try:
        selected = head_sha or git_text(repo, "rev-parse", "HEAD")
        # An earlier commit of this branch may have left the trunk before the
        # commit HEAD last synced with, so its own delta starts there.
        base = git_text(repo, "merge-base", branch_base(repo), selected)
        status = git_text(
            repo, "diff", "--name-status", "--no-renames", base, selected
        )
    except (OSError, UsageError):
        current = git_maybe(repo, "rev-parse", "--abbrev-ref", "HEAD") or ""
        if current in TRUNK_BRANCH_NAMES or current == "HEAD":
            return set(), set(), set()
        return None
    paths: set[str] = set()
    removed: set[str] = set()
    added: set[str] = set()
    for line in status.splitlines():
        code, _, name = line.partition("\t")
        name = name.strip()
        if not name or _is_host_plumbing(name):
            continue
        paths.add(name)
        letter = code.strip().upper()[:1]
        if letter == "D":
            removed.add(name)
        elif letter == "A":
            added.add(name)
    return paths, removed, added


def committed_branch_paths(
    repo: Path, change_id: str, head_sha: str | None = None
) -> set[str]:
    """The committed branch-delta paths; empty when the delta cannot be read."""
    delta = committed_branch_delta(repo, change_id, head_sha)
    return delta[0] if delta else set()


def auto_skipped_steps(
    repo: Path, change_id: str, head_sha: str | None = None
) -> set[str]:
    """Steps the committed delta skips with no typed confirmation.

    Recomputed from the delta itself, so finalize-review, the attestation
    validator read the same answer without a
    recorded event to consult.

    That recomputation is the reason an unreadable delta returns the whole
    auto-skip set rather than nothing. The set is not a demand, it is the
    list of steps nobody has to account for; answering "nothing was skipped"
    where the delta cannot be read turns a checkout that lacks the trunk —
    a single-branch CI clone validating an attestation finalize already
    wrote — into a refusal of evidence that was correct when it was made.
    An empty but readable delta is a different fact and stays not narrow.

    That permissive answer is only ever correct for a caller re-reading
    evidence that already exists and is bound to the commit's content, which
    is `attestation.validate_attestation` and nothing else. The caller that
    MAKES the evidence, `finalize-review`, refuses an unreadable delta before
    it ever reaches this function: there, "cannot tell" read as "everything
    is skipped" let a change touching production code finalize with no
    adversarial execution at all.
    """
    delta = committed_branch_delta(repo, change_id, head_sha)
    if delta is None:
        return set(_NARROW_AUTO_SKIP_STEPS)
    paths, removed, _added = delta
    selected = head_sha or git_maybe(repo, "rev-parse", "HEAD") or ""
    executable = tree_programs(repo, selected, paths) if selected else set()
    narrow = is_narrow_delta(paths, change_id, removed, executable)
    return set(_NARROW_AUTO_SKIP_STEPS) if narrow else set()


def acceptance_test_skipped(repo: Path, change_id: str, head: str) -> bool:
    """A committed instruction to skip the acceptance test, or a delta narrow
    enough that the review policy skips it."""
    # Imported here: rule_checks.intake imports this module.
    from loom_checker.rule_checks.intake import prose_lines

    for artifact, section in (("intent", "Constraints"), ("plan", "Risks")):
        text = artifact_text(load_manifest(), artifact, change_id, repo, commit=head) or ""
        _front, sections = parse_document("\n".join(prose_lines(text)))
        if re.search(r"^skipped-by-instruction: acceptance-test \d{4}-\d{2}-\d{2}$",
                     sections.get(section, ""), re.MULTILINE):
            return True
    return "acceptance-test" in auto_skipped_steps(repo, change_id, head)


def required_reviewer_count(
    repo: Path, change_id: str, head_sha: str | None = None
) -> int:
    """Compute the reviewer floor from the selected branch delta, failing closed.

    Unlike the auto-skip list this one fails closed on an unreadable delta:
    the reviewer count is checked against verdicts the attestation itself
    records, so demanding two costs an honest change nothing.
    """
    delta = committed_branch_delta(repo, change_id, head_sha)
    if delta is None:
        return 2
    paths, removed, _added = delta
    floor = reviewer_floor_for_paths(paths, change_id, removed)
    return max(floor, 2) if selected_outside_family(repo, change_id, head_sha) else floor
