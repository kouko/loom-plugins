"""`package-tests`: the checker runs the declared package suite itself and,
on a clean pass, records the run so finalize-review can reuse it.

The record lives under the Git common directory, keyed by the functional
content digest, and carries an HMAC-SHA256 under a local key. Ceiling: the
MAC resists an edited or handwritten record, not a forger who reads the key;
that is the same trust level as the generated attestation. Upgrade path: a
key held outside the checkout's reach (an OS keychain or a signing service).
"""
from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
import hashlib
import hmac
import json
import os
import re
import secrets
import subprocess
import sys

from loom_checker.attestation import _command_digest
from loom_checker.digest import functional_content_digest
from loom_checker.helpers import UsageError
from loom_checker.helpers import dirty_tree_reason
from loom_checker.helpers import git_text
from loom_checker.helpers import load_manifest
from loom_checker.helpers import repo_root
from loom_checker.helpers import report
from loom_checker.probes import NO_PACKAGE_TESTS
from loom_checker.probes import declared_test_timeout, timed_out_message
from loom_checker.probes import argv_for
from loom_checker.probes import declared_test_command


RUNS_DIRECTORY = Path("loom") / "suite-runs"
KEY_FILE = Path("loom") / "suite-run.key"
KEY_BYTES = 32


def cmd_package_tests(args: list[str], out=sys.stdout, err=sys.stderr) -> int:
    """Run the declared package suite and record a clean pass."""
    if len(args) != 1:
        raise UsageError("package-tests needs exactly one change-id.")
    repo = repo_root(Path.cwd())
    return report(_run_and_record(repo, args[0], out, err), err)


def matching_suite_run(repo: Path, change_id: str, head_sha: str, command: str) -> dict | None:
    """The checker's passing record for `head_sha`'s functional content and
    exactly `command`, or None when there is none or it does not verify."""
    digest = functional_content_digest(repo, head_sha, change_id, load_manifest())
    key = _read_key(repo)
    if digest is None or key is None:
        return None
    try:
        record = json.loads((_common_dir(repo) / RUNS_DIRECTORY / f"{digest}.json").read_text(encoding="utf-8"))
    except (OSError, ValueError, UsageError):
        return None
    if (not isinstance(record, dict) or not isinstance(record.get("mac"), str)
            or not re.fullmatch(r"[0-9a-f]{64}", record["mac"])):
        return None
    if not hmac.compare_digest(record["mac"], _mac(key, record)):
        return None
    if (record.get("content_digest") != digest or record.get("command") != command
            or record.get("command_digest") != _command_digest(command)
            or record.get("result") != "pass"):
        return None
    return record


def _run_and_record(repo: Path, change_id: str, out, err) -> list[tuple[str, str]]:
    dirty = dirty_tree_reason(repo)
    if dirty:
        raise UsageError(f"package-tests needs a clean working tree: {dirty}")
    head_sha = git_text(repo, "rev-parse", "HEAD")
    command, source = declared_test_command(repo)
    if command is None or command.strip().lower() == NO_PACKAGE_TESTS:
        return [("package-tests.command", f"no executable package command ({source})")]
    digest = functional_content_digest(repo, head_sha, change_id, load_manifest())
    if digest is None:
        return [("package-tests.digest", "cannot compute functional content digest")]
    try:
        timeout = declared_test_timeout(repo)
    except ValueError as exc:
        return [("package-tests.timeout", str(exc))]
    _progress(err, "started")
    try:
        completed = subprocess.run(
            argv_for(command), cwd=str(repo), stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT, text=True, timeout=timeout,
        )
    except subprocess.TimeoutExpired as exc:
        _progress(err, "failed")
        return [("package-tests.run", timed_out_message(command, exc.timeout))]
    except (ValueError, OSError) as exc:
        _progress(err, "failed")
        return [("package-tests.run", f"execution failed: {exc}")]
    if completed.returncode != 0:
        _progress(err, "failed")
        detail = (completed.stdout or "").strip()
        suffix = f"\n{detail[-4000:]}" if detail else ""
        return [("package-tests.run", f"`{command}` exited {completed.returncode}{suffix}")]
    if git_text(repo, "rev-parse", "HEAD") != head_sha:
        return [("package-tests.stable-tree", "HEAD moved during the package suite; no record written")]
    if git_text(repo, "status", "--porcelain"):
        return [("package-tests.stable-tree", "working tree changed during the package suite; no record written")]
    _progress(err, "passed")
    path = _write_record(repo, {
        "change_id": change_id, "content_digest": digest, "head_sha": head_sha,
        "command": command, "command_digest": _command_digest(command),
        "result": "pass", "ran_at": datetime.now(timezone.utc).isoformat(),
    })
    out.write(f"package-tests: passed; recorded {path}\n")
    return []


def _progress(err, state: str) -> None:
    try:
        err.write(f"package-tests: {state}\n")
        err.flush()
    except OSError:
        pass


def _common_dir(repo: Path) -> Path:
    common = Path(git_text(repo, "rev-parse", "--git-common-dir"))
    return common if common.is_absolute() else repo / common


def _mac(key: bytes, record: dict) -> str:
    body = {name: value for name, value in record.items() if name != "mac"}
    canonical = json.dumps(body, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hmac.new(key, canonical, hashlib.sha256).hexdigest()


def _read_key(repo: Path) -> bytes | None:
    try:
        key = (_common_dir(repo) / KEY_FILE).read_bytes()
    except (OSError, UsageError):
        return None
    return key if len(key) == KEY_BYTES else None


def _key_for_writing(repo: Path) -> bytes:
    path = _common_dir(repo) / KEY_FILE
    path.parent.mkdir(parents=True, exist_ok=True)
    try:
        descriptor = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    except FileExistsError:
        key = _read_key(repo)
        if key is None:
            raise UsageError(f"suite-run key {path} is unreadable or malformed.")
        return key
    key = secrets.token_bytes(KEY_BYTES)
    with os.fdopen(descriptor, "wb") as handle:
        handle.write(key)
    return key


def _write_record(repo: Path, record: dict) -> Path:
    key = _key_for_writing(repo)
    directory = _common_dir(repo) / RUNS_DIRECTORY
    directory.mkdir(parents=True, exist_ok=True)
    path = directory / f"{record['content_digest']}.json"
    staging = path.with_suffix(".json.tmp")
    staging.write_text(json.dumps(dict(record, mac=_mac(key, record)), sort_keys=True) + "\n",
                       encoding="utf-8")
    os.replace(staging, path)
    return path
