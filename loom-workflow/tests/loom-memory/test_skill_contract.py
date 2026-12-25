# concern: operation extraction can lose bounded reads, exclusion priority, approval or cross-operation resource routes.
"""Mechanical contract tests over the shipped `loom-memory` skill text.

These tests assert against the actual prose the skill ships (`SKILL.md` and
its `references/*.md`), never against a claim about it — per
`loom-code:implementer`'s baseline, prose is tested the same way code is:
observe the assertion fail against the not-yet-written files, then write the
files to make it pass.

Structural note: everything here is a text/filesystem check. No LLM
judgement is involved — the skill's actual triggering and step-following
behavior is a `skill-dev-toolkit:dogfood-skill-testing` concern, out of
scope for this task.
"""

from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
import shutil
import pytest
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parents[2] / "skills" / "loom-memory"
REPO_ROOT = SKILL_DIR.parents[2]
sys.path.insert(0, str(REPO_ROOT / "loom-code/scripts"))
from prose_pin import affirms  # noqa: E402
SKILL_MD = SKILL_DIR / "SKILL.md"
REFERENCES_DIR = SKILL_DIR / "references"
OKF_PROFILE = REFERENCES_DIR / "okf-profile.md"
OPERATIONS = REFERENCES_DIR / "operations.md"

OPERATIONS_NAMES = ["Recall", "Record", "Reconcile", "Retire"]

DESCRIPTION_BUDGET_CHARS = 1536
WORD_HARD_CAP = 4500  # ~6,000 tokens, matching scripts/check-skill-structure.py's proxy


def _read(path: Path) -> str:
    assert path.is_file(), f"expected file at {path}"
    return path.read_text(encoding="utf-8")


def _skill_md_text() -> str:
    return _read(SKILL_MD)


def _operation(name: str) -> str:
    return _section(_read(REFERENCES_DIR / f"{name.lower()}.md"), name)


def _all_skill_text() -> str:
    parts = [_read(SKILL_MD)]
    if REFERENCES_DIR.is_dir():
        for md in sorted(REFERENCES_DIR.glob("*.md")):
            parts.append(_read(md))
    return "\n".join(parts)


def _frontmatter_description(text: str) -> str:
    """Extract the YAML-ish `description:` block value from SKILL.md frontmatter."""
    lines = text.splitlines()
    assert lines and lines[0].strip() == "---", "SKILL.md must open with a frontmatter block"
    end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    block = lines[1:end]
    # description may be a scalar `description: text` or a block scalar `description: |`
    for idx, line in enumerate(block):
        if line.startswith("description:"):
            rest = line[len("description:") :].strip()
            if rest and rest != "|" and rest != ">":
                return rest
            # block scalar — collect following indented lines
            collected: list[str] = []
            for cont in block[idx + 1 :]:
                if cont.startswith((" ", "\t")) and cont.strip():
                    collected.append(cont.strip())
                elif not cont.strip():
                    continue
                else:
                    break
            return " ".join(collected)
    raise AssertionError("no 'description:' key found in SKILL.md frontmatter")


def _section(text: str, heading_name: str) -> str:
    """Return the body of a `##`/`###` heading matching `heading_name` up to
    the next heading of the same or shallower level."""
    pattern = re.compile(
        rf"^(#{{2,3}})\s+{re.escape(heading_name)}\s*$", re.MULTILINE
    )
    match = pattern.search(text)
    assert match, f"no heading named {heading_name!r} found"
    level = len(match.group(1))
    start = match.end()
    next_heading = re.compile(rf"^#{{1,{level}}}\s+\S", re.MULTILINE)
    later = next_heading.search(text, pos=start)
    end = later.start() if later else len(text)
    return text[start:end]


# ---------------------------------------------------------------------------
# Acceptance A3 positive: four-operations-contract
# ---------------------------------------------------------------------------


def test_four_operations_contract() -> None:
    text = _skill_md_text()
    for name in OPERATIONS_NAMES:
        assert f"`references/{name.lower()}.md`" in text
        section = _section(_read(REFERENCES_DIR / f"{name.lower()}.md"), name)
        assert re.search(r"^\d+\.\s", section, re.MULTILINE), (
            f"{name} section must enumerate concrete steps"
        )


