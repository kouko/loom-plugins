"""The routing table sends each artifact type to the recipe that attacks it.

Acceptance 4, 5 and 7 of
`docs/loom/intent/2026-09-18-modular-adversary-recipes.md`.

The cases this module makes:

- protocol-plus-kind-is-complete (A7 positive): the adversary contract names
  the protocol, the recipe points back at it, and that pair needs no third
  file;
- add-kind-one-file-one-row (A4): giving a kind a recipe is one new file plus
  one row of the routing table, made on a copy of the reference folder;
- unrouted-kind-detected (A7 negative): every artifact type of the
  repository's own vocabulary has a row, a type with no recipe says so in
  its own row rather than being absent, and a row naming a file that is not
  there is caught;
- no-file-hand-lists-a-recipe (A5 boundary): nothing outside the kind's
  routing row, the recipe, its own test module and the change records writes
  the name of any kind's recipe or of its test module, routed or not, so a
  kind's removal leaves no reference behind;
- no-check-depends-on-todays-kinds (A3, A4, A5): no text scan sees a count of
  the recipes or a pin written as a pattern, so the checks that read the
  recipes also run on a copy whose kinds were edited, added and removed.
"""
from __future__ import annotations

import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[2]
REFERENCES = ROOT / "loom-code/skills/build/references"
PROTOCOL = REFERENCES / "adversarial.md"
CONTRACT = ROOT / "loom-code/agents/adversary.md"
MANIFEST = ROOT / "loom-code/contract/manifest.yaml"

# The path form the adversary contract already uses, unchanged by this
# change: a backtick-quoted path from the repository root.
CONTRACT_PROTOCOL_PATH = "`loom-code/skills/build/references/adversarial.md`"
ROUTING_HEADING = "## Which recipe to read"
# What a row says when the kind has no recipe today.
NO_RECIPE = "none"

# Where a kind's own test file lives, by the convention Acceptance 6 fixes:
# one test file per recipe, named after the kind the recipe attacks.
SCRIPTS = "loom-code/tests"
RECIPE_STEM = "adversarial-"
RECIPE_TEST_STEM = "test_adversary_recipe_"

# The one tree the scans below pass over by path: the change records, which
# state where a rule lived at a commit already made and cannot stop being true.
_CHANGE_RECORDS = "docs/loom/"

_ROW = re.compile(r"^\|(?P<cells>.+)\|$")
_LINK = re.compile(r"\[.*?\]\((?P<target>[^)]+)\)")
_TYPE = re.compile(r"^\s*-\s*\{glob:.*type:\s*(?P<type>[A-Za-z-]+)\s*\}\s*$")


def _cell(text: str) -> str:
    """A cell's value: the link target when it is a link, else its bare words."""
    link = _LINK.search(text)
    return (link.group("target") if link else text).strip().strip("`").strip()


def _routing_rows(text: str) -> dict[str, str]:
    """Map artifact type to recipe file name for the table under the routing
    heading. A header or separator row carries no type and is skipped, so the
    table may be reformatted; a row that disappears cannot hide."""
    if ROUTING_HEADING not in text:
        return {}
    section = text.split(ROUTING_HEADING, 1)[1].split("\n## ", 1)[0]
    rows: dict[str, str] = {}
    for line in section.splitlines():
        match = _ROW.match(line.strip())
        if match is None:
            continue
        cells = [c for c in match.group("cells").split("|")]
        if len(cells) != 2:
            continue
        kind, target = _cell(cells[0]), _cell(cells[1])
        if not kind or not target or set(kind) <= set("-: "):
            continue
        if kind.lower().startswith("artifact type"):
            continue
        rows[kind] = target
    return rows


def routed_recipes() -> dict[str, tuple[str, ...]]:
    """Map each recipe file the routing table names to the artifact types
    routed to it, in file-name order.

    Two types may share one recipe, so removing that recipe puts more than
    one row back to `none`. This is the reader every module that needs to
    know which recipe files exist goes through: the routing table is the one
    place a kind is added or taken away, so a hand-written list of recipe
    paths elsewhere would be a second place to maintain and a dangling
    reference after a removal.
    """
    rows = _routing_rows(PROTOCOL.read_text(encoding="utf-8"))
    grouped: dict[str, list[str]] = {}
    for kind, target in sorted(rows.items()):
        if target != NO_RECIPE:
            grouped.setdefault(target, []).append(kind)
    return {recipe: tuple(kinds) for recipe, kinds in sorted(grouped.items())}


