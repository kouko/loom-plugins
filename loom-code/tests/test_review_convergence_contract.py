import re
from pathlib import Path

from loom_checker.attestation import adversarial_route
from prose_pin import affirms, has_negation, pins_exact_sentence, split_sentences


ROOT = Path(__file__).resolve().parents[2]
SKILL = ROOT / "loom-code/skills/closing-review"
ENTRY = (SKILL / "SKILL.md").read_text(encoding="utf-8")
PROCEDURES = {
    key: (SKILL / path).read_text(encoding="utf-8")
    for key, path in re.findall(r"^\| ([\w-]+) \| .*?\]\((references/[^)]+)\) \|$", ENTRY, re.M)
}
REVIEW = "\n".join([ENTRY, *PROCEDURES.values()])
# The attack protocol's own structure is checked in test_adversary_protocol.py
# (a one-home scan and the return-block keys; its wording is not pinned); this
# module keeps the station's text.
REVIEWER = (ROOT / "loom-code/agents/reviewer.md").read_text(encoding="utf-8")
REVIEW_WORDS = " ".join(REVIEW.split())
CONTRACT = " ".join((REVIEW + "\n" + REVIEWER).split())


_BARS_OUTSIDE_VENDOR = re.compile(
    r"\b(?:probes?|runs?|has|supports?) (?:no|nothing)\b"
    r"|(?:\b(?:cannot|never|not)|n't) (?:\w+ ){0,2}(?:run|probe|use|supported)\b"
    r"|\bunavailable\b|\bwithout (?:[\w-]+ ){0,3}(?:vendor|review)",
    re.IGNORECASE,
)


def _antigravity_bars(text: str) -> list[str]:
    """Sentences saying an Antigravity host cannot run or probe an outside vendor."""
    return [s for s in split_sentences(" ".join(text.split()))
            if re.search(r"\b(?:antigravity|agy)\b", s, re.IGNORECASE) and _BARS_OUTSIDE_VENDOR.search(s)]


def test_unusable_vendor_is_reported_and_antigravity_hosts_are_not_barred() -> None:
    # The rule lives in the one procedure that is read for a selected vendor.
    route = re.search(r"gate: review\.external-dispatch -->.*?\]\((references/[^)]+)\)", ENTRY, re.S)
    assert route
    dispatch = (SKILL / route.group(1)).read_text(encoding="utf-8")
    policy = (ROOT / "loom-code/skills/write-plan/references/second-vendor.md").read_text(encoding="utf-8")

    for barred in ("An agy host probes no vendor.", "On Antigravity CLI, do not probe other vendors.",
                   "A fixed CLI cannot run on Antigravity CLI.",
                   "Outside review is unavailable on Antigravity CLI.",
                   "On an agy host, continue without a second vendor."):
        assert _antigravity_bars(barred), barred
    assert not _antigravity_bars("Never infer a family from a CLI's name: `agy` runs models from several.")
    assert _antigravity_bars(policy) == []
    assert _antigravity_bars(dispatch) == []

    pin = ("report", "the blocker", "selected vendor is unusable")
    sample = "When the selected vendor is unusable or its run fails, report the blocker;"
    assert affirms(sample, *pin)
    assert not affirms(sample.replace("report", "do not report"), *pin)
    flat = " ".join(dispatch.split())
    assert affirms(flat, *pin)
    assert pins_exact_sentence(flat, "never silently drop the second vendor.")


def test_planned_input_checked_before_reviewers_are_dispatched() -> None:
    dispatch = PROCEDURES["dispatch"]
    check = dispatch.index("finalize-review <change-id> --check --input")
    assert check < dispatch.index("Dispatch nobody until it exits 0")


def test_probe_evidence_trigger_covers_every_reviewer_route() -> None:
    assert "an artifact is neither `.py` nor `.sh`, or its command runs `unittest`" in " ".join(ENTRY.split())
    forms = ("{a}", "bash {a}", "bash run.sh {a}", "env A=1 {a}", "env -i bash {a}", "python3 -m pytest {a}")
    routes = {(suffix, form): adversarial_route(form.format(a=f"p/x{suffix}"), f"p/x{suffix}", ROOT)[0]
              for suffix in (".py", ".sh", ".java", ".swift", "") for form in forms}
    assert routes[(".java", "bash run.sh {a}")] == "reviewer"
    assert not [key for key, route in routes.items() if route == "reviewer" and key[0] in (".py", ".sh")]