# ---------------------------------------------------------------------------
# REQ-4: passive activation only, no fixed-station mandatory invocation
# ---------------------------------------------------------------------------


def test_no_fixed_station_mandatory_invocation() -> None:
    text = _skill_md_text()
    lowered = text.lower()
    assert "mandatory" not in lowered, "no station coupling may be phrased as mandatory"
    forbidden_station_names = {
        "loom-code:write-plan",
        "loom-code:build",
        "loom-code:closing-review",
        "loom-code:ship",
        "loom-code:maintain",
        "loom-design:capture-intent",
        "loom-design:write-spec",
        "loom-design:design-system",
        "loom-design:product-principles",
    }
    for name in forbidden_station_names:
        assert name not in lowered, f"skill text must not couple to station {name!r}"


# ---------------------------------------------------------------------------
# REQ-21: no host-specific path or private API
# ---------------------------------------------------------------------------


def test_no_host_specific_path_or_private_api() -> None:
    """REQ-21 forbids a HOST-SPECIFIC path or private API — not the portable
    `${CLAUDE_PLUGIN_ROOT}` load-time textual substitution every sibling
    skill uses (e.g. `loom-code/skills/write-plan/SKILL.md`). That token
    is permitted here precisely because it is paired with a plain-language
    restatement (see `test_no_bare_repo_root_relative_script_path` below,
    which is what actually stops the non-portable form from coming back)."""
    text = _all_skill_text()
    forbidden_substrings = [
        ".claude-plugin",
        ".codex-plugin",
        "/Users/",
    ]
    for token in forbidden_substrings:
        assert token not in text, f"skill text must not depend on host-specific token {token!r}"
    assert not re.search(r"/home/[A-Za-z0-9_.-]+", text), (
        "skill text must not depend on an absolute home-directory path"
    )


def test_no_bare_repo_root_relative_script_path() -> None:
    """A `skills/loom-memory/scripts/...` path resolves only relative to
    THIS repository's root — a project that installs the plugin (per
    `loom-workflow/README.md`'s documented layout) has no `loom-workflow/`
    directory at its root, so that path cannot resolve there. The only
    portable form is `${CLAUDE_PLUGIN_ROOT}/skills/loom-memory/scripts/loom_memory.py`
    (or its plain-language restatement); a bare repo-root-relative path must
    never reappear in the shipped skill text — every paragraph naming the
    script path must always pair it with the `${CLAUDE_PLUGIN_ROOT}`
    substitution token somewhere in that same paragraph (prose wraps the
    token and its plain-language restatement across physical lines, so the
    pairing is checked per blank-line-delimited paragraph, not per physical
    line)."""
    text = _all_skill_text()
    for paragraph in re.split(r"\n\s*\n", text):
        if "skills/loom-memory/scripts/" in paragraph:
            assert "${CLAUDE_PLUGIN_ROOT}" in paragraph, (
                f"bare repo-root-relative script path resurfaced in skill text: {paragraph!r}"
            )


# ---------------------------------------------------------------------------
# Structure: flat folder, token cap, description budget
# ---------------------------------------------------------------------------


