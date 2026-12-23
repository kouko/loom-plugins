"""Wave-end:1 checkpoint adversary probes for
`loom-code/scripts/coldread_role_split.py` (W1-01..W1-03).

Written after the module and its own package tests
(`loom-code/scripts/test_coldread_role_split.py`) and after the two
earlier adversary probe files in this same directory
(`test_abuse_coldread_scoring.py`, `test_abuse_coldread_runner.py`).
Every case here targets a state none of those three files exercised:
reverse item order, article/possessive label forms, and a resume body
that itself contains the `# command:` header sentinel.

`subprocess.run` and `shutil.which` are monkeypatched throughout; no
case calls the real `claude` binary.
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

import pytest


def _find_repo_root(start: Path) -> Path:
    """Walk upward from `start` until a directory containing docs/loom is found."""
    current = start.resolve()
    for candidate in [current, *current.parents]:
        if (candidate / "docs" / "loom").is_dir():
            return candidate
    raise RuntimeError(f"could not locate repo root (docs/loom) above {start}")


REPO_ROOT = _find_repo_root(Path(__file__).parent)
SCRIPTS_DIR = REPO_ROOT / "loom-code" / "scripts"

sys.path.insert(0, str(SCRIPTS_DIR))

import coldread_role_split as module  # noqa: E402  (import after sys.path mutation, by design)

parse_response = module.parse_response
main = module.main


def _write_contract(tmp_path: Path, text: str = "a small contract", name: str = "contract.md") -> Path:
    path = tmp_path / name
    path.write_text(text, encoding="utf-8")
    return path


def _write_fixture(tmp_path: Path, items: list, name: str = "fixture.json") -> Path:
    path = tmp_path / name
    path.write_text(json.dumps({"items": items, "source": "wave1-abuse"}), encoding="utf-8")
    return path


def _canned_stdout() -> str:
    return "1. mine -- x\n2. other -- y\n3. implementer -- z"


def _base_argv(contract: Path, fixture: Path, out: Path, runs: str = "1", role: str = "reviewer") -> list:
    return [
        "--contract", str(contract),
        "--fixture", str(fixture),
        "--role", role,
        "--runs", runs,
        "--out", str(out),
    ]


# ---------------------------------------------------------------------------
# 6. Reverse item order in the response transcript
# ---------------------------------------------------------------------------


def test_parse_response_items_in_reverse_order_still_parse_correctly():
    """All eight items answered in descending order (8 down to 1) must
    parse identically to ascending order -- parse_response iterates lines,
    not item numbers, so declaration order in the transcript must not
    matter."""
    lines = [f"{n}. mine -- reason {n}" for n in range(8, 0, -1)]
    text = "\n".join(lines)
    result = parse_response(text, 8)
    assert result == {n: "mine" for n in range(1, 9)}


# ---------------------------------------------------------------------------
# 7. Article/possessive label decoration the pinned format does not use
# ---------------------------------------------------------------------------


def test_parse_response_article_prefixed_label_is_unparsed_not_crash():
    """`8. the implementer's -- reason` (an article before the label, as a
    model might paraphrase instead of using the pinned
    `<n>. mine|other|implementer` form) must not crash and must not be
    silently miscounted as a valid label -- the leading "the " is not
    markdown noise the regex tolerates, so this is correctly "unparsed"."""
    result = parse_response("8. the implementer's -- reason", 8)
    assert result[8] == "unparsed"


def test_parse_response_bare_possessive_label_without_article_parses():
    """`8. other's -- reason` (no article, just the label token with a
    trailing possessive) must parse to the base label "other" -- this is
    the possessive form the regex is documented to tolerate, as opposed to
    the article-prefixed form above which it must not."""
    result = parse_response("8. other's -- reason", 8)
    assert result[8] == "other"


# ---------------------------------------------------------------------------
# 8. Resume: body containing the literal `# command:` header sentinel
# ---------------------------------------------------------------------------


def test_main_resume_body_containing_header_sentinel_still_splits_correctly():
    """A run file whose *body* itself contains a blank line followed by
    text starting with `# command:` (mimicking the header) must still be
    read back whole on `--resume`: `text.split("\\n\\n", 1)` splits only on
    the FIRST blank line, so everything after it -- sentinel lookalike
    included -- belongs to the body and must survive intact.

    wave-end:1-03 follow-up: `--resume` now validates the resumed
    header's contract/fixture/prompt hashes, run/N and model against the
    current invocation, so the hand-written run file must carry the full
    valid header (computed the same way the module computes it) instead
    of the pre-fix minimal one -- otherwise validation rejects it before
    the body-split behaviour under test is ever exercised."""
    tmp_path = Path(pytest.importorskip("tempfile").mkdtemp())
    out = tmp_path / "out"
    out.mkdir()

    contract = _write_contract(tmp_path)
    fixture_path = _write_fixture(tmp_path, [{"n": 1, "text": "a", "expected": "reviewer"}])
    contract_hash = hashlib.sha256(contract.read_bytes()).hexdigest()
    fixture_bytes = fixture_path.read_bytes()
    fixture_hash = hashlib.sha256(fixture_bytes).hexdigest()
    fixture_json = json.loads(fixture_bytes.decode("utf-8"))
    prompt = module.build_prompt(contract.read_text(encoding="utf-8"), fixture_json, "reviewer")
    prompt_hash = hashlib.sha256(prompt.encode("utf-8")).hexdigest()

    body = (
        "1. mine -- first paragraph\n\n"
        "# command: this looks like a header but is body content\n\n"
        "trailing body text"
    )
    header = "\n".join(
        [
            f"# command: claude -p --model sonnet --output-format text  (prompt on stdin, sha256 {prompt_hash})",
            f"# contract: {contract} sha256 {contract_hash}",
            f"# fixture: {fixture_path} sha256 {fixture_hash}",
            "# run: 1 of 1",
            "# model: sonnet",
            f"# prompt-sha256: {prompt_hash}",
        ]
    )
    (out / "run-1.txt").write_text(header + "\n\n" + body, encoding="utf-8")

    def fake_run(argv, **kwargs):
        raise AssertionError("must not run — this item is resumed from disk")

    module_which = module.shutil.which
    module_run = module.subprocess.run
    module.shutil.which = lambda name: "/usr/bin/claude"
    module.subprocess.run = fake_run
    try:
        rc = main(_base_argv(contract, fixture_path, out, runs="1") + ["--resume"])
        assert rc == 0
        summary = json.loads((out / "summary.json").read_text(encoding="utf-8"))
        assert summary["items"]["1"]["counts"] == {"mine": 1}
        assert summary["items"]["1"]["wrong"] == 0
    finally:
        module.shutil.which = module_which
        module.subprocess.run = module_run


if __name__ == "__main__":
    raise SystemExit(pytest.main([__file__, "-v"]))
