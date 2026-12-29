from __future__ import annotations

import re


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
_STATUS_VALUE = re.compile(r"status[\W_]*?[:：][\s:：|*_`]*([^|]*)", re.IGNORECASE)


def _status_claim(line: str) -> bool:
    """Whether the line, with all Markdown punctuation reduced to spaces,
    opens with the `Verification status:` label."""
    normalized = re.sub(r"[^\w:]+|_", " ", line.casefold().replace("：", ":")).strip()
    return _STATUS_CLAIM.match(normalized) is not None


def validate_stated_status(body: str, status: str) -> str | None:
    """Every visible status claim, in any Markdown dress, states `status`:
    its value (past the label's separators, up to the next cell border,
    trimmed of whitespace and `*_`|`) equals it exactly; a body without such
    a claim, or a label with no value such as a table header, is not judged."""
    prefix = STATUS_PREFIXES[0]
    for line in _body_sections(body, strip_comments=True)[1]:
        stated = line.strip()
        if not _status_claim(line):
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
    visible: set[str] = set()
    for heading, lines in _body_sections(body, strip_comments=True)[0]:
        if heading != "Verification":
            continue
        for line in lines:
            if re.match(r"^ {0,3}#{1,2}(?:[ \t]|$)", line):
                break
            visible.add(line.strip())
    for reason in reasons:
        line = f"{NO_PROGRAM_LABEL} {reason}"
        if line not in visible:
            return ("the attestation records that the adversarial step left no program; "
                    "the body must carry exactly this bare line under the Verification "
                    f"heading:\n{line}")
    return None


# Read left to right as CommonMark does: an escaped backtick opens nothing,
# and a code span closes at the next backtick run of the same length. Only a
# span closed on its own line is recognised; one across lines needs state
# carried between lines.
_COMMENT_OR_CODE = re.compile(
    r"\\[\\`]|(?P<ticks>`+)(?!`).*?(?<!`)(?P=ticks)(?!`)|`+|(?P<comment><!--)"
)


def _visible_part(line: str, in_comment: bool) -> tuple[str, bool]:
    """The line with HTML comment text removed, and whether a comment is
    still open at its end. A comment opener inside inline code is text."""
    visible = ""
    while line:
        if in_comment:
            end = line.find("-->")
            if end < 0:
                return visible, True
            line, in_comment = line[end + 3:], False
        else:
            start = next((token.start() for token in _COMMENT_OR_CODE.finditer(line)
                          if token["comment"]), -1)
            if start < 0:
                return visible + line, False
            visible, line, in_comment = visible + line[:start], line[start + 4:], True
    return visible, in_comment


def _body_sections(
    body: str, strip_comments: bool = False
) -> tuple[list[tuple[str, list[str]]], list[str]]:
    """Top-level `## ` sections and every line outside fenced code; with
    `strip_comments`, HTML comments outside fenced code are removed first."""
    sections: list[tuple[str, list[str]]] = []
    outside_fences: list[str] = []
    fence: tuple[str, int] | None = None
    in_comment = False
    for line in body.splitlines():
        # A fence is read from the line as written, so a comment opener after
        # it is fence text, and none starts on a line a comment begins or
        # covers. A backtick after the opening run makes the line inline code.
        marker = None if in_comment else re.match(
            r"^ {0,3}(`{3,}(?!.*`)|~{3,})(.*)$", line)
        # Nor does a heading start on such a line, whatever follows the comment.
        opens_heading = not in_comment and line.startswith("## ")
        if strip_comments and fence is None and marker is None:
            line, in_comment = _visible_part(line, in_comment)
        if marker and fence is None:
            token = marker.group(1)
            fence = (token[0], len(token))
            continue
        if marker and fence is not None:
            token, suffix = marker.group(1), marker.group(2)
            if token[0] == fence[0] and len(token) >= fence[1] and not suffix.strip():
                fence = None
            continue
        if fence is not None:
            continue
        outside_fences.append(line)
        heading = re.fullmatch(r"## ([^#\n].*)", line)
        if heading and opens_heading:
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