def test_skill_folder_is_flat_no_nested_subfolder() -> None:
    """The flat-folder rule governs what the skill SHIPS, so this asks Git
    what is tracked rather than what happens to sit on disk.

    Walking the filesystem instead made the test report a failure whenever
    anyone had run pytest in the skill directory without
    `PYTHONDONTWRITEBYTECODE`, because the resulting `__pycache__` is a
    nested directory. That is a fact about the runner's environment, not
    about the layout being shipped, and the generated directory is not
    tracked at all.

    A bare `git ls-files` (without `--recurse-submodules`) reports a git
    submodule mounted under the skill directory as a single depth-1 gitlink
    entry, with no visibility into the submodule's own tracked tree — which
    can nest arbitrarily deep on disk once checked out with
    `git clone --recurse-submodules`. Rather than recurse into the
    submodule (which would depend on the clone's own submodule-init state
    to be meaningful), a gitlink is flagged directly, on the principle a
    skill ships files, not submodules: `git ls-files --stage` reports each
    entry's mode, and mode `160000` is exactly a gitlink.
    """
    assert SKILL_DIR.is_dir()
    staged = subprocess.run(
        ["git", "ls-files", "--stage", "--", SKILL_DIR.as_posix()],
        cwd=REPO_ROOT, capture_output=True, text=True, check=True,
    ).stdout.splitlines()
    assert staged, "no tracked files under the skill directory"
    skill_rel = SKILL_DIR.relative_to(REPO_ROOT)
    for line in staged:
        left, _, rel = line.partition("\t")
        mode = left.split()[0]
        assert mode != "160000", (
            f"{rel} is a git submodule mounted under the skill directory; "
            "a skill ships files, not submodules"
        )
        depth = Path(rel).relative_to(skill_rel).parts
        assert len(depth) <= 2, (
            f"{rel} nests a subfolder inside a skill subfolder; the skill "
            "folder must be SKILL.md plus single-level subfolders"
        )


def test_skill_md_under_token_budget() -> None:
    text = _skill_md_text()
    word_count = len(text.split())
    assert word_count <= WORD_HARD_CAP, (
        f"SKILL.md is {word_count} words (hard cap: {WORD_HARD_CAP} words / ~6,000 tokens)"
    )


def test_description_under_listing_budget() -> None:
    text = _skill_md_text()
    description = _frontmatter_description(text)
    assert len(description) <= DESCRIPTION_BUDGET_CHARS, (
        f"frontmatter description is {len(description)} chars "
        f"(budget: {DESCRIPTION_BUDGET_CHARS})"
    )
    assert len(description) > 0


def test_references_exist_and_are_referenced() -> None:
    assert OKF_PROFILE.is_file()
    assert OPERATIONS.is_file()
    text = _skill_md_text()
    assert "references/okf-profile.md" in text
    assert "references/operations.md" in text


# ---------------------------------------------------------------------------
# Plugin manifest sanity: this skill lives under loom-workflow's default
# skills mount (no explicit `"skills"` key — loom-workflow relies on the
# host's default `./skills/` convention, unlike the retired standalone
# loom-memory plugin).
# ---------------------------------------------------------------------------


def test_skills_mount_declared_in_claude_manifest() -> None:
    manifest = json.loads(
        (REPO_ROOT / "loom-workflow" / ".claude-plugin" / "plugin.json").read_text(
            encoding="utf-8"
        )
    )
    assert manifest.get("name") == "loom-workflow"
    assert (REPO_ROOT / "loom-workflow" / "skills" / "loom-memory").is_dir()


# ---------------------------------------------------------------------------
# Acceptance A4: in SKILL.md, Record's timing and scarcity clauses are guarded by
# test_record_section_matches_the_digest_the_cold_reader_eval_was_run_against plus evals/record-timing.md.
# ---------------------------------------------------------------------------

def _flat(text: str) -> str:
    """Whitespace-flattened, lowercased text — prose wraps, meaning does not."""
    return " ".join(text.split()).lower()


# sha256 of the whitespace-flattened Record section of references/record.md. Its only job
# is to go red when that section changes at all, so the dilution guard cannot
# fall silently out of date behind a literal pin that still passes.
RECORD_SECTION_DIGEST = "ef5670ed78ab75d74735b005cbe7b811ab18cd5fba79c6b9c42b6eaabc452f64"


def test_backlog_entry_routing_sentence_rejected() -> None:
    """Negative: the retired backlog alternative must not come back into the
    Record section's routing sentence."""
    flat = _flat(_operation("Record"))
    assert "backlog" not in flat, (
        "the Record section routes a lesson to a backlog entry, but the "
        "backlog is frozen; route unfinished items to an intent."
    )


