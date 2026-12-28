"""Adversarial probes against W0-01 (artifact charter rows in the contract
manifest, rendered by `loom_checker.py charter`), written BEFORE W0-01
exists per the adversary-first dispatch order.

Targets (not yet implemented at commit time -- W0-01 is the RED->GREEN task):
* `artifacts.<name>.charter` keys (`answers`, `readers`, `must`, `must_not`,
  `signoff`, `edits_after`) in `loom-code/contract/manifest.yaml`.
* the four new artifact entries `acceptance-test-report`, `memory`,
  `kickoff-defaults`, `dispatch`.
* a `charter` sub-command on `loom_checker.py` that renders the markdown
  table and exits non-zero with one `BLOCK contract.charter-complete: ...`
  line per incomplete row.
* rule id `contract.charter-complete` appearing in `--list-rules`.
* `.codex/hooks/contract/manifest.yaml` staying a byte-for-byte mirror of
  `loom-code/contract/manifest.yaml` after the charter keys land.

No mutation/fuzz tool is declared for this repo (loom-code has none in its
KICKOFF-DEFAULTS or pyproject config), so this file is the required >=3
executable abuse/boundary cases -- it has more. Every scenario except the
mirror-equality check builds its own tmp_path copy of the manifest; the
real committed manifest is never edited by this file.

Each test's docstring records `Attack:` / `Expected (after W0-01):` /
`Observed (before W0-01, at this commit)`, the last filled in from an
actual run, per the adversary contract's ban on cases that only ran in
the adversary's head.
"""
from __future__ import annotations

import copy
import subprocess
import sys
from pathlib import Path

import pytest
import yaml

REPO_ROOT = Path(__file__).resolve().parents[2]
CHECKER = REPO_ROOT / "loom-code" / "scripts" / "loom_checker.py"
REAL_MANIFEST = REPO_ROOT / "loom-code" / "contract" / "manifest.yaml"
CODEX_MIRROR_MANIFEST = REPO_ROOT / ".codex" / "hooks" / "contract" / "manifest.yaml"

NEW_ARTIFACTS = {
    "acceptance-test-report": {"path": "docs/loom/<change-id>/acceptance-test-report.md"},
    # `memory` was retired from this contract by REQ-24 of
    # 2026-09-10-okf-compatible-loom-memory (the repository memory store
    # is now owned solely by the independent `loom-memory` plugin); this
    # probe file only needs a placeholder row to exercise the generic
    # charter-validation machinery, so it uses a synthetic name that
    # cannot be mistaken for a production artifact.
    "sample-row": {"path": "docs/loom/<change-id>/sample-row.md"},
    "kickoff-defaults": {"path": "docs/loom/KICKOFF-DEFAULTS.md"},
}

ALL_ROWS = [
    "intent", "spec", "plan", "attestation",
    "acceptance-test-report", "sample-row", "kickoff-defaults",
]


def _valid_row(name: str, goes_to: str) -> dict:
    return {
        "answers": f"who reads the {name} artifact and why",
        "readers": ["reviewer"],
        "must": ["decision"],
        "must_not": [{"kind": "code", "goes_to": goes_to}],
        "signoff": "closing-review",
        "edits_after": [{"id": f"{name}-fix-round-lands", "text": "a fix round lands"}],
    }


def _load_real_manifest() -> dict:
    return yaml.safe_load(REAL_MANIFEST.read_text(encoding="utf-8"))


def _manifest_with_charter(tmp_path: Path, mutate=None, omit_row: str | None = None) -> Path:
    """A tmp copy of the real manifest with the four new artifact entries
    added and a valid `charter:` block stamped on all eight rows, then
    `mutate(data)` applied (in place) if given. `omit_row` drops the
    `charter:` key from that one row entirely (empty-charter probe)."""
    data = copy.deepcopy(_load_real_manifest())
    for name, extra in NEW_ARTIFACTS.items():
        data["artifacts"][name] = dict(extra)
    for name in ALL_ROWS:
        goes_to = "plan" if name == "attestation" else "attestation"
        data["artifacts"][name]["charter"] = _valid_row(name, goes_to)
    if omit_row:
        del data["artifacts"][omit_row]["charter"]
    if mutate:
        mutate(data)
    out = tmp_path / "manifest.yaml"
    out.write_text(yaml.safe_dump(data, sort_keys=False, allow_unicode=True), encoding="utf-8")
    return out


def run_charter(manifest_path: Path) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(CHECKER), "charter", "--manifest", str(manifest_path)],
        capture_output=True, text=True, cwd=str(REPO_ROOT),
    )


def blocked_rules(result: subprocess.CompletedProcess) -> set[str]:
    return {
        line.split(":", 1)[0].removeprefix("BLOCK ").strip()
        for line in result.stderr.splitlines()
        if line.startswith("BLOCK ")
    }


# --- 1. empty `must` -----------------------------------------------------

def test_charter_row_with_empty_must_blocked(tmp_path):
    """Attack: a row's `must` list is emptied ([]).
    Expected (after W0-01): exit non-zero, one BLOCK contract.charter-complete
    line naming `spec.must`.
    Observed (before W0-01, at this commit): `charter` is not a known
    sub-command yet -- `main` raises UsageError and exits 2 with
    "unknown sub-command 'charter'." on stderr, never a BLOCK line."""
    def mutate(data):
        data["artifacts"]["spec"]["charter"]["must"] = []

    manifest = _manifest_with_charter(tmp_path, mutate=mutate)
    result = run_charter(manifest)
    assert result.returncode != 0
    assert "contract.charter-complete" in blocked_rules(result)
    assert "spec.must" in result.stderr


