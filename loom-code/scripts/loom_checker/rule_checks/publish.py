from __future__ import annotations

import re
from collections.abc import Iterator


CONTEXTUAL_PR_HEADINGS = (
    "Context", "Intended outcome", "Scope", "Decisions", "Implementation",
    "Behaviour change", "Verification", "Risks and rollback", "Follow-ups",
)


# Ship's own lines. Publish refuses a `Verification status:` line that
# differs from the status it computes (`validate_stated_status`); CI still
# recomputes the status itself.
STATUS_PREFIXES = ("Verification status:", "Skipped by instruction:")


# Only `:` or `：` separates the label from its value: a table cell border
# cannot, since one line cannot tell a header row from a data row. The value
# runs from past the separators and emphasis to the next cell border.
_STATUS_CLAIM = re.compile(r"^(?:\d+ )?(?:x )?verification status ?:")
_MODEL_CLAIM = re.compile(r"^(?:\d+ )?(?:x )?reviewer model ?:")
_STATUS_VALUE = re.compile(r"status[\W_]*?[:：][\s:：|*_`]*([^|]*)", re.IGNORECASE)


def _plain(line: str) -> str:
    """The line in lower case with all Markdown punctuation reduced to spaces,
    so that a label is found in any dress."""
    return re.sub(r"[^\w:]+|_", " ", line.casefold().replace("：", ":")).strip()


def validate_stated_status(body: str, status: str) -> str | None:
    """Every visible status claim, in any Markdown dress, states `status`:
    its value (past the label's separators, up to the next cell border,
    trimmed of whitespace and `*_`|`) equals it exactly; a body without such
    a claim, or a label with no value such as a table header, is not judged."""
    prefix = STATUS_PREFIXES[0]
    for line in _body_sections(body, strip_comments=True)[1]:
        stated = line.strip()
        if not _STATUS_CLAIM.match(_plain(line)):
            continue
        # Detection casefolds; the raw line may not match (a ligature such
        # as "ﬆ"), and a claim whose value cannot be parsed is refused.
        parsed = _STATUS_VALUE.search(line)
        value = parsed.group(1).strip(" \t*_`|") if parsed else None
        if value is None or (value and value != status):
            return (f"PR body states '{stated}'; the body must carry exactly this "
                    f"bare line:\n{prefix} {status}")
    return None


NO_PROGRAM_LABEL = "Adversarial outcome: no program —"


def validate_disclosed_outcome(body: str, reasons: list[str]) -> str | None:
    """Each recorded no-program reason appears as its own bare visible line
    `Adversarial outcome: no program — <reason>` under `## Verification`;
    any level-1 or level-2 ATX heading ends that section."""
    visible = _bare_lines(body, "## Verification")
    for reason in reasons:
        line = f"{NO_PROGRAM_LABEL} {reason}"
        if line not in visible:
            return ("the attestation records that the adversarial step left no program; "
                    "the body must carry exactly this bare line under the Verification "
                    f"heading:\n{line}")
    return None


def validate_model_labels(text: str, labels: list[str], *, report: bool = False) -> str | None:
    """Each of `labels` is its own bare visible line in the PR body under
    `## Verification`, or in the acceptance test report above its first `## `
    heading, and no other visible line of the document starts as a model label;
    a decorated one counts as another. In a table row only the first cell can,
    so that a row about these lines is not one."""
    place = ("the acceptance test report at HEAD, above its first `## ` heading," if report
             else "the PR body, under the Verification heading,")
    placed = _bare_lines(text, None if report else "## Verification")
    lines = [line.strip() for line, _level in _read_lines(text, strip_comments=True)]
    extra = [line for line in dict.fromkeys(lines) if line not in labels
             and _MODEL_CLAIM.match(_plain(line.lstrip("|").partition("|")[0]))]
    if not extra and set(labels) <= set(placed):
        return None
    return (f"{place} must carry exactly these reviewer model lines, each as its own bare line:\n"
            + "\n".join(labels or ["(none)"])
            + ("\nremove these lines, wherever they are:\n" + "\n".join(extra) if extra else "")
            + "\ncopy them unchanged" + (" and commit the report" if report else ""))


def _bare_lines(text: str, heading: str | None) -> list[str]:
    """The visible lines, trimmed, under this level-2 heading up to the next
    level-1 or level-2 one; with None, those above the first level-2 heading."""
    lines, inside = [], heading is None
    for line, level in _read_lines(text, strip_comments=True):
        if level == 2 or (level == 1 and heading is not None):
            inside = line == heading
        elif inside:
            lines.append(line.strip())
    return lines


# A line that starts an HTML block; an autolink is not HTML.
_HTML_START = re.compile(r" {0,3}<(?![A-Za-z][\w.+-]*:[^\s<>]*>)[A-Za-z/!?]")
_COMMENT = r"<!--.*?-->"
# Read left to right as CommonMark does: an escaped backtick opens nothing,
# and a code span closes at the next backtick run of the same length. Only a
# span closed on its own line is recognised.
_CODE_OR_COMMENT = re.compile(
    rf"(\\[\\`]|(?P<ticks>`+)(?!`).*?(?<!`)(?P=ticks)(?!`)|`+)|{_COMMENT}")
_FENCE = re.compile(r" {0,3}(`{3,}(?!.*`)|~{3,})(.*)$")
_HEADING = re.compile(r" {0,3}(#{1,6})(?:[ \t]|$)")


