"""W0-01 — loom-code contract package: manifest.yaml is the machine-readable
declaration of stations / tools / actions / artifact schemas (concept-model
§1, §2, §3, §11). Every station and artifact named anywhere in the loom
family must resolve here; mechanisms.yaml (W0-06) recomputes from it."""
from __future__ import annotations

import json
import re
from pathlib import Path

import pytest
import yaml

REPO = Path(__file__).resolve().parents[2]
CONTRACT = REPO / "loom-code" / "contract"
MANIFEST = CONTRACT / "manifest.yaml"
TEMPLATES = CONTRACT / "templates"

STATIONS = {
    "capture-intent": "loom-design",
    "write-spec": "loom-design",
    "write-plan": "loom-code",
    "build": "loom-code",
    "closing-review": "loom-code",
    "ship": "loom-code",
    "maintain": "loom-code",
}
ARTIFACTS = {
    "intent", "spec", "plan", "attestation",
    "acceptance-test-report", "kickoff-defaults",
}
# The W0-01 additions declare no `fields:` schema of their own (their
# content is free-form prose rather than a frontmatter/section/json-key
# schema) -- acceptance-test-report has no template file -- it is a per-change
# artifact charter row, not a new template-backed schema. (`memory` was
# retired from this contract by REQ-24 of
# 2026-09-10-okf-compatible-loom-memory -- the repository memory store is
# now owned solely by the independent `loom-memory` plugin.)
ARTIFACTS_WITHOUT_FIELDS_SCHEMA = {"acceptance-test-report", "kickoff-defaults", "dispatch"}
ID_RE = re.compile(r"^[a-z][a-z0-9-]*$")


@pytest.fixture(scope="module")
def manifest() -> dict:
    return yaml.safe_load(MANIFEST.read_text(encoding="utf-8"))


def test_manifest_parses_and_is_versioned(manifest):
    assert re.fullmatch(r"\d+\.\d+\.\d+", str(manifest["version"]))


def test_seven_stations_with_owner(manifest):
    got = {s["name"]: s["owner"] for s in manifest["stations"]}
    assert got == STATIONS
    for s in manifest["stations"]:
        assert s["produces"] in ARTIFACTS | {"diff"}, s["name"]


def test_loom_code_station_names_match_skill_dirs(manifest):
    """Lifecycle stations exclude optional routing, execution and research tools."""
    declared = {s["name"] for s in manifest["stations"] if s["owner"] == "loom-code"}
    on_disk = {p.name for p in (REPO / "loom-code" / "skills").iterdir() if p.is_dir()}
    nonstations = {"using-loom-code", "external-review", "engineering-research", "engineering-quality", "coding-style"}
    assert not declared.intersection(nonstations)
    assert nonstations <= on_disk
    assert declared == on_disk - nonstations


def test_every_action_names_one_owner_station(manifest):
    names = set(STATIONS)
    for a in manifest["actions"]:
        assert ID_RE.match(a["name"]), a
        assert a["owner"] in names, a
        assert a.get("summary"), a


def test_artifact_schemas_declare_fields_and_templates(manifest):
    schemas = manifest["artifacts"]
    assert set(schemas) == ARTIFACTS
    for name, schema in schemas.items():
        assert schema["path"], name
        if name in ARTIFACTS_WITHOUT_FIELDS_SCHEMA:
            assert schema.get("fields", []) == [], name
            if schema.get("template") is not None:
                tmpl = TEMPLATES / schema["template"]
                assert tmpl.is_file(), f"{name}: template missing {tmpl}"
            continue
        assert isinstance(schema["fields"], list) and schema["fields"], name
        tmpl = TEMPLATES / schema["template"]
        assert tmpl.is_file(), f"{name}: template missing {tmpl}"


def test_markdown_templates_carry_declared_fields(manifest):
    """Every frontmatter field / section the schema declares appears in the
    template, a section with a placeholder to fill in; JSON keys and intent
    frontmatter must also be declared, so
    template additions cannot silently escape the schema. Skips an
    artifact with no template file at all (`template: null` -- W0-01's
    acceptance-test-report and dispatch, which are prose rather than
    not a template-backed schema)."""
    undeclared = {}
    for name, schema in manifest["artifacts"].items():
        if schema.get("template") is None:
            continue
        tmpl = (TEMPLATES / schema["template"]).read_text(encoding="utf-8")
        for f in schema.get("fields", []):
            key = f["name"]
            assert key in tmpl, f"{name}: field {key!r} not in template {schema['template']}"
            if f["kind"] == "section":
                section = re.search(rf"^## {re.escape(key)}\b.*?(?=^## |\Z)", tmpl, re.M | re.S)
                assert section and re.search(r"<\w[^>]*>", section.group()), f"{name}: no placeholder under {key!r}"
        if schema["template"].endswith(".json"):
            actual = set(json.loads(tmpl))
            declared = {field["name"] for field in schema["fields"] if field["kind"] == "json"}
        elif name == "intent":
            frontmatter = tmpl.split("\n## ", 1)[0]
            actual = set(re.findall(r"^([a-z][a-z0-9_-]*):", frontmatter, re.MULTILINE))
            declared = {field["name"] for field in schema["fields"] if field["kind"] == "frontmatter"}
        else:
            continue
        assert not declared - actual, f"{name}: declared fields absent from template: {declared - actual}"
        missing = actual - declared
        if missing:
            undeclared[name] = sorted(missing)
    assert not undeclared, f"template fields absent from schema: {undeclared}"


