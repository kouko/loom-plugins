"""Bounded xcresulttool 0.4.0 ingestion; source/build provenance is reviewer-owned."""
from pathlib import Path
import hashlib
import json
import math
import plistlib
import re
import subprocess

from loom_checker.digest import functional_content_digest
from loom_checker.helpers import git_maybe


def snapshot_digest(snapshot: dict) -> str:
    return hashlib.sha256(json.dumps(snapshot, sort_keys=True, separators=(",", ":"),
                                     allow_nan=False).encode()).hexdigest()


def acquire_native_result(selection: dict) -> dict:
    """Read completed GUI or CLI bundles through the same version-pinned tool."""
    if not isinstance(selection, dict) or set(selection) != {"bundle", "target", "test_id"}:
        raise ValueError("native_result needs bundle, target and test_id")
    bundle = Path(selection["bundle"])
    with (bundle / "Info.plist").open("rb") as handle:
        run_id = plistlib.load(handle)["rootId"]["hash"]
    data = {}
    for kind in ("summary", "tests"):
        completed = subprocess.run(["xcrun", "xcresulttool", "get", "test-results", kind,
                                    "--schema-version", "0.4.0", "--path", str(bundle)],
                                   capture_output=True, text=True, timeout=60, check=True)
        data[kind] = json.loads(completed.stdout)
    snapshot = {"schema": "xcresult-0.4.0", "run_id": run_id, **data}
    return {**selection, "snapshot": snapshot, "snapshot_digest": snapshot_digest(snapshot)}


def native_result_failure(repo: Path, revision: str, change_id: str, manifest: dict,
                          artifact: str, native: dict, confirmation: dict,
                          reviewers: set[str]) -> str | None:
    """Recheck retained outcomes and the reviewer's run-specific source/build proof.

    The snapshot survives DerivedData deletion. Hashes detect mismatches, not a
    dishonest reviewer or forged build log. No Swift semantic parser is implied.
    """
    try:
        if not isinstance(native, dict) or set(native) != {"bundle", "target", "test_id", "snapshot", "snapshot_digest"}:
            raise ValueError("incomplete native result")
        if any(not isinstance(native[key], str) or not native[key].strip()
               for key in ("bundle", "target", "test_id")):
            raise ValueError("native result needs a bundle and target-qualified test identity")
        snapshot = native["snapshot"]
        if (set(snapshot) != {"schema", "run_id", "summary", "tests"}
                or snapshot["schema"] != "xcresult-0.4.0"
                or not isinstance(snapshot["run_id"], str) or not snapshot["run_id"]
                or snapshot_digest(snapshot) != native["snapshot_digest"]):
            raise ValueError("unknown or changed native snapshot")
        summary = snapshot["summary"]
        counts = [summary[key] for key in ("totalTestCount", "passedTests", "failedTests", "skippedTests", "expectedFailures")]
        if (any(type(value) is not int or value < 0 for value in counts)
                or summary["result"] != "Passed" or counts[0] < 1 or counts[1] < 1
                or counts[2] or counts[4] or sum(counts[1:]) != counts[0]
                or any(type(summary[key]) not in (int, float) or not math.isfinite(summary[key])
                       for key in ("startTime", "finishTime"))
                or summary["finishTime"] <= summary["startTime"]):
            raise ValueError("native run is not complete and passing")
        matches = []

        def walk(nodes, target=None):
            if not isinstance(nodes, list):
                raise ValueError("malformed native test nodes")
            for node in nodes:
                if not isinstance(node, dict):
                    raise ValueError("malformed native test node")
                current = node.get("name") if node.get("nodeType") in {"Unit test bundle", "UI test bundle"} else target
                if (current == native["target"] and node.get("nodeType") == "Test Case"
                        and node.get("nodeIdentifier") == native["test_id"]):
                    matches.append(node)
                walk(node.get("children", []), current)

        def passing(node):
            return node.get("result") == "Passed" and all(passing(child) for child in node.get("children", []))

        walk(snapshot["tests"]["testNodes"])
        if not matches or not all(passing(node) for node in matches):
            raise ValueError("selected native target/test did not pass")
        if (not isinstance(confirmation, dict)
                or any(not isinstance(confirmation.get(key), str) or not confirmation[key].strip()
                       for key in ("reviewer", "reviewed_sha", "quote"))
                or confirmation.get("reviewer") not in reviewers):
            raise ValueError("native result needs this round's reviewer")
        binding = confirmation["native_run"]
        if any(not isinstance(sha, str) or not re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", sha)
               for sha in (confirmation["reviewed_sha"], binding["build_sha"])):
            raise ValueError("native revisions need full immutable commit hashes")
        expected = functional_content_digest(repo, revision, change_id, manifest)
        if expected is None:
            raise ValueError("native functional content cannot be computed")
        for key in ("reviewed_sha",):
            if functional_content_digest(repo, confirmation[key], change_id, manifest) != expected:
                raise ValueError("native reviewer confirmed other functional content")
        if (binding["run_id"] != snapshot["run_id"]
                or binding["snapshot_digest"] != native["snapshot_digest"]
                or binding["artifact"] != artifact
                or binding["target"] != native["target"] or binding["test_id"] != native["test_id"]
                or not isinstance(binding["source_blob"], str) or not binding["source_blob"]
                or not git_maybe(repo, "rev-parse", "--verify", binding["build_sha"] + "^{commit}")
                or functional_content_digest(repo, binding["build_sha"], change_id, manifest) != expected
                or binding["source_blob"] != git_maybe(repo, "rev-parse", f"{binding['build_sha']}:{artifact}")):
            raise ValueError("native run/source/build binding does not match")
        provenance = binding["provenance"]
        if (not isinstance(provenance, str) or not provenance or Path(provenance).is_absolute()
                or any(part in {"", ".", ".."} for part in provenance.split("/"))
                or not git_maybe(repo, "show", f"{revision}:{provenance}")
                or binding["provenance_blob"] != git_maybe(repo, "rev-parse", f"{revision}:{provenance}")):
            raise ValueError("native run needs committed provenance and its blob")
    except (KeyError, TypeError, ValueError, OverflowError, RecursionError) as exc:
        return f"native xcresult evidence refused: {exc}"
    return None