def test_report_enters_worktree_only_after_running_suite_passes() -> None:
    acceptance = _flat_procedure("acceptance")
    overlap = acceptance.split("complete package suite still running", 1)[1]
    assert "Until the suite ends, write nothing in the worktree, make no commit and do not move HEAD" in overlap
    assert affirms(overlap, "place", "commit", "When the suite passes")
    assert affirms(overlap, "return", "to Build", "On any other end")
    assert "a suite still running has not passed" in " ".join(ENTRY.split())


def test_review_episode_has_three_distinct_content_rounds_and_no_identity_reset() -> None:
    episode = PROCEDURES["convergence"]
    assert re.findall(r"^- \*\*Round (\d+)", episode, re.M) == ["1", "2", "3"]
    limit = ("admits", "at most three distinct functional-content digests")
    assert affirms("The episode admits at most three distinct functional-content digests.", *limit)
    assert not affirms("The episode never admits at most three distinct functional-content digests.", *limit)
    flat = _flat_procedure("convergence")
    assert affirms(flat, *limit)
    assert pins_exact_sentence(flat, "never dispatch Round 4.")
    assert pins_exact_sentence(flat, "When no round remains, the fix would need a fourth distinct digest, "
                                     "so the episode ends as `NON_CONVERGENT`.")
    assert "EXECUTION_FAILED" in episode
    assert "<!-- gate: review.bounded-episode -->" not in ENTRY


def test_reuse_is_no_round() -> None:
    pin = ("leaves", "the digest count unchanged", "trunk-sync procedure keeps")
    sample = "An update whose review the trunk-sync procedure keeps leaves the digest count unchanged."
    assert affirms(sample, *pin)
    assert not affirms(f"Never assume: {sample}", *pin)
    assert affirms(_flat_procedure("convergence"), *pin)
    assert pins_exact_sentence(_flat_procedure("trunk-sync"), "Never ask the user in this procedure.")


def test_failed_reuse_returns_to_build() -> None:
    pin = ("return the problem", "to `loom-code:build`", "suite fails", "`important`",
           "Acceptance line fails", "run the complete closing review")
    sample = ("When the suite fails, the agent reports a `fatal` or `important` finding, or an "
              "Acceptance line fails, return the problem to `loom-code:build`, then run the "
              "complete closing review.")
    assert affirms(sample, *pin)
    assert not affirms(f"Never assume: {sample}", *pin)
    assert affirms(_flat_procedure("trunk-sync"), *pin)


def test_trunk_sync_agent_keeps_its_command_rules() -> None:
    keeps = ("replaces", "your steps and report", "except your rules for writing files and running commands")
    names = ("name", "action needing the user's approval", "in `summary`", "skipped", "were refused", "ran")
    samples = (
        "This section replaces your steps and report, except your rules for writing files and running commands.",
        "Also name in `summary` any action needing the user's approval that you skipped, were refused or ran.",
    )
    for pin, sample in zip((keeps, names), samples):
        assert affirms(sample, *pin)
        assert not affirms(f"Never assume: {sample}", *pin)
        assert affirms(_flat_procedure("trunk-sync"), *pin)


def test_contract_adds_no_review_round_ledger_or_schema() -> None:
    forbidden = ("review-round.json", "rounds.json", "review_episode.json")
    assert not any(name in CONTRACT for name in forbidden)


def _sentences(text: str) -> list[str]:
    return split_sentences(text, ends=".:;")  # colon is a boundary here


_COMMIT_AFTER_VERDICTS = re.compile(
    r"\bcommit (?:that|the|its) (?:acceptance[- ]test )?report\b[^.]*\bafter\b"
    r"|\bafter\b[^.]*\b(?:verdicts?|reviewers? (?:read|return))\b[^.]*\bcommit (?:that|the|its) (?:acceptance[- ]test )?report\b",
    re.IGNORECASE,
)