def test_dispatch_is_not_part_of_generated_attestation(manifest):
    """Process accounting is not publication evidence."""
    assert "review-dispatch" not in manifest["artifacts"]
    names = [f["name"] for f in manifest["artifacts"]["attestation"]["fields"]]
    assert "dispatch" not in names
    assert not (TEMPLATES / "review-dispatch.json").exists()
    assert "review.json.dispatch" not in MANIFEST.read_text(encoding="utf-8")


def test_tools_count_and_owner(manifest):
    tools = manifest["tools"]
    counted = [t for t in tools if not t.get("standalone")]
    assert len(counted) == 16  # Research, quality and prototype tools declare their CHANGELOG budget exceptions.
    assert {t["name"] for t in tools if t.get("standalone")} == {"goal-create", "dbt-model-style", "project-retro"}
    owners = {t["name"]: t["owner"] for t in tools}
    assert owners.pop("engineering-research") == "loom-code"
    assert owners.pop("engineering-quality") == "loom-code"
    assert owners == {
        **dict.fromkeys({"product-principles", "design-system", "architecture-design", "design-research", "prototype"}, "loom-design"),
        **dict.fromkeys({"roadmap", "handoff", "recap-state", "loom-visualization",
                         "loom-interactive-diagram", "skill-retro", "git-memory",
                         "second-opinion", "critique", "goal-create",
                         "dbt-model-style", "project-retro"}, "loom-workflow"),
    }


def test_kickoff_defaults_keys_declared(manifest):
    keys = {k["name"] for k in manifest["kickoff_defaults"]}
    assert {"second-vendor", "standing-docs", "session-start-baseline",
            "interface-surfaces", "artifact-types"} <= keys


MECHANISMS = REPO / "docs" / "loom" / "evidence" / "mechanisms.yaml"
REPO_KICKOFF = REPO / "docs" / "loom" / "KICKOFF-DEFAULTS.md"


def lane_residue(manifest: dict, intent_tmpl: str, kickoff_tmpl: str,
                 mechanisms: str, repo_kickoff: str) -> list[str]:
    """Every place the retired lane settings (intent `lane:`, kickoff
    `default-lane`) still appear in the contract surfaces REQ-10 names."""
    found = []
    if any(f["name"] == "lane" for f in manifest["artifacts"]["intent"]["fields"]):
        found.append("manifest intent.lane field")
    if any(k["name"] == "default-lane" for k in manifest["kickoff_defaults"]):
        found.append("manifest kickoff default-lane key")
    if re.search(r"(?m)^lane:", intent_tmpl):
        found.append("intent template lane: line")
    if re.search(r"(?m)^- default-lane:", kickoff_tmpl):
        found.append("KICKOFF template default-lane line")
    if "artifact:intent.lane" in mechanisms:
        found.append("mechanisms artifact:intent.lane row")
    if re.search(r"(?m)^- default-lane:", repo_kickoff):
        found.append("repo KICKOFF default-lane line")
    return found


def test_manifest_templates_and_mechanisms_agree_without_lane(manifest):
    """A10 positive: no lane settings remain, and the repo KICKOFF records
    the key's removal with a dated reason line (kickoff charter)."""
    repo_kickoff = REPO_KICKOFF.read_text(encoding="utf-8")
    assert lane_residue(
        manifest,
        (TEMPLATES / "intent.md").read_text(encoding="utf-8"),
        (TEMPLATES / "KICKOFF-DEFAULTS.md").read_text(encoding="utf-8"),
        MECHANISMS.read_text(encoding="utf-8"),
        repo_kickoff,
    ) == []
    assert re.search(r"(?m)^Removed `default-lane` — .+ \(\d{4}-\d{2}-\d{2}\)$", repo_kickoff)


def test_reintroduced_default_lane_key_fails_manifest_test(manifest):
    """A10 negative: putting a `default-lane` key back is caught."""
    import copy
    mutated = copy.deepcopy(manifest)
    mutated["kickoff_defaults"].append({"name": "default-lane", "grammar": "full"})
    assert lane_residue(mutated, "", "", "", "") == ["manifest kickoff default-lane key"]
    assert lane_residue(manifest, "", "- default-lane: full — x (2026-09-14)\n", "", "") == [
        "KICKOFF template default-lane line"]


