from __future__ import annotations

from loom_checker.helpers import UsageError
from loom_checker.helpers import is_real_date
from loom_checker.helpers import kickoff_defaults, read_text
from loom_checker.reviewers import default_outside_family
from pathlib import Path
import re
import unicodedata


def check_standing_silence(repo: Path) -> bool:
    return kickoff_defaults(repo).get("standing-docs", "").strip() == "waived"


def check_standing_warn(principles, design, architecture, waived: bool, err) -> bool:
    missing = [
        name
        for name, path in (
            ("PRINCIPLES.md", principles),
            ("DESIGN.md", design),
            ("ARCHITECTURE.md", architecture),
        )
        if path is None
    ]
    if missing and not waived:
        for line in STANDING_WARN:
            err.write(line.format(missing=" or ".join(missing)) + "\n")
        return True
    return False


def check_second_vendor(repo: Path) -> list[tuple[str, str]]:
    path = repo / "docs/loom/KICKOFF-DEFAULTS.md"
    try:
        default_outside_family(read_text(path) if path.is_file() else "")
    except UsageError as error:
        return [("standing.second-vendor-valid", str(error))]
    return []


def check_product_principles(repo: Path, front, principles) -> list[tuple[str, str]]:
    if front.get("kind", "").strip() != "product":
        return []
    if principles is None:
        return [(
            "standing.product-principles-reject",
            "kind: product but this repo has no PRINCIPLES.md; "
            "a waiver silences the WARN only, never this rejection.",
        )]
    reason = unratified_reason(read_text(principles))
    if reason:
        return [(
            "standing.product-principles-reject",
            f"{principles.relative_to(repo)} {reason}, so it was never ratified.",
        )]
    return []


STANDING_WARN = (
    "WARN: this repo has no {missing} yet.",
    "WARN: without it, the closing-review station cannot check any change against it.",
    "WARN: say the word and I will write one; to stop seeing this, record "
    "`standing-docs: waived — <reason> (<date>)` in docs/loom/KICKOFF-DEFAULTS.md.",
)


RATIFIED_BY_ANY = re.compile(r"^ratified-by:.*$", re.MULTILINE)


RATIFIED_BY = re.compile(r"^ratified-by:\s*\S.+\s(\d{4}-\d{2}-\d{2})\s*$", re.MULTILINE)


NON_NEGOTIABLES = re.compile(r"^##\s+non-negotiables\b", re.IGNORECASE)


LIST_ITEM = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+\S")


LIST_MARKER = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+")


PUNCTUATION = re.compile(r"[^\w\s]+")


MIN_WORDS_PER_ITEM = 3


# One Chinese or Japanese character: iteration marks and U+3007, hiragana,
# katakana with its long mark, and Han with extensions and compatibility forms.
CJK_CHAR = re.compile(
    r"([\u3005-\u3007\u303b\u3041-\u3096\u309d-\u309f\u30a1-\u30fa\u30fc-\u30ff"
    r"\u31f0-\u31ff\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff"
    r"\U00020000-\U0003ffff])"
)


# In an item holding such a character, `_` is punctuation too.
CJK_PUNCTUATION = re.compile(r"[\W_]+")


# Two Chinese or Japanese characters count as one word, rounded up.
MIN_CJK_CHARS_PER_ITEM = 2 * MIN_WORDS_PER_ITEM - 1


MIN_NON_NEGOTIABLES = 3


def normalise_item(line: str) -> str:
    body = LIST_MARKER.sub("", line)
    # NFKC gives composed, decomposed and half-width kana one form.
    folded = unicodedata.normalize("NFKC", body)
    if CJK_CHAR.search(folded):
        spaced = CJK_PUNCTUATION.sub(" ", folded.lower())
        return re.sub(rf" ?{CJK_CHAR.pattern} ?", r"\1", spaced).strip()
    return " ".join(PUNCTUATION.sub(" ", body.lower()).split())


def word_count(item: str) -> int:
    """Space-separated words, plus one per two Chinese or Japanese characters."""
    words = len(CJK_CHAR.sub(" ", item).split())
    return words + (len(CJK_CHAR.findall(item)) + 1) // 2


def substantive_non_negotiables(body: str) -> list[str]:
    """The normalised items that actually say something, de-duplicated.

    An item under three words (five characters in Chinese or Japanese, which
    put no spaces between words) is a slogan, not a commitment, and two items
    that normalise to the same string are one item typed twice -- counting
    raw lines let `it must be fast` three times ratify a constitution
    (W2 adversary P04)."""
    seen: set[str] = set()
    kept: list[str] = []
    for line in body.splitlines():
        if not LIST_ITEM.match(line):
            continue
        item = normalise_item(line)
        if word_count(item) < MIN_WORDS_PER_ITEM or item in seen:
            continue
        seen.add(item)
        kept.append(item)
    return kept


def unratified_reason(text: str) -> str | None:
    """Ratified is two things, not one (concept-model §8): the signature
    line AND a Non-negotiables section with something in it. A signature over
    an empty document ratifies nothing, so the section is counted here."""
    match = RATIFIED_BY.search(text)
    if not match:
        if RATIFIED_BY_ANY.search(text):
            return (
                "carries a `ratified-by:` line that is not a signature; the "
                "grammar is `ratified-by: <name> <YYYY-MM-DD>` (a name, one "
                "space, an ISO date) -- a placeholder ratifies nothing"
            )
        return "carries no `ratified-by: <name> <date>` line"
    if not is_real_date(match.group(1)):
        return (
            f"names {match.group(1)!r} on its `ratified-by:` line, which is "
            "not a real date"
        )
    body, inside = [], False
    for line in text.splitlines():
        if line.startswith("## "):
            inside = bool(NON_NEGOTIABLES.match(line))
            continue
        if inside:
            body.append(line)
    items = len(substantive_non_negotiables("\n".join(body)))
    if items < MIN_NON_NEGOTIABLES:
        return (
            "has no `## Non-negotiables` section carrying at least "
            f"{MIN_NON_NEGOTIABLES} list items that are each at least "
            f"{MIN_WORDS_PER_ITEM} words long (at least "
            f"{MIN_CJK_CHARS_PER_ITEM} characters in Chinese or Japanese) "
            "and distinct from one another "
            f"(found {items})"
        )
    return None


def find_standing_doc(repo: Path, name: str) -> Path | None:
    """Repo root first, then docs/loom/ -- both are in use in the wild."""
    for candidate in (repo / name, repo / "docs" / "loom" / name):
        if candidate.is_file():
            return candidate
    return None