def test_report_commit_after_verdicts_not_instructed() -> None:
    assert _COMMIT_AFTER_VERDICTS.search("After the verdicts arrive, commit the acceptance test report.")
    assert _COMMIT_AFTER_VERDICTS.search("Commit that report after reviewers return.")
    assert not _COMMIT_AFTER_VERDICTS.search("A report committed after their verdicts needs the next round.")
    offending = [s for s in _sentences(REVIEW_WORDS) if _COMMIT_AFTER_VERDICTS.search(s)]
    assert offending == []


def test_finalize_before_report_commit_not_instructed() -> None:
    finalize_then_commit = re.compile(
        r"finaliz\w*.*\b(then|afterwards?|later)\b.*commit\w*.*acceptance test report"
        r"|commit\w*.*acceptance test report.*\b(after|once)\b.*finaliz",
        re.IGNORECASE,
    )
    offending = [s for s in _sentences(REVIEW_WORDS) if finalize_then_commit.search(s)]
    assert offending == []


# ---------------------------------------------------------------------------
# Acceptance A5 — the recording passage at the end of convergence stays inert.
# Its wording (timing, digest limit, scarcity bar) is read by closing review.
# ---------------------------------------------------------------------------


def _recording_passage() -> str:
    """The whole passage following the convergence gate, including fix guidance.

    Selecting one `\n\n` block was a real gap: the scarcity paragraph sat
    outside it, so a plugin name or a gate marker could be added there with
    every test staying green. Acceptance 5 is a property of the passage.
    """
    episode = PROCEDURES["convergence"]
    return episode.split("<!-- /gate -->", 1)[1] + "\n" + PROCEDURES["fixes"]


def test_recording_passage_invokes_nothing_and_registers_no_mechanism() -> None:
    """The whole passage must stay inert: no plugin name, no tool call, and no
    gate marker anywhere in it, so the mechanism count is unchanged."""
    passage = _recording_passage()
    assert "<!-- gate:" not in passage, (
        "the passage must not be marked as a gate: the charter forbids a "
        "prose-only gate, and its criterion is a judgement."
    )
    for plugin in ("loom-memory", "loom-workflow", "git-memory"):
        assert plugin not in passage, (
            f"the passage must not name {plugin!r}; it points at a store path "
            "that can be checked for existence, not at an install."
        )
    for invocation in ("Invoke", "invoke the", "Use `"):
        assert invocation not in passage, (
            f"the passage must not instruct an invocation ({invocation!r}); "
            "#821 REQ-4 forbids a station calling memory by virtue of being "
            "reached."
        )


# ---------------------------------------------------------------------------
# 2026-09-15-mechanical-checks-before-review — acceptance 3, 6, 7
# ---------------------------------------------------------------------------

def _flat_procedure(*keys: str) -> str:
    return " ".join("\n".join(PROCEDURES[key] for key in keys).split())


_EARLY_DISPATCH = re.compile(
    r"\b(?:while|during|in parallel|still run\w*|under time pressure)\b", re.IGNORECASE
)


def _early_dispatch_sentences(text: str) -> list[str]:
    """Sentences that permit dispatching reviewers before Build's checks finish."""
    return [
        s for s in _sentences(text)
        if re.search(r"\bdispatch\w*\b", s, re.IGNORECASE)
        and re.search(r"\breviewers?\b", s)
        and _EARLY_DISPATCH.search(s)
    ]


# The §2 precondition has two antecedents, not one. Until 2026-09-19 a single
# `Otherwise` clause carried both, which is the defect W0-02 repaired: a check
# that reported a failure and an item that was simply absent collapsed into the
# same branch, and a re-entered run cycled build -> closing-review -> ship. The
# obligation these helpers and assertions defend is unchanged — no reviewer is
# dispatched until Build's checks are confirmed — and the scan below checks
# that no sentence naming either antecedent dispatches a reviewer.
_BRANCH_ANTECEDENT = re.compile(
    r"reports a check failing|an item is absent|it is another station",
    re.IGNORECASE,
)
_AFFIRMATIVE_DISPATCH = re.compile(r"\bdispatch\w*\b(?!\s+no\b)", re.IGNORECASE)