# --- 2. must_not entry lacking goes_to ------------------------------------

def test_charter_row_must_not_missing_goes_to_blocked(tmp_path):
    """Attack: a `must_not` entry carries `kind` but no `goes_to`.
    Expected (after W0-01): BLOCK contract.charter-complete naming
    `plan.must_not`.
    Observed (before W0-01): unknown sub-command, exit 2, no BLOCK line."""
    def mutate(data):
        data["artifacts"]["plan"]["charter"]["must_not"] = [{"kind": "code"}]

    manifest = _manifest_with_charter(tmp_path, mutate=mutate)
    result = run_charter(manifest)
    assert result.returncode != 0
    assert "contract.charter-complete" in blocked_rules(result)
    assert "plan.must_not" in result.stderr


# --- 3. goes_to naming an artifact absent from the table -------------------

def test_charter_row_goes_to_unknown_artifact_blocked(tmp_path):
    """Attack: `goes_to: nonexistent-artifact`, a name absent from the
    eight-row table.
    Expected (after W0-01): BLOCK contract.charter-complete naming
    `sample-row.must_not` (or the offending goes_to value).
    Observed (before W0-01): unknown sub-command, exit 2, no BLOCK line."""
    def mutate(data):
        data["artifacts"]["sample-row"]["charter"]["must_not"] = [
            {"kind": "code", "goes_to": "nonexistent-artifact"}
        ]

    manifest = _manifest_with_charter(tmp_path, mutate=mutate)
    result = run_charter(manifest)
    assert result.returncode != 0
    assert "contract.charter-complete" in blocked_rules(result)


# --- 3b. goes_to naming itself ---------------------------------------------

def test_charter_row_goes_to_self_blocked(tmp_path):
    """Attack: `goes_to` names the row's own artifact -- a self-loop that
    passes a naive 'names another artifact in the table' membership check
    but violates 'goes to ANOTHER artifact'.
    Expected (after W0-01): BLOCK contract.charter-complete naming
    `attestation.must_not` (self-reference rejected).
    Observed (before W0-01): unknown sub-command, exit 2, no BLOCK line."""
    def mutate(data):
        data["artifacts"]["attestation"]["charter"]["must_not"] = [
            {"kind": "code", "goes_to": "attestation"}
        ]

    manifest = _manifest_with_charter(tmp_path, mutate=mutate)
    result = run_charter(manifest)
    assert result.returncode != 0
    assert "contract.charter-complete" in blocked_rules(result)


# --- 4. signoff naming an unknown station ----------------------------------

def test_charter_row_signoff_unknown_station_blocked(tmp_path):
    """Attack: `signoff: not-a-real-station`, absent from `stations:`.
    Expected (after W0-01): BLOCK contract.charter-complete naming
    `kickoff-defaults.signoff`.
    Observed (before W0-01): unknown sub-command, exit 2, no BLOCK line."""
    def mutate(data):
        data["artifacts"]["kickoff-defaults"]["charter"]["signoff"] = "not-a-real-station"

    manifest = _manifest_with_charter(tmp_path, mutate=mutate)
    result = run_charter(manifest)
    assert result.returncode != 0
    assert "contract.charter-complete" in blocked_rules(result)
    assert "kickoff-defaults.signoff" in result.stderr


# --- 5. an artifact with no charter key at all -----------------------------

def test_charter_row_missing_entirely_blocked(tmp_path):
    """Attack: `intent` gets no `charter:` key at all (as if W0-01 forgot
    a row, or an older manifest is fed in unmigrated).
    Expected (after W0-01): BLOCK contract.charter-complete naming `intent`
    (whole row missing, not one column).
    Observed (before W0-01): unknown sub-command, exit 2, no BLOCK line."""
    manifest = _manifest_with_charter(tmp_path, omit_row="intent")
    result = run_charter(manifest)
    assert result.returncode != 0
    assert "contract.charter-complete" in blocked_rules(result)
    assert "intent" in result.stderr


# --- 6. a complete manifest, one row carrying CJK, an emoji and long text ---

def test_charter_command_renders_complete_rows_on_valid_manifest(tmp_path):
    """Every artifact gets one table row with no empty column, and a very
    long non-ASCII `answers` value is rendered whole."""
    answers = "配置與稽核 🔥 " * 625 + "非ASCII結尾"

    def mutate(data):
        data["artifacts"]["plan"]["charter"]["answers"] = answers

    manifest = _manifest_with_charter(tmp_path, mutate=mutate)
    artifacts = yaml.safe_load(manifest.read_text(encoding="utf-8"))["artifacts"]
    result = run_charter(manifest)
    assert result.returncode == 0, result.stderr
    assert answers in result.stdout
    rows = [[col.strip() for col in line.strip("|").split("|")]
            for line in result.stdout.splitlines() if line.startswith("|")][2:]
    assert len(rows) == len(artifacts)
    assert all(len(row) >= 5 and all(row) for row in rows), rows


if __name__ == "__main__":
    sys.exit(pytest.main([__file__, "-q"]))