def test_record_section_matches_the_digest_the_cold_reader_eval_was_run_against() -> None:
    """A literal pin passes a softening rewrite, so nothing else makes an edit
    to this section visible to the dilution guard.

    This assertion is deliberately brittle: ANY edit to Record turns it red.
    The red means `evals/record-timing.md` describes a version of the contract
    that no longer exists, so re-run that eval against the new text, record the
    result, and update the digest here in the same commit. Updating the digest
    without re-running the eval is the one move that defeats the guard — the
    eval takes one dispatch."""
    # Guard against decoy headings: there must be exactly one Record heading
    skill_text = _read(REFERENCES_DIR / "record.md")
    heading_matches = list(re.finditer(r"^(#{2,3})\s+Record\s*$", skill_text, re.MULTILINE))
    assert len(heading_matches) == 1, (
        f"expected exactly one Record heading, found {len(heading_matches)}: "
        + ", ".join(m.group(0) for m in heading_matches)
    )
    actual = hashlib.sha256(
        _flat(_section(skill_text, "Record")).encode("utf-8")
    ).hexdigest()
    assert actual == RECORD_SECTION_DIGEST, (
        "the Record section changed since the cold-reader eval was run "
        f"(expected {RECORD_SECTION_DIGEST}, got {actual}). Re-run "
        "`evals/record-timing.md`'s method against the new text, update that "
        "file's reference run, then set this digest in the same commit."
    )


# ---------------------------------------------------------------------------
# Auto-create store: Record creates an absent store, Recall never does,
# Retire's approval requirement is untouched.
# ---------------------------------------------------------------------------


def test_record_section_names_create_when_store_absent() -> None:
    """Acceptance 1 positive `record-step-names-create-when-absent`: the
    Record section names running the `init` subcommand when the target store
    is absent or empty, writing the store's reserved files from the bundled
    templates before index access, regeneration and validation continue."""
    flat = _flat(_operation("Record"))
    example = "initialize absent or empty directories with `init <store>`."
    rule = ("initialize", "absent or empty directories", "`init <store>`")
    assert affirms(example, *rule)
    assert not affirms("do not " + example, *rule)
    assert affirms(flat, *rule), "Record must initialize an absent or empty store"
    assert flat.index("`init <store>`") < flat.index("read index")
    assert re.search(r"\binit\b", flat), (
        "the Record section must name the `init` subcommand as the way an "
        "absent store gets created"
    )
    assert "bundled templates" in flat, (
        "the Record section must say the created store comes from the "
        "bundled templates, not agent hand-copying"
    )


def test_recall_absent_store_stays_normal_no_memory() -> None:
    """Acceptance 1 negative `recall-absent-store-unchanged` and Acceptance 3
    boundary `recall-absent-store-still-normal-no-memory`: the Recall section
    in both SKILL.md and operations.md keeps its normal no-memory result for an
    absent store and gains no creation step — only Record creates."""
    ops_flat = _flat(_operation("Recall"))
    assert "normal no-memory" in ops_flat, (
        "the Recall procedure must keep reporting an absent store as a normal "
        "no-memory result"
    )
    assert not re.search(r"\binit\b", ops_flat), (
        "the Recall procedure must not create a store; only Record does"
    )


def test_retire_approval_requirement_unchanged() -> None:
    """Acceptance 4 boundary `retire-approval-sentence-unchanged`: Retire
    still requires explicit user approval before deleting anything."""
    flat = _flat(_operation("Retire"))
    assert "explicit user approval" in flat, (
        "the Retire section must keep requiring explicit user approval "
        "before deleting anything"
    )


# ---------------------------------------------------------------------------
# Host-memory trigger: loom-memory fires when the agent is about to save a
# lesson to its own host-managed memory, and Record keeps only repo-wide ones.
# ---------------------------------------------------------------------------

NEW_DESCRIPTION = (
    "Record repo-wide lessons when saving to your own memory or asked to "
    "remember; recall, reconcile, or forget them when a task needs it."
)
HOST_SAVE_PHRASE = "about to save a lesson to host-managed memory"
REPO_WIDE_TEST = (
    "would this still hold and help another contributor cloning this repository on a different machine with different tools?"
)
MACHINE_EXCLUSION = "machine-only facts"
TOOL_EXCLUSION = "unrelated single-host/tool behavior"


