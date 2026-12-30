"""Each fixed confirmation is asked through the host's question tool.

loom-design and loom-code cannot read each other's files at run time, so every
place that ends a confirmation message carries the rule itself.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[2]
TEMPLATE = "loom-design/skills/capture-intent/references/confirmation-ready-template.md"
SPEC = "loom-design/skills/write-spec/references/product-confirmation.md"
SELF_WRITTEN_SPEC = "loom-code/skills/write-plan/references/self-written-spec.md"
PLACES = (
    "loom-design/skills/capture-intent/SKILL.md",
    SPEC,
    "loom-code/skills/write-plan/references/confirm-intent.md",
    SELF_WRITTEN_SPEC,
    "loom-code/skills/ship/references/result-message.md",
)
PARTS = {
    "tool": r"\bsend this message, then ask for (the yes and any choice|acceptance) with the host's question tool when it is available",
    "fallback": r"\botherwise end the message with that question",
    "stakes": r"\bthe question itself states what is being decided and what yes leads to",
}
# The dialog replaced this long message, so its rule is two ordered steps and
# its question repeats the behaviour being confirmed.
SPEC_PARTS = {
    "message": r"\bin one turn: 1\. write this whole message as reply text: the question tool shows only its question",
    "tool": r"\b2\. ask for the yes and any choice with the host's question tool when it is available",
    "fallback": PARTS["fallback"],
    "stakes": r"\bthe question itself states what is being decided, naming each operation with what the user will see, "
    r"its error cases included, and what yes leads to",
}
NEGATION = re.compile(r"\b(not|never|no|without|cannot)\b|n't\b")
OLD_ENDING = re.compile(r"\bend(ing)? the message with the question asking\b")
OTHER_NAMES = re.compile(r"loom-workflow|askuserquestion|request_user_input|ask_question")

RULE = (
    "Send this message, then ask for the yes and any choice with the host's "
    "question tool when it is available; otherwise end the message with that question. The question "
    "itself states what is being decided and what yes leads to."
)
SPEC_RULE = (
    "Ask in this order, in one turn: 1. Write this whole message as reply text: "
    "the question tool shows only its question. 2. Ask for the yes and any "
    "choice with the host's question tool when it is available; otherwise end the message with "
    "that question. The question itself states what is being decided, naming each "
    "operation with what the user will see, its error cases included, and what "
    "yes leads to."
)


def normalise(text: str) -> str:
    return re.sub(r"\s+", " ", text.replace("*", "")).casefold()


def rule_sentences(text: str, parts: dict[str, str] = PARTS) -> dict[str, str]:
    """The affirmative sentence carrying each part of the rule.

    A list number stays attached to its step, so a pattern can pin the order.
    """
    sentences = re.split(r"(?<=[.?!])(?<!\b\d\.)\s", normalise(text))
    return {
        part: sentence
        for part, pattern in parts.items()
        for sentence in sentences
        if re.search(pattern, sentence) and not NEGATION.search(sentence)
    }


@pytest.mark.parametrize("place", PLACES)
def test_confirmation_carries_the_whole_rule(place: str):
    text = (REPO / place).read_text(encoding="utf-8")
    parts = SPEC_PARTS if place in (SPEC, SELF_WRITTEN_SPEC) else PARTS
    found = rule_sentences(text, parts)
    assert set(found) == set(parts), place
    assert not OLD_ENDING.search(normalise(text)), place
    assert not OTHER_NAMES.search(" ".join(found.values())), place


def test_template_leaves_the_ending_to_step_4():
    text = normalise((REPO / TEMPLATE).read_text(encoding="utf-8"))
    assert "state it and ask for the yes as step 4 says" in text
    assert not OLD_ENDING.search(text)


@pytest.mark.parametrize(
    ("text", "parts"),
    [
        (RULE, {"tool", "fallback", "stakes"}),
        (RULE.replace("Send this", "Do not send this"), {"stakes"}),
        (RULE.replace("itself states", "itself never states"), {"tool", "fallback"}),
        ("End the message with the question asking for the yes.", set()),
    ],
    ids=["affirmative", "negated-tool", "negated-stakes", "old-ending"],
)
def test_matcher_accepts_affirmative_and_rejects_negated(text: str, parts: set[str]):
    assert set(rule_sentences(text)) == parts


@pytest.mark.parametrize(
    ("old", "new", "lost"),
    [
        ("", "", set()),
        ("Write this whole message as reply text: the question tool shows only its question.", "", {"message"}),
        ("Write this", "Do not write this", {"message"}),
        (", naming each operation with what the user will see, its error cases included,", "", {"stakes"}),
        (", its error cases included,", "", {"stakes"}),
        ("naming each", "never naming each", {"stakes"}),
    ],
    ids=["affirmative", "message-removed", "message-negated", "behaviour-removed", "errors-removed", "behaviour-negated"],
)
def test_spec_matcher_needs_the_message_and_the_behaviour(old: str, new: str, lost: set[str]):
    assert old in SPEC_RULE
    found = rule_sentences(SPEC_RULE.replace(old, new, 1), SPEC_PARTS)
    assert set(SPEC_PARTS) - set(found) == lost