def routed_recipe_files() -> list[Path]:
    """Every recipe file the routing table names, as paths in the tree.

    A row whose file is not there is left out rather than raised on: that
    dangling row is `test_every_artifact_type_is_routed_or_says_it_has_no_recipe`'s
    to report, and raising here would turn one named failure into a
    collection error in every module that reads a recipe.
    """
    return [REFERENCES / name for name in routed_recipes() if (REFERENCES / name).is_file()]


def recipe_kind(recipe: str) -> str:
    """The kind a recipe file is named after: `<stem><kind>.md` -> `<kind>`.

    Spelled with placeholders rather than with a recipe routed today, so
    that this reader is not itself a reference that a removal would leave
    dangling.
    """
    assert recipe.startswith(RECIPE_STEM) and recipe.endswith(".md"), recipe
    return recipe[len(RECIPE_STEM):-len(".md")]


def recipe_test_module(recipe: str) -> str:
    """The file name of the test module that owns `recipe`'s rules.

    Acceptance 6's convention, spelled in one place: one test file per recipe,
    named after the kind the recipe attacks. A module that needs another
    recipe's test module goes through here rather than writing the name, so
    what it reaches for is what the routing table routes today and the kind's
    removal takes the name away with the recipe.
    """
    return f"{RECIPE_TEST_STEM}{recipe_kind(recipe).replace('-', '_')}.py"


def _artifact_types() -> set[str]:
    """Every type name of the repository's own artifact-type vocabulary."""
    block = MANIFEST.read_text(encoding="utf-8").split("\nartifact_types:", 1)[1]
    types = {m.group("type") for line in block.splitlines() if (m := _TYPE.match(line))}
    return types


def _snapshot(folder: Path) -> dict[str, bytes]:
    return {p.name: p.read_bytes() for p in sorted(folder.iterdir()) if p.is_file()}


def _add_kind(folder: Path, kind: str, recipe: str, body: str) -> None:
    """Give `kind` a recipe: write the file, and point its row at it."""
    (folder / recipe).write_text(body, encoding="utf-8")
    protocol = folder / "adversarial.md"
    text = protocol.read_text(encoding="utf-8")
    rows = [line for line in text.splitlines() if _ROW.match(line.strip())]
    old = next(line for line in rows if _cell(line.strip().strip("|").split("|")[0]) == kind)
    new = f"| `{kind}` | [`{recipe}`]({recipe}) |"
    protocol.write_text(text.replace(old, new), encoding="utf-8")


# --- helper self-tests -----------------------------------------------------

# The synthetic fixtures name no recipe file that the routing table routes:
# a literal here would be a reference
# to a real file, and `test_no_new_file_hand_lists_a_routed_recipe` counts
# this module like any other.
_SYNTHETIC_RECIPE = "adversarial-synthetic-one.md"
_SYNTHETIC_OTHER = "adversarial-synthetic-two.md"

_SYNTHETIC = (
    "# Title\n\n## Which recipe to read\n\n"
    "| Artifact type | Recipe file |\n|---|---|\n"
    f"| `code` | [`{_SYNTHETIC_RECIPE}`]({_SYNTHETIC_RECIPE}) |\n"
    "| `plan` | none |\n\n"
    f"## Recording\n\n| `docs` | [`{_SYNTHETIC_OTHER}`]({_SYNTHETIC_OTHER}) |\n"
)


def test_routing_row_helper_synthetic() -> None:
    assert _routing_rows(_SYNTHETIC) == {"code": _SYNTHETIC_RECIPE, "plan": NO_RECIPE}
    assert _routing_rows("# Title\n\n## Recording\n\n| `code` | x.md |\n") == {}