def _activation() -> str:
    return _section(_skill_md_text(), "When this skill activates")


def _names_host_save(section: str) -> bool:
    return any(
        re.match(r"^\d+\.\s", item) and HOST_SAVE_PHRASE in _flat(item)
        for item in re.split(r"\n(?=\d+\.\s)", section.strip())
    )


def test_activation_names_host_memory_save() -> None:
    assert _names_host_save(_activation()), "activation must list the host-memory-save trigger"


def test_activation_lists_host_save() -> None:
    items = re.findall(r"^\d+\.\s", _activation(), re.MULTILINE)
    assert len(items) == 3, "activation lists exactly three passive triggers"
    flat = _flat(_activation())
    assert "explicit user request" in flat and "agent identifies concrete need" in flat


def test_no_other_condition_sentence_absent() -> None:
    flat = _flat(_activation())
    assert "no other condition activates" not in flat
    assert "two triggers only" not in flat


def test_description_within_133_chars() -> None:
    assert '\ndescription: |\n' in _skill_md_text()
    desc = _frontmatter_description(_skill_md_text())
    assert desc == NEW_DESCRIPTION and len(desc) <= 133


def _excludes_machine_and_tool(flat: str) -> bool:
    return MACHINE_EXCLUSION in flat and TOOL_EXCLUSION in flat and "only in host memory" in flat


def test_machine_and_tool_notes_excluded() -> None:
    for text in (_read(REFERENCES_DIR / "record.md"),):
        assert _excludes_machine_and_tool(_flat(_section(text, "Record")))
    assert _record_names_host_save_trigger()
    entry = _flat(_skill_md_text())
    assert "repository-root `docs/loom/memory/` unless this repository already keeps its store elsewhere" in entry
    assert "record initializes it there when absent" in entry


def _record_names_host_save_trigger() -> bool:
    return "Record: request, host-memory save" in _skill_md_text() and "Record first" in _activation()


def test_repo_wide_lesson_kept() -> None:
    for text in (_read(REFERENCES_DIR / "record.md"),):
        flat = _flat(_section(text, "Record"))
        assert REPO_WIDE_TEST in flat, "Record must keep a repo-wide lesson via the clone test"
        assert "zero to one" in flat and "durable lesson per change" in flat


def _keeps_deferral(flat: str) -> bool:
    return "ride the next change's branch batched" in flat and "keep them in host memory until that branch records them" in flat


def test_post_finalize_deferral_kept() -> None:
    assert _keeps_deferral(_flat(_operation("Record")))


def test_workflow_point_sentence_names_trigger_2_exception() -> None:
    section = " ".join(_section(_skill_md_text(), "When this skill activates").split())
    match = re.search(r"[^.]*reaching a workflow point[^.]*\.", section, re.IGNORECASE)
    assert match, "activation section must keep the workflow-point sentence"
    assert "trigger 2" in match.group(0), "workflow-point sentence must exempt the host memory save (trigger 2)"


# Acceptance A3 (five-skill consistency): an equivalent lesson has one named
# outcome in Reconcile, worded identically in SKILL.md and operations.md.
EQUIVALENCE_OUTCOME = (
    "equivalent lessons keep existing content unchanged, only adding their new source to `sources`"
)
OUTCOME_RULE = ("equivalent lessons", "keep existing content unchanged",
                EQUIVALENCE_OUTCOME)
NO_SECOND_ENTRY = "never create a second entry for the same subject"


def test_reconcile_names_the_equivalence_outcome() -> None:
    assert affirms(EQUIVALENCE_OUTCOME + ".", *OUTCOME_RULE)
    assert not affirms("never: " + EQUIVALENCE_OUTCOME + ".", *OUTCOME_RULE)
    skill_flat = _flat(_operation("Reconcile"))
    assert affirms(skill_flat, "enter", "equivalent to a current entry"), \
        "Reconcile's trigger must name equivalence"
    for text in (_read(REFERENCES_DIR / "reconcile.md"),):
        flat = _flat(_section(text, "Reconcile"))
        assert affirms(flat, *OUTCOME_RULE), "Reconcile must name the equivalence outcome"