def _visible_part(line: str, in_comment: bool) -> tuple[str, bool]:
    """The line with HTML comment text removed, and whether a comment is
    still open at its end. Only a line that starts an HTML block can leave
    one open, and backticks there are not code. On any other line a comment
    closes on that line or is text, as is one inside inline code."""
    if in_comment:
        _hidden, closer, line = line.partition("-->")
        if not closer:
            return "", True
    elif _HTML_START.match(line):
        *before, last = re.split(_COMMENT, line)
        last, opener, _hidden = last.partition("<!--")
        return "".join(before) + last, bool(opener)
    return _CODE_OR_COMMENT.sub(r"\1", line), False


def _read_lines(body: str, strip_comments: bool) -> Iterator[tuple[str, int]]:
    """Every line outside fenced code with its ATX heading level, 0 for text;
    with `strip_comments`, HTML comments are removed from the line.

    The one place that decides what a line is, from the line as written and
    whether a fence or comment is open. A caller must not decide again from
    the returned text: a removed comment no longer shows there.

    Known limit: HTML blocks are not followed across lines, which needs a
    Markdown parser. On a later line of such a block that does not itself
    start with a tag, a comment opener hides nothing after it and a fence is
    read as a fence; a heading there counts too, though GitHub hides it."""
    fence, in_comment = "", False
    for line in body.splitlines():
        marker = _FENCE.match(line)
        if fence:
            if marker and marker[1].startswith(fence) and not marker[2].strip():
                fence = ""
            continue
        # No fence or heading starts on a line a comment begins or covers. A
        # comment opener after a fence is fence text.
        if marker and not in_comment:
            fence = marker[1]
            continue
        heading = None if in_comment else _HEADING.match(line)
        if strip_comments:
            line, in_comment = _visible_part(line, in_comment)
        yield line, len(heading[1]) if heading else 0


def _body_sections(
    body: str, strip_comments: bool = False
) -> tuple[list[tuple[str, list[str]]], list[str]]:
    """Top-level `## ` sections and every line outside fenced code; with
    `strip_comments`, HTML comments outside fenced code are removed first."""
    sections: list[tuple[str, list[str]]] = []
    outside_fences: list[str] = []
    for line, level in _read_lines(body, strip_comments):
        outside_fences.append(line)
        heading = re.fullmatch(r"## ([^#\n].*)", line) if level == 2 else None
        if heading:
            sections.append((heading.group(1), []))
        elif sections:
            sections[-1][1].append(line)
    return sections, outside_fences


def _heading_fault(headings: list[str]) -> str | None:
    """The first heading that breaks "the nine, exactly once, in order"."""
    for index, found in enumerate(headings):
        if found not in CONTEXTUAL_PR_HEADINGS:
            return f'heading "{found}" is not one of the nine contextual headings'
        if found in headings[:index]:
            return f'heading "{found}" is duplicated'
        expected = CONTEXTUAL_PR_HEADINGS[index] if index < len(CONTEXTUAL_PR_HEADINGS) else None
        if found == expected:
            continue
        if expected is not None and expected not in headings:
            return f'heading "{expected}" is missing'
        return f'heading "{found}" is out of order'
    if len(headings) < len(CONTEXTUAL_PR_HEADINGS):
        return f'heading "{CONTEXTUAL_PR_HEADINGS[len(headings)]}" is missing'
    return None


def _empty(heading: str, visible: str) -> bool:
    alphanumeric_count = sum(character.isalnum() for character in visible)
    one_ascii_token = re.fullmatch(r"\s*[A-Za-z]+[.!?:;,-]*\s*", visible) is not None
    template_placeholder = re.fullmatch(r"\s*<[^>\n]+>\s*", visible) is not None
    sentinel = (
        heading == "Follow-ups"
        and re.sub(r"[\W_]+", "", visible).casefold() == "none"
    )
    return (alphanumeric_count < 8 or one_ascii_token or template_placeholder) and not sentinel


def _structure_fault(sections: list[tuple[str, list[str]]]) -> str | None:
    fault = _heading_fault([heading for heading, _content in sections])
    if fault:
        return fault
    for heading, lines in sections:
        visible = "\n".join(lines)
        # A link or image renders its text, never its target.
        link_text = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", visible)
        if _empty(heading, visible) or _empty(heading, link_text):
            return f'heading "{heading}" is empty'
    return None


def validate_contextual_pr_body(body: str) -> str | None:
    """Recompute the structural PR-body floor; semantic truth stays review-owned.

    Headings are judged as written and again as rendered (HTML comments
    removed), so a commented heading never helps. Emptiness is judged as
    rendered, with links read as their text. The chain-of-thought claim is
    looked for in both views: an opener that never closes renders as text
    but hides the rest of the rendered view."""
    written, written_lines = _body_sections(body)
    rendered, rendered_lines = _body_sections(body, strip_comments=True)
    fault = _heading_fault([heading for heading, _content in written]) or _structure_fault(
        rendered
    )
    if fault:
        return fault
    closed_comments_removed = re.sub(
        r"<!--.*?-->", " ", "\n".join(written_lines), flags=re.DOTALL
    )
    for visible_body in ("\n".join(rendered_lines), closed_comments_removed):
        if re.search(
            r"\b(?:private|hidden)(?:\s+or\s+(?:private|hidden))?\s+chain-of-thought\b",
            visible_body,
            flags=re.IGNORECASE,
        ):
            return "PR body must not claim to expose private or hidden chain-of-thought"
    return None