def test_routed_recipe_reader_synthetic() -> None:
    """The reader groups the rows by file, so a recipe two rows share is one
    entry carrying both types, and every file it names is there."""
    grouped = routed_recipes()
    assert grouped, "the routing table names no recipe file"
    rows = _routing_rows(PROTOCOL.read_text(encoding="utf-8"))
    for recipe, kinds in grouped.items():
        assert kinds, recipe
        for kind in kinds:
            assert rows[kind] == recipe, (kind, recipe)
    assert sorted(grouped) == sorted(p.name for p in routed_recipe_files())
    # A synthetic name, for the reason the fixtures above give: a kind whose
    # name carries a hyphen is the case that a naive split would get wrong.
    assert recipe_kind(_SYNTHETIC_RECIPE) == "synthetic-one"


def test_recipe_test_module_synthetic() -> None:
    """A recipe's test module is named from the recipe."""
    assert recipe_test_module(_SYNTHETIC_RECIPE) == f"{RECIPE_TEST_STEM}synthetic_one.py"


def test_cell_helper_synthetic() -> None:
    assert _cell(f" [`{_SYNTHETIC_OTHER}`]({_SYNTHETIC_OTHER}) ") == _SYNTHETIC_OTHER
    assert _cell(" `spec` ") == "spec"
    assert _cell(" none ") == NO_RECIPE


def test_artifact_type_helper_synthetic() -> None:
    assert _TYPE.match('  - {glob: "docs/loom/*/plan.md",        type: plan}').group("type") == "plan"
    assert _TYPE.match("  - {name: package-tests, grammar: none}") is None


def test_add_kind_helper_synthetic(tmp_path: Path) -> None:
    (tmp_path / "adversarial.md").write_text(_SYNTHETIC, encoding="utf-8")
    _add_kind(tmp_path, "plan", _SYNTHETIC_OTHER, "# Adversarial — plan\n")
    rows = _routing_rows((tmp_path / "adversarial.md").read_text(encoding="utf-8"))
    assert rows["plan"] == _SYNTHETIC_OTHER
    assert rows["code"] == _SYNTHETIC_RECIPE


# --- A4: one new file and one new row, and no existing recipe touched -------

def test_adding_a_kind_is_one_file_and_one_row(tmp_path: Path) -> None:
    """add-kind-one-file-one-row."""
    folder = tmp_path / "references"
    shutil.copytree(REFERENCES, folder)
    before = _snapshot(folder)
    kind = next(k for k, target in _routing_rows(PROTOCOL.read_text(encoding="utf-8")).items()
                if target == NO_RECIPE)
    recipe = f"adversarial-{kind}.md"
    _add_kind(folder, kind, recipe, f"# Adversarial — {kind}\n\nSee [`adversarial.md`](adversarial.md).\n")
    after = _snapshot(folder)

    assert set(after) - set(before) == {recipe}, set(after) - set(before)
    assert set(before) - set(after) == set()
    changed = [name for name in before if before[name] != after[name]]
    assert changed == ["adversarial.md"], changed
    old_lines = before["adversarial.md"].decode().splitlines()
    new_lines = after["adversarial.md"].decode().splitlines()
    assert len(old_lines) == len(new_lines)
    differing = [i for i, (a, b) in enumerate(zip(old_lines, new_lines)) if a != b]
    assert len(differing) == 1, [old_lines[i] for i in differing]
    assert _routing_rows(after["adversarial.md"].decode())[kind] == recipe


# --- A7: contract, protocol and recipe are one followable chain -------------

def test_contract_routes_through_the_protocol_to_each_recipe() -> None:
    """protocol-plus-kind-is-complete, first half: the contract is followable."""
    contract = " ".join(CONTRACT.read_text(encoding="utf-8").split())
    assert CONTRACT_PROTOCOL_PATH in contract, contract
    assert PROTOCOL.is_file(), PROTOCOL
    assert PROTOCOL.parent.parent.name == "build"
    review = ROOT / "loom-code/skills/closing-review"
    assert not list(review.rglob("adversarial*.md"))
    for path in [*review.rglob("*.md"), CONTRACT.with_name("reviewer.md")]:
        assert PROTOCOL.name not in path.read_text(encoding="utf-8"), path