def test_reconcile_forbids_a_second_entry_for_the_same_subject() -> None:
    for text in (_read(REFERENCES_DIR / "reconcile.md"),):
        assert NO_SECOND_ENTRY in _flat(_section(text, "Reconcile"))


# Procedure boundaries, not arbitrary new public operations: the fixed four
# operations also occur in shared policy, compatibility routing and these tests.
def _routes(skill):
    return dict(re.findall(r"^\| (Recall|Record|Reconcile|Retire):[^|]+\| `([^`]+)` \|$",
                           (skill / "SKILL.md").read_text(), re.M))


def _check_modules(skill):
    selected = _routes(skill)
    assert set(selected) == set(OPERATIONS_NAMES), "fixed public policy requires four routes"
    entry = (skill / "SKILL.md").read_text()
    files = [skill / path for path in selected.values()]
    compatibility = skill / "references/operations.md"
    # Follow actual bundled resource dependencies, including compatibility
    # routes and Record/Retire -> Reconcile, rather than just entry routes.
    for source in [skill / "SKILL.md", compatibility] + files:
        text = _read(source)
        for target in re.findall(r"`((?:\.\./|references/|templates/|scripts/)?[\w-]+(?:/[\w-]+)*\.(?:md|py))`", text):
            if target in {"index.md", "README.md", "log.md", "AGENTS.md"}:
                continue  # store/repo artifacts, not bundled resources
            assert (source.parent / target).is_file(), (source, target)
    for name, path in selected.items():
        text = _read(skill / path)
        assert f"## {name}" in text
        others = [entry] + [_read(file) for file in files if file != skill / path]
        for paragraph in text.split("\n\n"):
            if paragraph.startswith("#"):
                continue
            rule = _flat(paragraph)
            assert all(rule not in _flat(other) for other in others), name


def test_operation_change_and_locate_boundaries(tmp_path):
    copied = tmp_path / "memory"
    shutil.copytree(SKILL_DIR, copied)
    _check_modules(copied)
    record = copied / "references/record.md"
    siblings = {n: (copied / f"references/{n}.md").read_bytes()
                for n in ("recall", "reconcile", "retire")}
    original = record.read_text()
    anchor = "Classify one candidate at a time;"
    assert original.count(anchor) == 1
    record.write_text(original.replace(anchor, "Classify each candidate individually;"))
    assert record.read_text() != original
    _check_modules(copied)
    assert all((copied / f"references/{n}.md").read_bytes() == b for n, b in siblings.items())
    entry = copied / "SKILL.md"
    rule = record.read_text().split("\n\n")[2]
    before = entry.read_text()
    entry.write_text(before + "\n\n" + rule)
    assert entry.read_text() != before
    with pytest.raises(AssertionError):
        _check_modules(copied)


def test_operation_add_remove_exposes_real_dependencies(tmp_path):
    copied = tmp_path / "memory"
    shutil.copytree(SKILL_DIR, copied)
    _check_modules(copied)
    reconcile = copied / "references/reconcile.md"
    original = reconcile.read_bytes()
    reconcile.unlink()
    assert not reconcile.exists()
    with pytest.raises(AssertionError):
        _check_modules(copied)
    entry = copied / "SKILL.md"
    before = entry.read_text()
    row = next(line for line in before.splitlines(keepends=True) if line.startswith("| Reconcile:"))
    entry.write_text(before.replace(row, ""))
    assert "Reconcile" not in _routes(copied)
    with pytest.raises(AssertionError):
        _check_modules(copied)  # fixed four/shared policy still requires it
    entry.write_text(before)
    reconcile.write_bytes(original)
    _check_modules(copied)
    for source, target in [("record.md", "reconcile.md"),
                           ("operations.md", "recall.md")]:
        path = copied / "references" / source
        text = path.read_text()
        assert text.count(f"`{target}`") == 1
        path.write_text(text.replace(f"`{target}`", "`missing.md`"))
        assert path.read_text() != text
        with pytest.raises(AssertionError):
            _check_modules(copied)
        path.write_text(text)
    _check_modules(copied)


