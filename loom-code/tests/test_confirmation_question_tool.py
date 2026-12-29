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
PLACES = (
    "loom-design/skills/capture-intent/SKILL.md",
    "loom-design/skills/write-spec/references/product-confirmation.md",
    "loom-code/skills/write-plan/references/confirm-intent.md",
    "loom-code/skills/write-plan/references/self-written-spec.md",
    "loom-code/skills/ship/references/result-message.md",
)
PARTS = {
    "tool": r"\bsend this message, then ask for (the yes|acceptance)\b[^.;]* with the host's question tool when it is available",
    "fallback": r"\botherwise end the message with that question",
    "stakes": r"\bthe question itself states what is being decided and what yes leads to",
}
NEGATION = re.compile(r"\b(not|never|no|without|cannot)\b|n't\b")
OLD_ENDING = re.compile(r"\bend(ing)? the message with the question asking\b")
OTHER_NAMES = re.compile(r"loom-workflow|askuserquestion|request_user_input|ask_question")

RULE = (
    "Send this message, then ask for the yes with the host's question tool when "
    "it is available; otherwise end the message with that question. The question "
    "itself states what is being decided and what yes leads to."
)


def normalise(text: str) -> str:
    return re.sub(r"\s+", " ", text.replace("*", "")).casefold()


def rule_sentences(text: str) -> dict[str, str]:
    """The affirmative sentence carrying each part of the rule."""
    sentences = re.split(r"(?<=[.?!])\s", normalise(text))
    return {
        part: sentence
        for part, pattern in PARTS.items()
        for sentence in sentences
        if re.search(pattern, sentence) and not NEGATION.search(sentence)
    }


@pytest.mark.parametrize("place", PLACES)
def test_confirmation_carries_the_whole_rule(place: str):
    text = (REPO / place).read_text(encoding="utf-8")
    found = rule_sentences(text)
    assert set(found) == set(PARTS), place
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