def test_review_uses_the_same_native_result_declaration() -> None:
    review = ROOT / "loom-code/skills/closing-review/references"
    evidence = "swift-evidence.md"
    assert f"]({evidence})" in PROTOCOL.read_text(encoding="utf-8")
    native = (review / "native-confirmations.md").read_text(encoding="utf-8")
    declaration = re.search(r'`\{"command":"native-xcresult",[^`]+`',
                            PROTOCOL.with_name(evidence).read_text(encoding="utf-8"))
    assert declaration and declaration.group() in native


def test_protocol_plus_the_matching_recipe_is_the_whole_procedure() -> None:
    """protocol-plus-kind-is-complete, second half: the pair needs no third file."""
    protocol_text = PROTOCOL.read_text(encoding="utf-8")
    rows = _routing_rows(protocol_text)
    recipes = {target for target in rows.values() if target != NO_RECIPE}
    assert recipes, "the routing table names no recipe file"
    for recipe in sorted(recipes):
        path = REFERENCES / recipe
        assert path.is_file(), path
        text = path.read_text(encoding="utf-8")
        assert "[`adversarial.md`](adversarial.md)" in text, recipe
        siblings = {m.group("target") for m in _LINK.finditer(text)}
        assert siblings <= {"adversarial.md", recipe}, (recipe, siblings)


def test_every_artifact_type_is_routed_or_says_it_has_no_recipe() -> None:
    """unrouted-kind-detected."""
    rows = _routing_rows(PROTOCOL.read_text(encoding="utf-8"))
    types = _artifact_types()
    assert types, MANIFEST
    assert types <= set(rows), types - set(rows)
    assert set(rows) <= types, set(rows) - types
    for kind, target in sorted(rows.items()):
        if target == NO_RECIPE:
            continue
        assert (REFERENCES / target).is_file(), (kind, target)


def files_beside(recipe: str) -> dict[str, str]:
    """Every tracked file, by path, that `recipe` shares the repository with:
    all but the recipe itself and the change records."""
    result = subprocess.run(
        ["git", "ls-files", "-z"], cwd=ROOT, capture_output=True, text=True
    )
    assert result.returncode == 0, result.stderr
    own = str((REFERENCES / recipe).relative_to(ROOT))
    texts: dict[str, str] = {}
    for rel in result.stdout.split("\0"):
        if rel == own or rel.startswith(_CHANGE_RECORDS) or not (ROOT / rel).is_file():
            continue
        texts[rel] = (ROOT / rel).read_text(encoding="utf-8", errors="replace")
    assert texts, "git lists no tracked file"
    return texts


def unrouted_types() -> list[str]:
    """Every artifact type of the repository's vocabulary with no recipe today.

    Read from the manifest and from the table together, so that a type the
    manifest grows is covered by whatever is parametrized over this the day it
    is added, without anyone editing a list. Every module that performs the
    addition goes through here, so the kinds it is proven on are the kinds
    that can be added.
    """
    rows = _routing_rows(PROTOCOL.read_text(encoding="utf-8"))
    return sorted(t for t in _artifact_types() if rows.get(t, NO_RECIPE) == NO_RECIPE)


# The recipe a kind gets when the addition is performed: the one file the
# routing table asks for and nothing else. One template, read by every module
# that performs the addition, so the file the checks are proven on is the same
# file everywhere. Written from the kind's name rather than taken from a recipe
# routed today, so it is not a reference a removal would leave dangling.
ADDED_RECIPE = (
    "# Adversarial — {kind}\n\n"
    "Read it together with the shared protocol in [`adversarial.md`](adversarial.md).\n\n"
    "## {heading}\n\n"
    "Attack the {kind} artifact until something it promises stops being true.\n"
)


def added_recipe(kind: str) -> str:
    """`ADDED_RECIPE` filled in for `kind`."""
    return ADDED_RECIPE.format(kind=kind, heading=kind.capitalize())


# --- A5 boundary: no file hand-lists a routed recipe ------------------------