def test_second_vendor_modes_remove_none_and_default_to_suggest(manifest):
    entry = next(k for k in manifest["kickoff_defaults"] if k["name"] == "second-vendor")
    template = (TEMPLATES / "KICKOFF-DEFAULTS.md").read_text(encoding="utf-8")

    assert entry["grammar"] == "<cli> | ask | suggest"
    assert "second-vendor: suggest" in template
    assert "second-vendor: none" not in template


def test_second_vendor_note_names_no_lane_and_asks_once_per_change(manifest):
    """A2/A3: the contract note says `ask` blocks once per change, with no lane."""
    entry = next(k for k in manifest["kickoff_defaults"] if k["name"] == "second-vendor")
    note = " ".join(entry["note"].split())
    lane = re.compile(r"(?i)\b(small|full)[- ]lanes?\b|\blanes?\b")
    assert [m.group(0) for m in lane.finditer(note)] == []
    assert "`ask` blocks once per change;" in note


def test_restate_action_routes_only_ask_at_decision_point_one(manifest):
    action = next(a for a in manifest["actions"] if a["name"] == "restate-and-confirm")
    assert "second-vendor: ask" in action["summary"]
    assert "once-per-change second-vendor suggestion" not in action["summary"]
    # Consent: engineering one-way doors are asked here. The text before each
    # clause is pinned too, so a negated or dropped clause fails.
    assert "; merge engineering one-way doors (" in action["summary"]
    agents = (REPO / "AGENTS.md").read_text(encoding="utf-8")
    assert "①覆述並確認 intent（含 engineering 單向門" in agents


def test_manifest_declares_publication_only_paths(manifest):
    patterns = manifest["publication_only_paths"]
    assert patterns == [
        "docs/loom/<change-id>/attestation.json",
        "docs/loom/<change-id>/acceptance-test-report.md",
        "docs/loom/<change-id>/evidence/*",
    ]


def test_manifest_declares_generated_attestation(manifest):
    schema = manifest["artifacts"]["attestation"]
    assert schema["path"] == "docs/loom/<change-id>/attestation.json"
    assert schema["template"] == "attestation.json"
    names = [field["name"] for field in schema["fields"]]
    assert names == [
        "schema", "change_id", "content_digest", "executions", "verdicts", "findings", "selection",
        "intent_confirmed_sha", "tested_commit", "reviewed_commit", "acceptance_status", "trunk_sync",
    ]
    assert "review" not in manifest["artifacts"]


def test_intent_contract_declares_machine_readable_publication_authorization(manifest):
    fields = {field["name"]: field for field in manifest["artifacts"]["intent"]["fields"]}
    publication = fields["publication"]
    assert publication["required"] is False
    assert publication["grammar"] == (
        "automatic[, then merge] — authorized <YYYY-MM-DD> by <name>"
    )


def test_manifest_station_equals_closing_review_folder(manifest):
    """Antigravity CLI de-duplicates skills by short name, so the closing
    review station and its skill folder are both `closing-review`; no skill
    or alias named `review` may remain."""
    names = {s["name"] for s in manifest["stations"]}
    assert "closing-review" in names
    assert "review" not in names
    skills = REPO / "loom-code" / "skills"
    assert (skills / "closing-review" / "SKILL.md").is_file()
    assert not (skills / "review").exists()
    frontmatter = (skills / "closing-review" / "SKILL.md").read_text(encoding="utf-8").split("\n---\n", 1)[0]
    assert re.search(r"^name: closing-review$", frontmatter, re.MULTILINE)
    for action in manifest["actions"]:
        assert action["owner"] != "review", action["name"]


def test_no_loom_code_review_invocation_remains():
    stale = re.compile(r"loom-code:review\b(?!-)|loom-code/skills/review/|\.\./review/SKILL\.md|skills/review/SKILL\.md")
    roots = [REPO / "README.md"] + [
        path
        for plugin in ("loom-code", "loom-design", "loom-workflow")
        for sub in ("skills", "agents", "scripts", "hooks", "contract")
        for path in (REPO / plugin / sub).rglob("*")
        if path.is_file() and path.suffix in {".md", ".py", ".yaml", ".json", ""}
    ] + list((REPO / "loom-code").glob("README*.md"))
    this_file = Path(__file__).resolve()
    hits = [
        f"{path.relative_to(REPO)}:{n}"
        for path in roots
        if path.resolve() != this_file
        for n, line in enumerate(path.read_text(encoding="utf-8", errors="replace").splitlines(), 1)
        if stale.search(line)
    ]
    assert not hits, hits


def test_finalize_review_command_and_gate_ids_unchanged():
    """Internal ids keep their names: only the station and skill were renamed."""
    checker = (REPO / "loom-code" / "scripts" / "loom_checker.py").read_text(encoding="utf-8")
    assert '"finalize-review": cmd_finalize_review' in checker
    station = REPO / "loom-code/skills/closing-review"
    for marker, owner in (("review.external-dispatch", "SKILL.md"),
                          ("review.bounded-episode", "references/convergence.md")):
        assert f"<!-- gate: {marker} -->" in (station / owner).read_text(encoding="utf-8")
