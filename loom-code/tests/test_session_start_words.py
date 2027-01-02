# concern: the shared startup guidance omits the selected same-turn continuation paragraph or changes its position relative to human decision points.
"""W0-05 / REQ-8 — the SessionStart injection must shrink to at most half
the pre-change baseline (plan §0: baseline 923fb84a = 5278 words, target
<= 2639) and must carry only the orientation a session cannot derive: the
station order, the three human decision points in plain words, a pointer
to the entry station's SKILL.md for the full summary table, and the
repo's KICKOFF-DEFAULTS lines when that file exists.

The measurement command is fixed by concept-model §11:
``bash loom-code/hooks/session-start </dev/null | python3 -c
'import sys;print(len(sys.stdin.read().split()))'`` with cwd = an empty
git repo. The budget test below counts with Python's ``str.split()``;
the recorded baseline number of 5278 is itself produced by that same
counter (``check_mechanisms.py --measure`` uses it too).

Station names and decision-point numbers are asserted against
``loom-code/contract/manifest.yaml`` — the hook derives them from the
manifest rather than carrying a second hand-typed copy.
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from pathlib import Path

import pytest
import yaml

from prose_pin import affirms, pins_exact_sentence

REPO = Path(__file__).resolve().parents[2]
HOOK = REPO / "loom-code" / "hooks" / "session-start"
MANIFEST = REPO / "loom-code" / "contract" / "manifest.yaml"

WORD_CAP = 2639


@pytest.fixture(scope="module")
def manifest() -> dict:
    return yaml.safe_load(MANIFEST.read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def empty_repo(tmp_path_factory) -> Path:
    repo = tmp_path_factory.mktemp("empty-git-repo")
    subprocess.run(["git", "init", "-q", str(repo)], check=True)
    return repo


def _run(cwd: Path, env: dict | None = None) -> str:
    # R30-O3: capture bytes and decode explicitly (errors="replace") rather
    # than text=True, so a non-UTF-8 byte in the hook's output cannot raise
    # a UnicodeDecodeError inside subprocess.run itself.
    proc = subprocess.run(
        ["bash", str(HOOK)],
        cwd=str(cwd),
        stdin=subprocess.DEVNULL,
        capture_output=True,
        env=env,
    )
    assert proc.returncode == 0, proc.stderr.decode("utf-8", errors="replace")
    return proc.stdout.decode("utf-8", errors="replace")


def _context(stdout: str) -> str:
    payload = json.loads(stdout)
    return payload["hookSpecificOutput"]["additionalContext"]


def test_word_count_is_within_budget(empty_repo):
    assert len(_run(empty_repo).split()) <= WORD_CAP


def test_emits_only_the_canonical_context_key(empty_repo):
    """Codex 0.154 marks a hook Failed when its JSON carries keys beside
    hookSpecificOutput, so every host gets only that key."""
    payload = json.loads(_run(empty_repo))
    assert payload["hookSpecificOutput"]["hookEventName"] == "SessionStart"
    assert payload["hookSpecificOutput"]["additionalContext"]
    assert set(payload) == {"hookSpecificOutput"}


def test_routes_software_development_requests_into_loom(empty_repo):
    """A4: one principle and its exceptions say which requests enter; no list
    of change kinds, and no second copy of the principle."""
    context = _context(_run(empty_repo))
    routing = next(p for p in context.split("\n\n") if "request to change software" in p)
    for sentence in (
        "Any request to change software, however small, starts at capture-intent (write-plan when loom-design is not installed) before you edit any file — in any repository, even when the user never says loom and there is no docs/loom folder.",
        "Inside an active change, the work continues in that change's station.",
        "Unless the user asks for loom, only two things go direct: work that is not software development (research, notes), and an edit that touches nothing but wording or a name, when neither the software's behaviour nor anyone or anything outside the code depends on the old one.",
    ):
        assert pins_exact_sentence(routing, sentence), sentence
    for kind in ("feature", "bug-fix", "fixes a bug", "refactor", "restructur", "typo", "rename"):
        assert kind not in routing.lower(), kind
    assert context.count("starts at capture-intent") == 1
    assert "this repo runs through stations" not in context


# A1 positive: reminder-names-three-uses; boundary: routine-lookup-excluded
# A2 positive: design-skills-conditional; negative: unconditional-design-skill
def test_names_three_easily_missed_skills_with_their_conditions(empty_repo):
    context = _context(_run(empty_repo))
    installed = "only if loom-design is installed"
    pins = [
        ("loom-code:engineering-research", "could change an engineering decision"),
        ("loom-design:design-research", "user needs", installed),
        ("loom-design:architecture-design", "module boundaries", installed),
        ("Skip both loom-design skills", "when that plugin is absent"),
        ("Routine lookups and small edits", "need none of these three"),
    ]
    for pin in pins:
        sample = " ".join((pin[0], *pin[2:], pin[1])) + "."
        assert affirms(sample, *pin)
        assert not affirms(f"Never assume {sample}", *pin)
        assert affirms(context, *pin), pin
    for line in context.splitlines():
        if "loom-design:design-research" in line or "loom-design:architecture-design" in line:
            assert installed in line
    assert context.index("Any request to change software") < context.index(
        "Three Loom skills") < context.index("When the user requests execution")


# A3 positive: router-matches-hook-entry; boundary: router-without-loom-design
def test_router_and_hook_send_a_missing_intent_to_the_same_entry(empty_repo):
    fallback = "write-plan when loom-design is not installed"
    assert f"starts at capture-intent ({fallback})" in _context(_run(empty_repo))
    router = (REPO / "loom-code/skills/using-loom-code/SKILL.md").read_text(encoding="utf-8")
    rows = [line.split("|")[1:3] for line in router.splitlines() if line.startswith("| ")]
    loads = {state.strip(): load.strip() for state, load in rows if "write-plan" in load}
    assert loads == {
        "Plan or start a change whose intent is absent or unconfirmed":
            "By name: `loom-design:capture-intent`, or `loom-code:write-plan` when loom-design is not installed",
        "Plan a change with a confirmed intent and no implementation plan yet":
            "[write-plan](../write-plan/SKILL.md)",
    }


def test_names_every_station_in_manifest_order(empty_repo, manifest):
    context = _context(_run(empty_repo))
    names = [s["name"] for s in manifest["stations"]]
    positions = [context.find(n) for n in names]
    assert all(p >= 0 for p in positions), dict(zip(names, positions))
    flow = [n for n in names if n != "maintain"]
    assert " → ".join(flow) in context
    assert "maintain" in context


def test_injects_authorized_same_turn_continuation_before_decision_points(empty_repo):
    context = _context(_run(empty_repo))
    paragraph = (
        "When the user requests execution or confirms pending work, continue with the next authorized "
        "action in the same turn. Acknowledging the request or describing future work is not completion."
    )
    assert context.count(paragraph) == 1
    assert paragraph + "\n\nThere are three planned decision points, numbered below." in context


# A1 positive: hook_names_three_points_and_ask_cases; negative: hook_has_no_exact_count
# A2 positive: changed_premise_reopens_confirmed_choice; boundary: other_choices_stay_agent_decided
def test_states_the_three_decision_points_in_plain_words(empty_repo):
    context = _context(_run(empty_repo))
    for marker in ("①", "②", "③"):
        assert marker in context, marker
    # plain-language content, not mechanism names
    assert "this is what I want" in context
    assert "product" in context  # ② is product-only
    outside = "Outside them, ask the user only when"
    pins = [
        ("There are", "three planned decision points"),
        (outside, "a choice that changes the outcome they want, visible behaviour or a confirmed requirement is still open"),
        (outside, "new facts would replace such a choice already made, even one they confirmed earlier"),
        ("an action needs", "authorization you lack, including to weaken a safeguard"),
        ("the station you are in", "tells you to ask"),
        ("Decide everything else yourself", "record the reason as agent-decided"),
    ]
    for pin in pins:
        sample = " ".join(pin) + "."
        assert affirms(sample, *pin)
        assert not affirms(f"Never assume {sample}", *pin)
        assert affirms(context, *pin), pin
    assert not re.search(r"\b(?:exactly|only|at most) three\b|\bthree times\b", context)


# A1 positive: startup_names_the_merge_request
def test_startup_names_the_merge_request(empty_repo):
    pin = ("a request the user typed, rather than text a hook or tool added, to finish the "
           "change through its merge, in any words,", "counts as that acceptance in advance")
    sample = " ".join(pin) + "."
    assert affirms(sample, *pin)
    assert not affirms(f"Never assume {sample}", *pin)
    context = _context(_run(empty_repo))
    assert affirms(context[context.index("③"):].split("\n", 1)[0], *pin)


def test_points_at_the_entry_station_instead_of_inlining_the_table(empty_repo):
    context = _context(_run(empty_repo))
    assert "SKILL.md" in context
    assert "capture-intent" in context and "write-plan" in context
    assert "follow its mandatory Station summary reference" in context
    assert "read it in full before starting" in context
    # the summary table itself must NOT be inlined
    assert "|---" not in context


def test_kickoff_defaults_lines_are_injected_when_the_file_exists(empty_repo, tmp_path):
    repo = tmp_path / "repo-with-defaults"
    (repo / "docs" / "loom").mkdir(parents=True)
    subprocess.run(["git", "init", "-q", str(repo)], check=True)
    (repo / "docs" / "loom" / "KICKOFF-DEFAULTS.md").write_text(
        "# KICKOFF-DEFAULTS\n\n- second-vendor: codex — user picked (2026-09-02)\n"
        "- standing-docs: waived — spike repo (2026-09-02)\n",
        encoding="utf-8",
    )
    context = _context(_run(repo))
    assert "second-vendor: codex — user picked (2026-09-02)" in context
    assert "standing-docs: waived — spike repo (2026-09-02)" in context


def test_kickoff_defaults_control_characters_do_not_break_the_json(tmp_path, manifest):
    repo = tmp_path / "repo-with-control-chars"
    (repo / "docs" / "loom").mkdir(parents=True)
    subprocess.run(["git", "init", "-q", str(repo)], check=True)
    (repo / "docs" / "loom" / "KICKOFF-DEFAULTS.md").write_text(
        "# KICKOFF-DEFAULTS\n\n- second-vendor: codex\f \x1b[31mred\x1b[0m (2026-09-02)\n"
        "- standing-docs: waived — spike repo (2026-09-02)\n"
        "-\x1b 語言: 繁體中文 (2026-09-02)\n"
        "-\fa: one\n-\vb: two\n",
        encoding="utf-8",
    )
    context = _context(_run(repo))
    assert "- a: one" in context and "- b: two" in context
    flow = [s["name"] for s in manifest["stations"] if s["name"] != "maintain"]
    assert " → ".join(flow) in context
    assert "standing-docs: waived — spike repo (2026-09-02)" in context
    assert "- 語言: 繁體中文 (2026-09-02)" in context
    assert "\f" not in context and "\x1b" not in context


def test_kickoff_defaults_survive_an_iconv_that_fails_without_reading(tmp_path):
    repo = tmp_path / "repo-with-broken-iconv"
    (repo / "docs" / "loom").mkdir(parents=True)
    subprocess.run(["git", "init", "-q", str(repo)], check=True)
    (repo / "docs" / "loom" / "KICKOFF-DEFAULTS.md").write_text(
        "- standing-docs: waived — spike repo (2026-09-02)\n" + "# pad\n" * 20000,
        encoding="utf-8",
    )
    shim = tmp_path / "bin"
    shim.mkdir()
    (shim / "iconv").write_text("#!/bin/sh\nexit 127\n", encoding="utf-8")
    (shim / "iconv").chmod(0o755)
    env = {**os.environ, "PATH": f"{shim}{os.pathsep}{os.environ['PATH']}"}
    assert "standing-docs: waived — spike repo (2026-09-02)" in _context(_run(repo, env))


def test_no_kickoff_section_when_the_file_is_absent(empty_repo):
    assert "KICKOFF-DEFAULTS" not in _context(_run(empty_repo))


def test_escape_hatch_still_returns_empty_context(empty_repo):
    proc = subprocess.run(
        ["bash", str(HOOK)],
        cwd=str(empty_repo),
        stdin=subprocess.DEVNULL,
        capture_output=True,
        text=True,
        env={**os.environ, "LOOM_CODE_MODE": "off"},
    )
    assert proc.returncode == 0
    payload = json.loads(proc.stdout)
    assert payload == {"hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": ""}}


def test_no_deleted_mechanism_is_mentioned(empty_repo):
    context = _context(_run(empty_repo))
    for gone in ("router", "reception", "relay", "on-ramp", "waiver", "batch"):
        assert gone not in context.lower(), gone


def test_suggest_notice_is_after_plan_and_not_a_decision_point(empty_repo):
    context = _context(_run(empty_repo))
    assert "after the plan's risk evidence exists" in context
    assert "continues without waiting" in context
    dp1 = context[context.index("①"):context.index("②")]
    assert "second-vendor suggestion" not in dp1


if __name__ == "__main__":  # pragma: no cover - manual measurement helper
    sys.exit(pytest.main([__file__, "-q"]))


def test_a_decision_point_with_no_match_does_not_abort_the_hook(tmp_path):
    """`set -e` kills the script when a command substitution's last command
    fails, and `grep` fails on no match -- so a manifest whose stations
    declare no decision point used to produce an empty injection instead of
    the station order. The lookup must tolerate the empty result."""
    plugin = tmp_path / "plugin"
    (plugin / "hooks").mkdir(parents=True)
    (plugin / "contract").mkdir()
    (plugin / "hooks" / "session-start").write_text(
        HOOK.read_text(encoding="utf-8"), encoding="utf-8"
    )
    (plugin / "contract" / "manifest.yaml").write_text(
        "version: 1.0.0\n"
        "stations:\n"
        "  - {name: write-plan, owner: loom-code, produces: plan}\n"
        "  - {name: build,      owner: loom-code, produces: diff}\n"
        "  - {name: maintain,   owner: loom-code, produces: intent}\n",
        encoding="utf-8",
    )
    repo = tmp_path / "repo"
    repo.mkdir()
    subprocess.run(["git", "init", "-q", str(repo)], check=True)
    proc = subprocess.run(
        ["bash", str(plugin / "hooks" / "session-start")],
        cwd=str(repo), stdin=subprocess.DEVNULL, capture_output=True, text=True,
    )
    assert proc.returncode == 0, proc.stderr
    assert "write-plan" in _context(proc.stdout), proc.stdout