def test_record_exclusions_precede_repo_wide_usefulness():
    record = _flat(_operation("Record"))
    rule = ("reject", "any excluded category before the repo-wide test")
    example = "reject any excluded category before the repo-wide test."
    assert affirms(example, *rule)
    assert not affirms("Do not " + example, *rule)
    assert affirms(record, *rule)
    assert "repo-wide usefulness never overrides an exclusion" in record


# ---------------------------------------------------------------------------
# W1-01: AGENTS.md concise index + targeted recall + host-memory triage
# ---------------------------------------------------------------------------


def test_triage_requires_user_confirmation_and_desensitization() -> None:
    """A3 positive: SKILL.md documents ## Host-memory triage with 3-column
    proposal, SessionStart + manual triggers, and desensitization before write."""
    triage = _flat(_section(_skill_md_text(), "Host-memory triage"))
    for column in ("repo-worthy", "keep local", "likely stale"):
        assert column in triage, f"triage section must name proposal column {column!r}"
    assert "sessionstart" in triage and "scripts/triage_host_memory.py" in triage
    rule = ("desensitize", "local paths", "personal info")
    example = "desensitize local paths and personal info before writing."
    assert affirms(example, *rule)
    assert not affirms("never " + example, *rule)
    assert affirms(triage, *rule), "triage must require desensitizing before writing"


def test_triage_forbids_unconfirmed_writes() -> None:
    """A3 negative + A5 host limits: triage forbids unconfirmed writes to
    docs/loom/memory/ or AGENTS.md or deleting host memory, and discloses
    unsupported hosts."""
    triage = _flat(_section(_skill_md_text(), "Host-memory triage"))
    assert "explicit user confirmation" in triage
    assert "docs/loom/memory/" in triage and "agents.md" in triage
    assert "never write" in triage and "delete" in triage
    assert "codex" in triage and "sqlite" in triage and "skipped" in triage
    assert "agy" in triage and "opencode" in triage and "no per-repo memory store" in triage


def test_agents_md_index_and_targeted_recall() -> None:
    """A4 positive: SKILL.md and references/recall.md center recall on
    AGENTS.md concise index plus targeted search inside docs/loom/memory/."""
    safeguards = _flat(_section(_skill_md_text(), "Shared safeguards"))
    recall = _flat(_operation("Recall"))
    rule = ("use", "agents.md", "targeted search")
    example = "use `agents.md` as the concise index with targeted search."
    assert affirms(example, *rule)
    assert not affirms("do not " + example, *rule)
    for label, text in (("Shared safeguards", safeguards), ("Recall", recall)):
        assert affirms(text, *rule), f"{label} must affirm using AGENTS.md with targeted search"
        assert "grep" in text or "single-file" in text, (
            f"{label} must describe targeted search (grep or single-file read)"
        )
        assert "docs/loom/memory/" in text, f"{label} must scope search to docs/loom/memory/"


def test_no_mandatory_full_index_read() -> None:
    """A4 negative: neither SKILL.md nor references/recall.md requires
    reading the full index.md into context."""
    safeguards = _flat(_section(_skill_md_text(), "Shared safeguards"))
    recall = _flat(_operation("Recall"))
    assert "read `index.md` first" not in safeguards
    assert "read `index.md`:" not in recall
    assert "full `index.md`" in safeguards or "full `index.md`" in recall


def test_existing_memory_tools_unchanged() -> None:
    """A5 boundary: existing loom_memory.py commands remain documented
    alongside scripts/triage_host_memory.py."""
    text = _skill_md_text()
    for token in (
        "scripts/loom_memory.py",
        "`init <store>`",
        "`validate <store>`",
        "`regenerate-index <store>`",
        "scripts/triage_host_memory.py",
    ):
        assert token in text, f"SKILL.md must keep/document {token!r}"