def test_gate_helpers_synthetic() -> None:
    assert _early_dispatch_sentences(
        "Under time pressure, dispatch reviewers while Build's checks still run."
    )
    assert not _early_dispatch_sentences("Otherwise return the change to Build and dispatch no reviewer.")
    assert not _early_dispatch_sentences(
        "When that hand-off reports a check failing, return the change to Build "
        "and dispatch no reviewer."
    )
    assert _AFFIRMATIVE_DISPATCH.search("When an item is absent, dispatch the reviewers anyway.")
    assert not _AFFIRMATIVE_DISPATCH.search(
        "When it is another station, return the change there and dispatch no reviewer."
    )


def test_reviewers_dispatched_after_build_checks() -> None:
    # Neither branch may dispatch a reviewer.
    for sentence in _sentences(REVIEW_WORDS):
        if _BRANCH_ANTECEDENT.search(sentence):
            assert not _AFFIRMATIVE_DISPATCH.search(sentence), sentence

    assert _early_dispatch_sentences(REVIEW_WORDS) == []


def test_no_adversary_dispatch_in_closing_review() -> None:
    assert "loom-code:adversary" not in REVIEW
    assert "adversary dispatch" not in REVIEW_WORDS
    assert "create committed adversarial programs" not in REVIEW_WORDS
    assert "Run blind and adversarial checks" not in REVIEW
    for sentence in _sentences(REVIEW_WORDS):
        if re.search(r"\badversary\b", sentence):
            assert has_negation(sentence), sentence


def _affirmative_verdict_reuse(text: str) -> list[str]:
    return [
        sentence for sentence in _sentences(text)
        if re.search(r"\breus(?:e|ed|es|ing)\b", sentence, re.IGNORECASE)
        and re.search(r"\bverdicts?\b", sentence, re.IGNORECASE)
        and not has_negation(sentence)
    ]


def test_verdict_reuse_recognizer_synthetic() -> None:
    for instruction in ("Reuse earlier verdicts for the fixed content.",
                        "The existing verdict is reused after the fix."):
        assert _affirmative_verdict_reuse("## Unrelated section\n" + instruction)
    assert not _affirmative_verdict_reuse("Earlier verdicts are never reused for fixed content.")
    assert not _affirmative_verdict_reuse("Reuse the existing authorization instead of waiting for another user answer.")


def test_earlier_verdicts_not_reused() -> None:
    assert _affirmative_verdict_reuse(REVIEW_WORDS) == []
    rerun_with_old = re.compile(
        r"\b(?:re-?run|run)\b[^.]*`finalize-review`[^.]*\b(?:same|earlier|previous|existing|prior) verdicts",
        re.IGNORECASE,
    )
    assert not [s for s in _sentences(REVIEW_WORDS) if rerun_with_old.search(s)]


def _round_three_bullet() -> str:
    start = REVIEW.index("- **Round 3")
    return " ".join(REVIEW[start:].split("\n\n", 1)[0].split())


def _round_three_relook_sentences(text: str) -> list[str]:
    """Sentences that name Round 3 and also the technical design re-look."""
    return [s for s in _sentences(text) if "Round 3" in s and "technical design re-look" in s]


def test_round_three_relook_helper_synthetic() -> None:
    assert _round_three_relook_sentences(
        "Round 1 reviews. Before Round 3, always perform a technical design re-look."
    ) == ["Before Round 3, always perform a technical design re-look."]
    assert _round_three_relook_sentences(
        "Treat the episode as stuck when Round 2 still has blockers; use the next "
        "available round only after the technical design re-look."
    ) == []