def test_no_new_file_hand_lists_a_routed_recipe() -> None:
    """Nothing outside the allowed places writes a recipe's name or the
    name of its test module. An unrouted kind's names count too: they are what
    a past removal would have left behind.

    A file that writes one would be left dangling by that kind's removal. The
    removal rewrites the kind's routing row and deletes the recipe with its
    own test file, and `docs/loom/` records where a rule lived at a commit
    already made. Everywhere else the count is zero, in the protocol's prose
    and the other recipes too.
    """
    routed = routed_recipes()
    assert routed, "the routing table names no recipe file"
    hand_listing: set[str] = set()
    for recipe in [*routed, *(f"{RECIPE_STEM}{kind}.md" for kind in unrouted_types())]:
        own_test = recipe_test_module(recipe)
        texts = files_beside(recipe)
        if recipe in routed:  # an unrouted kind has no test module left either
            texts.pop(f"{SCRIPTS}/{own_test}", None)
        protocol = str(PROTOCOL.relative_to(ROOT))
        for kind in routed.get(recipe, ()):
            texts[protocol] = texts[protocol].replace(f"| `{kind}` | [`{recipe}`]({recipe}) |", "")
        hand_listing |= {rel for rel, text in texts.items() if recipe in text or own_test in text}
    assert hand_listing == set(), sorted(hand_listing)


# --- A4: no check depends on which kinds exist or on a recipe's wording -----

# The first two words of a paragraph, a bullet or a later sentence.
_SENTENCE_START = re.compile(r'(?m)((?:^- |^\n|[.?!]\s+)[*"(]*)(\w+)(\s+)(\w+)')


@pytest.mark.parametrize("removed", sorted(routed_recipes()))
def test_no_check_breaks_when_kinds_are_edited_added_and_removed(
    removed: str, tmp_path: Path, request: pytest.FixtureRequest
) -> None:
    """In one copy, `removed` is taken away, every other recipe has the first
    two words of its sentences exchanged and every unrouted kind gets a recipe.
    The checks that read these documents must still pass there."""
    shutil.copytree(ROOT / "loom-code", tmp_path / "loom-code",
                    ignore=shutil.ignore_patterns("__pycache__"))
    shutil.copy2(ROOT / "AGENTS.md", tmp_path)
    folder = tmp_path / REFERENCES.relative_to(ROOT)
    tests = tmp_path / SCRIPTS
    (folder / removed).unlink()
    (tests / recipe_test_module(removed)).unlink(missing_ok=True)
    protocol = folder / PROTOCOL.name
    protocol.write_text(protocol.read_text(encoding="utf-8").replace(
        f"[`{removed}`]({removed})", NO_RECIPE), encoding="utf-8")
    for path in folder.glob(f"{RECIPE_STEM}*.md"):
        text, swaps = _SENTENCE_START.subn(r"\1\4\3\2", path.read_text(encoding="utf-8"))
        assert swaps, path
        path.write_text(text, encoding="utf-8")
    for kind in unrouted_types():
        _add_kind(folder, kind, f"{RECIPE_STEM}{kind}.md", added_recipe(kind))

    # The copy has no `.git`, and some of these checks list the tracked files.
    git_dir = subprocess.run(["git", "rev-parse", "--absolute-git-dir"], cwd=ROOT,
                             capture_output=True, text=True, check=True).stdout.strip()
    targets = [*sorted(tests.glob("test_adversary_*.py")),
               *(tests / name for name in ("test_build_mechanical_checks.py",
                                           "test_review_convergence_contract.py",
                                           "test_module_criteria_text.py"))]
    run = subprocess.run(
        # `-k` keeps the copy from copying itself again.
        [sys.executable, "-m", "pytest", "-q", "-rfE", "-p", "no:cacheprovider",
         "-k", f"not {request.node.originalname}", *map(str, targets)],
        cwd=tmp_path, capture_output=True, text=True, timeout=300,
        env={**os.environ, "GIT_DIR": git_dir, "PYTHONDONTWRITEBYTECODE": "1"},
    )
    assert run.returncode == 0, run.stdout + run.stderr
