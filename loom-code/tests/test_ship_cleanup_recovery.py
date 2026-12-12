"""Cleanup recovery obligations through their owned procedure."""
import re
from prose_pin import affirms, has_negation, split_sentences
from test_ship_station_text import SHIP, _recovery_text, _ship_text


def _land_sentences() -> list[str]:
    text = _ship_text()
    section = re.search(r"^## 5\. Land after acceptance$(.*?)^## ", text, re.M | re.S)
    assert section, "ship §5 heading"
    body = section.group(1) + "\n" + _recovery_text(SHIP.parent, "cleanup")
    return split_sentences(" ".join(body.split()))



def test_ship_reports_trunk_not_updated_to_the_maintainer() -> None:
    assert any(
        "`trunk not updated`" in s and "report" in s and "maintainer" in s
        and not has_negation(s.replace("`trunk not updated`", ""))
        for s in _land_sentences()
    ), "§5 must tell the agent to report land's `trunk not updated` line"



def test_merge_acceptance_is_not_permission_to_discard_trunk() -> None:
    rule = [s for s in _land_sentences() if "discard" in s and "trunk" in s]
    assert rule, "§5 must carry the never-discard-trunk-commits rule"
    for s in rule:
        assert has_negation(s), f"affirmative discard instruction: {s}"
    # The prohibition must be the clause's own, not a negation elsewhere in
    # the sentence ("without", "is not that permission").
    assert any(re.search(r"\bNever discard local trunk commits\b", s) for s in rule), rule
    assert any(
        "reset" in s and "branch -f" in s and "explicit yes" in s
        and "③" in s and "not that permission" in s
        for s in rule
    ), "the rule names reset/branch -f and denies that acceptance at ③ is permission"
    assert any(
        "uncommitted" in s and "stash" in s and "restore" in s and "explicit yes" in s
        for s in rule
    ), "the rule also covers uncommitted changes in the trunk checkout"



def test_ship_text_adds_keep_worktree_when_maintainer_asks() -> None:
    flat = " ".join(_ship_text().split())
    land = flat[flat.index("## 5. Land after acceptance"):]
    land = land[:land.index("## 6.")] if "## 6." in land else land
    assert affirms(land, "add", "`--keep-worktree`", "maintainer asks to keep the worktree")
    assert "Never type `gh pr merge` yourself" in land
    assert affirms(land, "kept", "`land --cleanup <branch>`")
    research = flat[flat.index("After verified merge into main"):]
    research = research[:research.index("`loom-code:engineering-research`")]
    assert "successful cleanup" not in research, "research follow-up waits on cleanup"



KEEP_FLAG = "`--keep-worktree`"



KEEP_VERB = re.compile(r"\b(keep|keeps|leave|leaves|stay|stays|preserve|preserves)\b.*\bworktree\b",
                       re.IGNORECASE)



def _keeps_after_block(sentences: list[str]) -> bool:
    """Some sentence names a BLOCK and the flag, and affirms keeping the worktree."""
    for s in sentences:
        if "BLOCK" not in s or KEEP_FLAG not in s:
            continue
        # The flag's own spelling contains "keep" and "worktree"; it is not the verb.
        if KEEP_VERB.search(s.replace(KEEP_FLAG, " ")) and not has_negation(s):
            return True
    return False



def test_ship_keep_block_recovery_keeps_worktree() -> None:
    land = _land_sentences()
    assert any("If land prints `Merged PR` and then a BLOCK" in s for s in land)
    assert _keeps_after_block(land), (
        "ship §5 routes a post-merge BLOCK to `land --cleanup <branch>` with no "
        "`--keep-worktree` exception; the kept worktree would be removed")



def _earlier_work_sentences() -> list[str]:
    land = _land_sentences()
    start = next(i for i, s in enumerate(land) if "earlier work" in s)
    return land[start:]



def test_ship_earlier_work_cleanup_leaves_kept_and_asks() -> None:
    later = _earlier_work_sentences()
    assert any("`land --sweep`" in s and not has_negation(s.replace("removes nothing", ""))
               for s in later), "earlier work is listed by `land --sweep`"
    assert any(re.search(r"\bLeave every change on a `kept` line\b", s) for s in later)
    cleaning = [s for s in later if "`land --cleanup <branch>`" in s or "--confirm <token>" in s]
    assert cleaning, "ship §5 earlier-work cleanup sentence"
    for s in cleaning:
        assert re.search(r"only after the maintainer answers yes", s), (
            f"earlier-work cleanup without the maintainer's yes: {s}")
    joined = " ".join(later)
    assert "covers only its `remove` lines" in joined and "names that branch" in joined, (
        "ship §5 must say a yes covers only `remove` lines and a kept change needs its branch named")



def test_keep_block_matcher_negated_sentence_rejected() -> None:
    assert _keeps_after_block(split_sentences(
        "When land with `--keep-worktree` prints a BLOCK, keep the worktree."))
    assert not _keeps_after_block(split_sentences(
        "When land with `--keep-worktree` prints a BLOCK, do not keep the worktree."))
    assert not _keeps_after_block(split_sentences(
        "When land with `--keep-worktree` prints a BLOCK, run `land --cleanup <branch>`."))