def test_finalize_failure_round_requires_no_relook() -> None:
    bullet = _round_three_bullet()
    assert "technical design re-look" not in bullet, bullet
    assert "stop local patching" not in bullet, bullet
    converge = _flat_procedure("convergence")
    assert _round_three_relook_sentences(converge) == []
    finalize = _flat_procedure("finalization", "refusal")
    for sentence in _sentences(finalize):
        if "technical design re-look" in sentence:
            assert has_negation(sentence), sentence


def test_ready_review_continues_through_finalize_and_ship() -> None:
    finalize = _flat_procedure("finalization")
    assert re.search(
        r"required reviewer verdicts and probe evidence are available.*"
        r"run `finalize-review` in this turn",
        finalize,
    )
    assert "A progress update alone does not complete this step." in finalize
    assert re.search(
        r"valid attestation is committed.*call `loom-code:ship` in this turn.*"
        r"unless a stated stop condition applies",
        finalize,
    )
    assert re.search(r"skip `finalize-review` and its early check, leave the change unattested",
                     " ".join(ENTRY.split()))


def test_generated_attestation_is_committed_and_shipped_in_same_turn() -> None:
    finalize = _flat_procedure("finalization")
    assert affirms(
        finalize, "commit", "the generated file", "valid attestation",
        "publication metadata", "in this turn",
    )
    assert affirms(
        finalize, "call", "`loom-code:ship`", "valid attestation is committed",
        "in this turn", "unless a stated stop condition applies",
    )
    assert "progress report alone does not complete the hand-off" in finalize
    label = ("Copy", "commit the report", "run it again", "unchanged", "model lines")
    assert affirms(finalize, *label)
    assert not affirms(finalize.replace("Copy these model", "Never copy these model"), *label)
    assert "starts no review and is never a reason to ask the user" in finalize
    offer = ("write", "extra-review sentence above the lines", "in the user's language",
             'other than "confirmed Claude"')
    assert affirms(finalize, *offer)
    assert not affirms(finalize.replace("write the template's", "never write the template's"), *offer)
    named = ("put", "the agent id that the host returned", "in `reviewer`", "beside its name",
             "`code-reviewer (a1b2c3)`")
    assert affirms(finalize, *named)
    assert not affirms(finalize.replace("put the agent id", "never put the agent id"), *named)
    assert affirms(finalize, "Use", "this same value", "`unfixed`", "`confirmation`")
    extra = ("dispatch", "one fresh reviewer", "asks for the extra review",
             "same functional content", "rerun `finalize-review`")
    assert affirms(finalize, *extra)
    assert not affirms(finalize.replace("dispatch one fresh", "never dispatch one fresh"), *extra)
    assert not affirms(
        "Once a valid attestation is committed, do not call `loom-code:ship` in this turn.",
        "call", "`loom-code:ship`", "valid attestation is committed", "in this turn",
    )


def test_failed_finalization_keeps_its_existing_routes() -> None:
    finalize = _flat_procedure("refusal")
    assert "obtain a fresh confirmation" in finalize
    assert "return the fix to Build" in finalize
    assert "**The report lacks `Reviewer model:` lines:** copy them in" in finalize
    assert "**A committed program left out of the input**, unless it ran and failed: supply it" in finalize
    # Round rules after a refusal live with the other round rules.
    after = _flat_procedure("convergence").split("because `finalize-review` refused", 1)[1]
    assert "must pass the next review round before `finalize-review` runs again" in after
    assert "Earlier verdicts are never reused for the fixed content." in after
    assert "NON_CONVERGENT" in after


def test_reviewer_contract_does_not_tie_relook_to_round3() -> None:
    assert _round_three_relook_sentences(" ".join(REVIEWER.split())) == []


def test_dispatch_profile_does_not_tie_relook_to_round3() -> None:
    profile = "\n\n".join(
        (SKILL / "references" / name).read_text(encoding="utf-8")
        for name in ("dispatch-profile.md", "dispatch-failure.md")
    )
    prose = " ".join(re.sub(r"`[^`]*`", "", profile).split())
    tied = [
        s for s in _sentences(prose)
        if re.search(r"round[- ]3", s, re.IGNORECASE)
        and re.search(r"re-look|redesign", s, re.IGNORECASE)
    ]
    assert tied == [], tied
