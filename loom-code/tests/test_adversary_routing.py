"""The routing table sends each artifact type to the recipe that attacks it.

Acceptance 4, 5 and 7 of
`docs/loom/intent/2026-09-18-modular-adversary-recipes.md`.

The cases this module makes:

- protocol-plus-kind-is-complete (A7 positive): the adversary contract names
  the protocol; that each recipe points back at it is
  `test_adversary_recipe_shape.py`'s check;
- unrouted-kind-detected (A7 negative): every artifact type of the
  repository's own vocabulary has a row, a type with no recipe says so in
  its own row rather than being absent, and a row naming a file that is not
  there is caught;
- no-file-hand-lists-a-recipe (A5 boundary): nothing outside the reference
  folder, the recipe's own test module and the change records writes the name
  of a routed recipe or of its test module, so a kind's removal leaves no
  reference behind.

That giving a kind a recipe is one file plus one row (A4) is performed on a
copy of the reference folder in `test_adversary_recipe_shape.py`, with the
helpers defined here.
"""
from __future__ import annotations

import re
import subprocess
from pathlib import Path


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


def _add_kind(folder: Path, kind: str, recipe: str, body: str) -> None:
    """Give `kind` a recipe: write the file, and point its row at it."""
    (folder / recipe).write_text(body, encoding="utf-8")
    protocol = folder / "adversarial.md"
    text = protocol.read_text(encoding="utf-8")
    rows = [line for line in text.splitlines() if _ROW.match(line.strip())]
    old = next(line for line in rows if _cell(line.strip().strip("|").split("|")[0]) == kind)
    new = f"| `{kind}` | [`{recipe}`]({recipe}) |"
    protocol.write_text(text.replace(old, new), encoding="utf-8")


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
    """Every tracked text file, by path, that `recipe` shares the repository
    with: all but the recipe, its own test module and the change records."""
    result = subprocess.run(
        ["git", "ls-files", "-z"], cwd=ROOT, capture_output=True, text=True
    )
    assert result.returncode == 0, result.stderr
    own = {str((REFERENCES / recipe).relative_to(ROOT)), f"{SCRIPTS}/{recipe_test_module(recipe)}"}
    texts: dict[str, str] = {}
    for rel in result.stdout.split("\0"):
        if rel in own or rel.startswith(_CHANGE_RECORDS) or not (ROOT / rel).is_file():
            continue
        try:
            texts[rel] = (ROOT / rel).read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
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
    """Nothing outside the three allowed places writes a routed recipe's name
    or the name of its test module.

    A file that writes one would be left dangling by that kind's removal. The
    reference folder holds the routing table itself, a recipe's own test file
    is deleted with the recipe, and `docs/loom/` records where a rule lived at
    a commit already made. Everywhere else the count is zero, so a file that
    starts hand-listing one fails here.
    """
    recipes = routed_recipes()
    assert recipes, "the routing table names no recipe file"
    references = f"{REFERENCES.relative_to(ROOT)}/"
    hand_listing = {
        rel
        for recipe in recipes
        for rel, text in files_beside(recipe).items()
        if not rel.startswith(references)
        and (recipe in text or recipe_test_module(recipe) in text)
    }
    assert hand_listing == set(), sorted(hand_listing)
