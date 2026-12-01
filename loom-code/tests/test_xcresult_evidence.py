"""Native result ingestion through real finalization and later validation."""
import copy
import hashlib
import json
import os
import plistlib
import sys

from test_probe_confirmation_finalize import adversarial, confirmation, probe_repo
from test_selection_finalize import CHANGE, PASSING, commit_all, finalize, git, review_input, validate, written


def test_native_result_bound_to_reviewer_run_and_retained_after_bundle_removal(tmp_path):
    artifact = "checks/Boundary.swift"
    repo = probe_repo(tmp_path, artifact)
    (repo / artifact).write_text("// concern: boundary\nstruct First { func repeated() {} }\nstruct Second { func repeated() {} }\n")
    provenance = "build-run.md"
    (repo / provenance).write_text("Build log: committed checkout built and native-run-1 executed First/repeated().\n")
    commit_all(repo, "native source")
    bundle = tmp_path / "GUI.xcresult"
    bundle.mkdir()
    (bundle / "Info.plist").write_bytes(plistlib.dumps({"rootId": {"hash": "native-run-1"}}))
    summary = {"result": "Passed", "totalTestCount": 2, "passedTests": 2,
               "failedTests": 0, "skippedTests": 0, "expectedFailures": 0,
               "startTime": 10, "finishTime": 11}
    tests = {"testNodes": [{"nodeType": "Unit test bundle", "name": "AppTests", "children": [
        {"nodeType": "Test Case", "name": "Friendly", "nodeIdentifier": "First/repeated()",
         "result": "Passed", "children": [{"nodeType": "Arguments", "name": "1", "result": "Passed"}]},
        {"nodeType": "Test Case", "name": "Friendly", "nodeIdentifier": "Second/repeated()", "result": "Passed"}]}]}
    snapshot = {"schema": "xcresult-0.4.0", "run_id": "native-run-1", "summary": summary, "tests": tests}
    digest = hashlib.sha256(json.dumps(snapshot, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
    bind = confirmation(repo)
    bind["native_run"] = {"run_id": "native-run-1", "snapshot_digest": digest,
        "artifact": artifact, "source_blob": git(repo, "rev-parse", f"HEAD:{artifact}"),
        "build_sha": git(repo, "rev-parse", "HEAD"),
        "target": "AppTests", "test_id": "First/repeated()", "provenance": provenance,
        "provenance_blob": git(repo, "rev-parse", f"HEAD:{provenance}")}
    item = {"command": "native-xcresult", "artifact": artifact,
            "native_result": {"bundle": str(bundle), "target": "AppTests", "test_id": "First/repeated()"},
            "confirmation": bind}
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    runner = bin_dir / "xcrun"
    runner_source = f"#!{sys.executable}\nimport json,sys\nassert sys.argv[5:7] == ['--schema-version', '0.4.0']\nprint(json.dumps({dict(summary=summary, tests=tests)!r}[sys.argv[4]]))\n"
    runner.write_text(runner_source)
    runner.chmod(0o755)
    env = {"PATH": str(bin_dir) + os.pathsep + os.environ["PATH"]}
    for mutation in ("reviewer", "run", "build", "provenance", "target", "missing-info", "malformed",
                     "symbolic-build", "symbolic-review"):
        rejected = copy.deepcopy(item)
        if mutation == "reviewer": rejected["confirmation"]["reviewer"] = "outsider"
        elif mutation == "run": rejected["confirmation"]["native_run"]["run_id"] = "old-run"
        elif mutation == "build": rejected["confirmation"]["native_run"]["build_sha"] = git(repo, "rev-parse", "main")
        elif mutation == "provenance": rejected["confirmation"]["native_run"].pop("provenance")
        elif mutation == "target": rejected["native_result"]["target"] = "OtherTests"
        elif mutation == "missing-info": rejected["native_result"]["bundle"] = str(tmp_path / "absent.xcresult")
        elif mutation == "symbolic-review": rejected["confirmation"]["reviewed_sha"] = "HEAD"
        elif mutation == "symbolic-build": rejected["confirmation"]["native_run"]["build_sha"] = "HEAD"
        else: rejected["native_result"] = None
        result = finalize(repo, review_input(tmp_path, PASSING, [rejected]), env)
        assert result.returncode == 1 and "native" in result.stderr, (mutation, result.stderr)
    for outcome in ("Skipped", "Failed", "Unknown"):
        changed = copy.deepcopy(tests)
        changed["testNodes"][0]["children"][0]["result"] = outcome
        runner.write_text(f"#!{sys.executable}\nimport json,sys\nprint(json.dumps({dict(summary=summary, tests=changed)!r}[sys.argv[4]]))\n")
        result = finalize(repo, review_input(tmp_path, PASSING, [item]), env)
        assert result.returncode == 1 and "did not pass" in result.stderr, result.stderr
    runner.write_text(runner_source)
    result = finalize(repo, review_input(tmp_path, PASSING, [item]), env)
    assert result.returncode == 0, result.stderr
    att = written(repo)
    assert adversarial(att)["evidence"] == "native-xcresult"
    (bundle / "Info.plist").unlink()
    bundle.rmdir()
    kickoff = repo / "docs/loom/KICKOFF-DEFAULTS.md"
    committed_command = kickoff.read_text()
    kickoff.write_text("- package-tests: python3 -m pytest absent-tests — fixture\n")
    assert validate(repo, att) == []
    kickoff.write_text(committed_command)
    for key, value in [("run_id", "old-run"), ("source_blob", "wrong"), ("build_sha", "deadbeef"),
                       ("snapshot_digest", "wrong"), ("provenance", "")]:
        forged = copy.deepcopy(att)
        adversarial(forged)["confirmation"]["native_run"][key] = value
        assert validate(repo, forged), key
    for mutation in ("skipped", "failed", "zero", "target", "incomplete", "unknown"):
        forged = copy.deepcopy(att)
        execution = adversarial(forged)
        native = execution["native_result"]
        if mutation == "target": native["target"] = "OtherTests"
        elif mutation == "unknown": native["snapshot"]["schema"] = "future"
        elif mutation == "incomplete": del native["snapshot"]["summary"]["finishTime"]
        elif mutation == "zero": native["snapshot"]["summary"]["totalTestCount"] = 0
        else: native["snapshot"]["tests"]["testNodes"][0]["children"][0]["result"] = mutation.title()
        native["snapshot_digest"] = hashlib.sha256(json.dumps(native["snapshot"], sort_keys=True, separators=(",", ":")).encode()).hexdigest()
        execution["confirmation"]["native_run"]["snapshot_digest"] = native["snapshot_digest"]
        assert validate(repo, forged), mutation
    # Native outcomes do not waive the supported package collector's membership rule.
    (repo / f"docs/loom/{CHANGE}/attestation.json").unlink()
    bundle.mkdir()
    (bundle / "Info.plist").write_bytes(plistlib.dumps({"rootId": {"hash": "native-run-1"}}))
    (repo / "docs/loom/KICKOFF-DEFAULTS.md").write_text("- package-tests: python3 -m pytest tests — fixture\n")
    (repo / "tests").mkdir()
    (repo / "tests/test_other.py").write_text("def test_other(): pass\n")
    commit_all(repo, "supported collector excludes native artifact")
    bind["reviewed_sha"] = git(repo, "rev-parse", "HEAD")
    bind["native_run"]["build_sha"] = bind["reviewed_sha"]
    result = finalize(repo, review_input(tmp_path, PASSING, [item]), env)
    assert result.returncode == 1 and "package suite already runs" in result.stderr, result.stderr
    (repo / "tests/conftest.py").write_text("raise RuntimeError('collector unavailable')\n")
    commit_all(repo, "supported collector errors")
    bind["reviewed_sha"] = git(repo, "rev-parse", "HEAD")
    bind["native_run"]["build_sha"] = bind["reviewed_sha"]
    result = finalize(repo, review_input(tmp_path, PASSING, [item]), env)
    assert result.returncode == 1 and "collection unavailable" in result.stderr, result.stderr
