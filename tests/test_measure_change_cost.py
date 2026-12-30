"""Contract tests for scripts/measure_change_cost.py, on hand-written logs only."""
# concern: One wrong join or double count would make every before/after claim false.
from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from pathlib import Path

import pytest

import measure_change_cost as mcc

REPO = Path(__file__).resolve().parents[1]
CHANGE = "2026-12-30-sample-change"
BRANCH = f"feat/{CHANGE}"
PLUGIN = "/x/plugins/cache/loom-plugins/loom-code/{}/skills/build"


def at(minute: float) -> str:
    total = round(minute * 60)
    return f"2026-12-30T{total // 3600:02d}:{total // 60 % 60:02d}:{total % 60:02d}.000Z"


class Log:
    """Builds one JSONL file in the shape Claude Code writes."""

    def __init__(self, path: Path, session: str, branch: str = BRANCH) -> None:
        self.path, self.session, self.branch, self.lines = path, session, branch, []

    def add(self, minute: float, kind: str, content: object, message: dict | None = None, **extra: object) -> "Log":
        self.lines.append(json.dumps({
            "type": kind, "uuid": f"{self.path.stem}-{len(self.lines)}", "timestamp": at(minute),
            "sessionId": self.session, "gitBranch": self.branch, "cwd": "/Users/someone/secret-project",
            "message": {"role": kind, "content": content, **(message or {})}, **extra,
        }))
        return self

    def user(self, minute: float, text: str, **extra: object) -> "Log":
        return self.add(minute, "user", text, **extra)

    def result(self, minute: float, tool: str = "t", **extra: object) -> "Log":
        return self.add(minute, "user", [{"type": "tool_result", "tool_use_id": tool}], **extra)

    def reply(self, minute: float, mid: str, out: int = 10, model: str = "model-a",
              content: object = None, **extra: object) -> "Log":
        usage = {"input_tokens": 1, "cache_creation_input_tokens": 100,
                 "cache_read_input_tokens": 1000, "output_tokens": out}
        return self.add(minute, "assistant", content or [{"type": "text", "text": "private words"}],
                        {"id": mid, "model": model, "usage": usage}, **extra)

    def tool(self, minute: float, mid: str, name: str, tool_input: dict, tid: str = "t", **extra: object) -> "Log":
        return self.reply(minute, mid, content=[{"type": "tool_use", "id": tid, "name": name, "input": tool_input}], **extra)

    def save(self) -> Path:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text("\n".join(self.lines) + "\n", encoding="utf-8")
        return self.path


def main_log(root: Path, session: str = "s1", branch: str = BRANCH) -> Log:
    return Log(root / "proj" / f"{session}.jsonl", session, branch)


def agent_log(root: Path, name: str, kind: str, session: str = "s1", branch: str = BRANCH) -> Log:
    log = Log(root / "proj" / session / "subagents" / f"agent-{name}.jsonl", session, branch)
    log.path.parent.mkdir(parents=True, exist_ok=True)
    log.path.with_suffix(".meta.json").write_text(json.dumps({"agentType": kind}))
    return log


def measure(root: Path, **options: object) -> "mcc.Result":
    return mcc.measure([root], {CHANGE}, **options)


def test_a_reply_split_over_several_lines_is_counted_once_with_its_final_usage(tmp_path: Path) -> None:
    main_log(tmp_path).user(0, "go").reply(1, "m1", out=2).reply(2, "m1", out=30).save()
    change = measure(tmp_path).changes[CHANGE]
    assert (change.usage.fresh, change.usage.output, change.usage.cache_read) == (131, 30, 1000)


def test_history_copied_into_another_log_is_not_counted_again(tmp_path: Path) -> None:
    first = main_log(tmp_path).user(0, "go").reply(1, "m1").save()
    (tmp_path / "proj" / "s2.jsonl").write_text(first.read_text())
    agent = agent_log(tmp_path, "acompact-1", "compact")
    agent.save()
    agent.path.write_text(first.read_text())
    change = measure(tmp_path).changes[CHANGE]
    assert change.usage.output == 10
    assert change.main_seconds == 60
    assert change.runs == []
    forked_with_copied_history(tmp_path / "forks")  # 7 distinct replies of 10 output tokens; m1 is in 3 logs
    assert measure(tmp_path / "forks").changes[CHANGE].usage.output == 70


def test_stage_time_skips_waiting_for_the_user(tmp_path: Path) -> None:
    (main_log(tmp_path).user(0, "go")
     .tool(1, "m1", "Skill", {"skill": "loom-code:build"}).result(2)
     .reply(5, "m2")
     .user(65, "typed an hour later").reply(66, "m3")
     .tool(67, "m4", "AskUserQuestion", {}, tid="q").result(97, "q").reply(98, "m5")
     # Injected text an hour after a summary, after other injected text and after an interruption.
     .user(99, "summary", isCompactSummary=True).user(159, "injected", isMeta=True).user(219, "injected", isMeta=True)
     .user(220, "[Request interrupted by user]").user(280, "injected", isMeta=True).reply(281, "m6").save())
    change = measure(tmp_path).changes[CHANGE]
    assert change.stage_seconds == {"build": 9 * 60}

    injected, done = {"isMeta": True}, {"isMeta": True, "origin": {"kind": "task-notification"}}
    stopped = "[Request interrupted by user for tool use]"
    minutes = []
    for number, events in enumerate([  # each follows a tool call at minute 1; no text means a tool result
        [(6, "x", injected), (16, "x", injected), (20, None, {})],
        [(6, "x", done), (16, "x", injected), (20, None, {})],
        [(31, "x", injected)],
        [(2, None, {"toolEndsTurn": True}), (62, "x", injected)],
        [(31, stopped, {}), (91, "x", injected)],
        [(31, stopped, injected), (91, "x", injected)],
        [(5, "summary", {"isCompactSummary": True, **injected}), (65, "x", injected)],
    ]):
        root = tmp_path / f"case{number}"
        log = main_log(root).user(0, "go").tool(1, "m1", "Bash", {})
        for minute, text, extra in events:
            log.user(minute, text, **extra) if text else log.result(minute, **extra)
        log.reply(events[-1][0] + 1, "m2").save()
        minutes.append(measure(root).changes[CHANGE].main_seconds / 60)
    assert minutes == [21, 21, 32, 3, 2, 2, 6]

    # A log that stops inside a tool call leaves no open work to the next log.
    main_log(tmp_path / "two").user(0, "go").tool(1, "m1", "Bash", {}).save()
    main_log(tmp_path / "two", "s2").user(10, "x", **injected).user(70, "x", **injected).reply(71, "n1").save()
    assert measure(tmp_path / "two").changes[CHANGE].main_seconds == 2 * 60


def test_a_background_agent_finishing_is_not_a_user_wait_and_not_a_resume(tmp_path: Path) -> None:
    done = {"origin": {"kind": "task-notification"}}
    main_log(tmp_path).user(0, "go").reply(1, "m1").user(11, "agent finished", **done).reply(12, "m2").save()
    (agent_log(tmp_path, "a", "x").user(1, "do it").reply(2, "a1")
     .user(9, "command finished", isMeta=True, **done).reply(10, "a2").save())
    change = measure(tmp_path).changes[CHANGE]
    assert change.main_seconds == 12 * 60
    assert [run.seconds for run in change.runs] == [9 * 60]


def test_a_utility_skill_does_not_end_the_station_and_attribution_names_it(tmp_path: Path) -> None:
    (main_log(tmp_path).user(0, "go")
     .reply(1, "m1", attributionSkill="loom-code:closing-review")
     .reply(2, "m2", attributionSkill="loom-workflow:critique").save())
    assert measure(tmp_path).changes[CHANGE].stage_seconds == {"closing-review": 120}


def test_a_subagent_belongs_to_the_change_that_dispatched_it(tmp_path: Path) -> None:
    (main_log(tmp_path).user(0, "go")
     .tool(1, "m1", "Skill", {"skill": "loom-code:build"}).reply(30, "m2").save())
    agent_log(tmp_path, "a", "loom-code:implementer", branch="main").user(2, "do it").reply(6, "a1", out=7, model="model-b").save()
    change = measure(tmp_path).changes[CHANGE]
    assert [(run.role, run.stage, run.seconds) for run in change.runs] == [("loom-code:implementer", "build", 240)]
    assert change.usage.output == 27
    assert change.models == {"model-a", "model-b"}


def test_a_subagent_takes_the_station_at_its_start_and_its_own_branch_first(tmp_path: Path) -> None:
    (main_log(tmp_path).user(0, "go").tool(1, "m1", "Skill", {"skill": "loom-code:build"}).result(2)
     .tool(10, "m2", "Skill", {"skill": "loom-code:ship"}).reply(30, "m3").save())
    agent_log(tmp_path, "a", "general-purpose").user(5, "do it").reply(6, "a1").save()
    agent_log(tmp_path, "b", "general-purpose").user(15, "do it").reply(16, "b1").save()
    agent_log(tmp_path, "c", "general-purpose", branch=f"feat/{OTHER}").user(15, "do it").reply(16, "c1").save()
    changes = mcc.measure([tmp_path], {CHANGE, OTHER}).changes
    assert {name: [run.stage for run in change.runs] for name, change in changes.items()} == {
        CHANGE: ["build", "ship"], OTHER: ["ship"]}


def test_a_subagent_prompt_names_the_change_only_when_no_branch_does(tmp_path: Path) -> None:
    other = "2026-12-29-other-change"
    prompt = f"read docs/loom/{CHANGE}/plan.md and docs/loom/intent/{CHANGE}.md"
    main_log(tmp_path, branch="main").user(0, "go").reply(9, "m1").save()
    agent_log(tmp_path, "a", "x", branch="main").user(1, prompt).reply(2, "a1").save()
    agent_log(tmp_path, "b", "x", branch="main").user(1, f"{prompt}, docs/loom/{other}/plan.md").reply(2, "b1").save()
    main_log(tmp_path, "s2", f"feat/{other}").user(0, "go").reply(9, "n1").save()
    agent_log(tmp_path, "c", "x", "s2", "main").user(1, prompt).reply(2, "c1").save()
    result = mcc.measure([tmp_path], {CHANGE, other})
    assert {name: len(change.runs) for name, change in result.changes.items()} == {CHANGE: 1, other: 1}


def test_review_rounds_group_overlapping_reviewers_and_count_a_resume(tmp_path: Path) -> None:
    (main_log(tmp_path).user(0, "go")
     .tool(1, "m1", "Skill", {"skill": "loom-code:closing-review"}).reply(90, "m2").save())
    (agent_log(tmp_path, "r1", "loom-code:reviewer").user(2, "review").reply(10, "a1")
     .user(40, "confirm the fix", isMeta=True, origin={"kind": "coordinator"}).reply(45, "a2").save())
    agent_log(tmp_path, "r2", "loom-code:reviewer").user(3, "review").reply(12, "b1").save()
    change = measure(tmp_path).changes[CHANGE]
    assert change.review_rounds == 2
    assert sorted(run.seconds for run in change.runs) == [9 * 60, 13 * 60]


def test_a_reviewer_outside_closing_review_is_not_a_review_round(tmp_path: Path) -> None:
    main_log(tmp_path).user(0, "go").tool(1, "m1", "Skill", {"skill": "loom-code:write-plan"}).reply(9, "m2").save()
    agent_log(tmp_path, "r1", "loom-code:reviewer").user(2, "review the plan").reply(3, "a1").save()
    assert measure(tmp_path).changes[CHANGE].review_rounds == 0


def test_unmatched_other_and_unreadable_records_are_counted_not_guessed(tmp_path: Path) -> None:
    log = main_log(tmp_path, branch="main").user(0, "go").reply(1, "m1")
    log.lines += ["{broken", "[]", '{"type": "assistant", "message": 3, "timestamp": "nonsense"}']
    log.save()
    main_log(tmp_path, "s2", "feat/2026-11-01-someone-elses-change").user(0, "go").reply(1, "n1").save()
    result = measure(tmp_path)
    assert result.changes == {}
    assert (result.unattributed, result.elsewhere, result.unreadable) == (1, 1, 3)


def run_testers(root: Path, count: int, start: float, version: str | None, tag: str, minutes: float = 1) -> None:
    session = f"s-{tag}"
    log = main_log(root, session).user(start, "go")
    if version:
        log.user(start, "Base directory for this skill: " + PLUGIN.format(version), isMeta=True)
    log.reply(start + 100, f"{tag}-m").save()
    for i in range(count):
        (agent_log(root, f"{tag}{i}", "loom-code:acceptance-tester", session)
         .user(start + 1, "try").reply(start + 1 + minutes, f"{tag}-{i}").save())


SPLIT = {"split_version": (3, 140, 0), "split_time": mcc.parse_time(at(300))}


def test_installed_version_decides_the_side_and_time_only_fills_the_gap(tmp_path: Path) -> None:
    run_testers(tmp_path, 2, 400, "3.139.0", "old-plugin-after-merge")
    run_testers(tmp_path, 3, 400, "3.140.0", "new-plugin")
    run_testers(tmp_path, 4, 0, None, "unknown-early")
    run_testers(tmp_path, 5, 400, None, "unknown-late")
    result = measure(tmp_path, **SPLIT)
    assert (len(result.before), len(result.after), result.version_unknown) == (6, 8, 9)


def test_a_run_takes_the_version_loaded_last_before_it_started(tmp_path: Path) -> None:
    head = "Base directory for this skill: " + PLUGIN
    (main_log(tmp_path).user(0, head.format("3.139.0"), isMeta=True)
     .user(10, head.format("3.140.0"), isMeta=True).reply(30, "m1").save())
    for minute in (5, 15):
        agent_log(tmp_path, f"t{minute}", "loom-code:acceptance-tester").user(minute, "try").reply(minute + 1, f"t{minute}").save()
    result = measure(tmp_path, **SPLIT)
    assert [[run.start for run in side] for side in (result.before, result.after)] == [
        [mcc.parse_time(at(5))], [mcc.parse_time(at(15))]]


@pytest.mark.parametrize(("after", "insufficient"), [(9, True), (10, False)])
def test_small_samples_never_get_a_conclusion(tmp_path: Path, after: int, insufficient: bool) -> None:
    run_testers(tmp_path, 10, 0, "3.139.0", "b", minutes=4)
    run_testers(tmp_path, after, 400, "3.140.0", "a", minutes=1)
    text = mcc.render(measure(tmp_path, **SPLIT))
    assert ("資料不足" in text) is insufficient
    assert ("中位數變化" in text) is not insufficient


def test_the_comparison_row_holds_count_total_median_and_share(tmp_path: Path) -> None:
    for minutes in (1, 2, 6):
        run_testers(tmp_path, 1, 0, "3.139.0", f"m{minutes}", minutes=minutes)
    assert "| 前 | 3 | 9.0 | 2.0 | 100% |" in mcc.render(measure(tmp_path, **SPLIT))


def test_slowest_twelve_share() -> None:
    assert mcc.top_share([10.0] * 12 + [1.0] * 80, 12) == pytest.approx(0.6)
    assert mcc.top_share([], 12) is None


def test_steps_are_ranked_by_fresh_tokens(tmp_path: Path) -> None:
    (main_log(tmp_path).user(0, "go")
     .tool(1, "m1", "Skill", {"skill": "loom-code:build"}).reply(30, "m2").save())
    agent_log(tmp_path, "a", "loom-code:implementer").user(2, "do it").reply(6, "a1", out=9000).save()
    text = mcc.render(measure(tmp_path))
    ranking = text[text.index("## 步驟用量排名"):]
    assert ranking.index("loom-code:implementer") < ranking.index("主 agent")


def test_since_and_until_bound_what_is_measured(tmp_path: Path) -> None:
    log = main_log(tmp_path).user(0, "go").reply(1, "m1").reply(2, "m2").reply(3, "m3")
    log.save()
    window = {"since": mcc.parse_time(at(1.5)), "until": mcc.parse_time(at(2.5))}
    before = mcc.render(measure(tmp_path, **window))
    change = measure(tmp_path, **window).changes[CHANGE]
    assert (change.usage.output, change.main_seconds) == (10, 30)  # minute 1.5 to 2, not 1 to 2
    log.reply(4, "m4").save()
    assert mcc.render(measure(tmp_path, **window)) == before


REVIEW = {"skill": "loom-code:closing-review"}
OTHER = "2026-12-29-other-change"


def handed_back_then_resumed(root: Path) -> None:
    main_log(root).user(0, "go").tool(1, "m1", "Skill", REVIEW).reply(300, "m2").save()
    (agent_log(root, "r", "loom-code:reviewer").user(2, "review")
     .tool(10, "a1", "SubagentHandback", {}, tid="h").result(10, "h", toolEndsTurn=True)
     .user(200, "confirm", isMeta=True, origin={"kind": "coordinator"}).reply(205, "a2").save())


def forked_with_copied_history(root: Path) -> None:
    source = main_log(root).user(0, "go").tool(1, "m1", "Skill", REVIEW).result(2)
    for minute, session in ((30, "a2"), (60, "s2")):  # one fork is read before its source, one after
        fork = main_log(root, session)
        fork.lines = [json.dumps({**json.loads(line), "sessionId": session}) for line in source.lines]
        fork.user(minute, "go on").reply(minute + 20, f"{session}-m").save()
        agent_log(root, session, "loom-code:reviewer", session).user(minute + 5, "review").reply(minute + 9, f"{session}-r").save()
    source.reply(20, "m2").save()
    agent_log(root, "r", "loom-code:reviewer").user(5, "review").reply(9, "r1").save()


def message_quoting_another_version(root: Path) -> None:
    (main_log(root).user(0, "go").user(0, "Base directory for this skill: " + PLUGIN.format("3.140.0"), isMeta=True)
     .user(1, "upgraded from " + PLUGIN.format("3.136.0"), isMeta=True, origin={"kind": "coordinator"}).reply(9, "m").save())
    agent_log(root, "t", "loom-code:acceptance-tester").user(2, "try").reply(3, "t1").save()


def local_command_after_a_long_idle(root: Path) -> None:
    (main_log(root).user(0, "go").reply(1, "m1").user(601, "<local-command-caveat>", isMeta=True)
     .user(601, "<command-name>/model</command-name>").user(602, "next").reply(603, "m2").save())


def compacted_while_working(root: Path) -> None:
    (main_log(root).user(0, "go").tool(1, "m1", "Bash", {}).result(2)
     .user(5, "This session is being continued", isCompactSummary=True).reply(6, "m2").save())


def prompt_with_a_bare_id_and_another_path(root: Path) -> None:
    main_log(root, branch="main").user(0, "go").reply(9, "m1").save()
    (agent_log(root, "a", "x", branch="main")
     .user(1, f"Change id: {CHANGE}. Follow the pattern in docs/loom/{OTHER}/plan.md").reply(2, "a1").save())


def acceptance_without_a_version(root: Path) -> None:
    main_log(root).user(0, "go").reply(9, "m1").save()
    agent_log(root, "t", "loom-code:acceptance-tester").user(1, "try").reply(2, "t1").save()


@pytest.mark.parametrize(("write", "read", "expected"), [
    (handed_back_then_resumed, lambda r: (r.changes[CHANGE].runs[0].seconds, r.changes[CHANGE].review_rounds), (13 * 60, 2)),
    (forked_with_copied_history, lambda r: r.changes[CHANGE].review_rounds, 3),
    (message_quoting_another_version, lambda r: (len(r.before), len(r.after)), (0, 1)),
    (local_command_after_a_long_idle, lambda r: r.changes[CHANGE].main_seconds, 2 * 60),
    (compacted_while_working, lambda r: r.changes[CHANGE].main_seconds, 6 * 60),
    (prompt_with_a_bare_id_and_another_path, lambda r: OTHER in r.changes, False),
    # With no split time the run is on neither side, so the report must not say that time placed it.
    (acceptance_without_a_version,lambda r: "1 次看不出版本，依開始時間分邊" in mcc.render(r), False),
])
def test_measure_reallogshape_givestruenumbers(tmp_path: Path, write, read, expected: object) -> None:
    """A log shape Claude Code can write must not silently produce a wrong number or claim."""
    write(tmp_path)
    assert read(mcc.measure([tmp_path], {CHANGE, OTHER}, split_version=(3, 140, 0))) == expected


def test_a_named_agent_is_counted_by_its_real_type(tmp_path: Path) -> None:
    main_log(tmp_path).user(0, "go").reply(9, "m1").save()
    log = agent_log(tmp_path, "t", "given-name").user(1, "try").reply(2, "t1")
    log.path.with_suffix(".meta.json").write_text(json.dumps(
        {"name": "given-name", "agentType": "given-name", "customAgentType": "loom-code:acceptance-tester"}))
    log.save()
    result = measure(tmp_path, **SPLIT)
    assert [run.role for run in result.before] == ["loom-code:acceptance-tester"]


INSTALLED = "/h/.claude/plugins/cache/loom-plugins/loom-code/3.140.0/skills/{}/SKILL.md"
IN_REPO = "/h/loom-plugins/loom-code/skills/ship/SKILL.md"


@pytest.mark.parametrize(("tool", "tool_input", "stage"), [
    ("Read", {"file_path": INSTALLED.format("ship")}, "ship"),
    ("Bash", {"command": f"cat '{INSTALLED.format('ship')}' | head -50"}, "ship"),
    ("Read", {"file_path": "/h/.claude/plugins/synced/0a1b/loom-code~g2/skills/ship/SKILL.md"}, "ship"),
    ("Read", {"file_path": IN_REPO}, "build"),
    ("Bash", {"command": f"cat {INSTALLED.format('ship')} {INSTALLED.format('maintain')}"}, "build"),
    ("Bash", {"command": f"cat {INSTALLED.format('maintain')} loom-code/skills/ship/SKILL.md {IN_REPO}"}, "maintain"),
])
def test_opening_one_installed_skill_file_enters_its_station(tmp_path: Path, tool, tool_input, stage: str) -> None:
    building = {"attributionSkill": "loom-code:build"}  # stays on later replies, because no skill was invoked
    (main_log(tmp_path).reply(0, "m1", **building).tool(1, "m2", tool, tool_input, **building)
     .result(2).reply(9, "m3", **building).save())
    seconds = measure(tmp_path).changes[CHANGE].stage_seconds
    assert max(seconds, key=seconds.get) == stage


@pytest.mark.parametrize(("station", "role", "stage"), [
    ("ship", "implementer", "build"), ("ship", "adversary", "build"), ("closing-review", "implementer", "closing-review"),
    ("build", "acceptance-tester", "closing-review"),
    ("ship", "reviewer", "closing-review"), ("write-plan", "reviewer", "write-plan"),
    ("ship", "general-purpose", "ship"),
])
def test_a_role_that_settles_the_stage_overrides_a_stale_station(tmp_path: Path, station: str, role: str, stage: str) -> None:
    main_log(tmp_path).user(0, "go").tool(1, "m1", "Skill", {"skill": f"loom-code:{station}"}).reply(9, "m2").save()
    agent_log(tmp_path, "a", f"loom-code:{role}").user(2, "do it").reply(3, "a1").save()
    change = measure(tmp_path).changes[CHANGE]
    assert [run.stage for run in change.runs] == [stage]
    assert change.review_rounds == (role == "reviewer" and stage == "closing-review")


def test_the_report_shows_what_it_leaves_out(tmp_path: Path) -> None:
    main_log(tmp_path, branch="main").user(0, "go").reply(9, "m1", out=400).save()
    agent_log(tmp_path, "a", "x", branch="main").user(3, f"work on {CHANGE}").reply(4, "a1").save()
    agent_log(tmp_path, "early", "x").user(1, "do it").reply(3, "e1").save()
    agent_log(tmp_path, "ended", "x").user(0, "do it").reply(1, "d1").save()
    main_log(tmp_path, "s2", "feat/2026-11-01-someone-elses-change").user(2, "x").reply(9, "n1", out=700).save()
    text = mcc.render(measure(tmp_path, since=mcc.parse_time(at(2))))
    assert f"| {CHANGE} | 未歸屬 |" in text
    left_out = [line.split(" | ")[1:] for line in text[text.index("## 沒有算進"):].splitlines() if line.startswith("| ")]
    assert left_out[2:5] == [["1", "501 |"], ["1", "801 |"], ["1", "— |"]]


def test_unrecognised_agent_names_share_one_label(tmp_path: Path) -> None:
    main_log(tmp_path).user(0, "go").tool(1, "m1", "Skill", {"skill": "loom-code:build"}).reply(9, "m2").save()
    for name in ("zebraproject-invoice-check", "zebra-plugin:helper", "loom-zebra:helper", "general-purpose", "loom-code:implementer"):
        agent_log(tmp_path, name.replace(":", "-"), name).user(2, "do it").reply(3, name).save()
    text = mcc.render(measure(tmp_path))
    ranking = text[text.index("## 步驟用量排名"):text.index("## 沒有算進")]
    assert "zebra" not in text
    assert ranking.count("| build | 其他 agent | 3 |") == ranking.count("其他 agent") == 1
    assert "| build | general-purpose | 1 |" in ranking and "| build | loom-code:implementer | 1 |" in ranking


def test_a_log_that_cannot_be_opened_is_counted_and_the_rest_is_measured(tmp_path: Path) -> None:
    good = main_log(tmp_path).user(0, "go").reply(1, "m1").save()
    good.with_name("dangling.jsonl").symlink_to(tmp_path / "gone.jsonl")
    good.with_name("loop.jsonl").symlink_to(good.with_name("loop.jsonl"))
    good.with_name("folder.jsonl").mkdir()
    good.with_name("again.jsonl").symlink_to(good)
    (tmp_path / "alias").symlink_to(tmp_path / "unlistable")
    result = mcc.measure([tmp_path, tmp_path / "unlistable", tmp_path / "alias"], {CHANGE})
    assert (result.unreadable_files, result.changes[CHANGE].usage.output) == (4, 10)
    assert "| 打不開而略過的紀錄檔或資料夾 | 4 | — |" in mcc.render(result)


def test_a_linked_project_folder_is_read_once_and_a_link_loop_ends(tmp_path: Path) -> None:
    logs = tmp_path / "logs"
    main_log(logs).user(0, "go").reply(1, "m1").save()
    linked = main_log(tmp_path / "elsewhere", "s2").user(0, "go").reply(1, "n1").save().parent
    for name, target in (("linked", linked), ("linked-again", linked), ("loop", logs), ("loop-again", logs)):
        (logs / name).symlink_to(target)
    result = measure(logs)
    assert (result.changes[CHANGE].usage.output, result.unreadable_files) == (20, 0)


def test_command_is_read_only_repeatable_and_prints_nothing_private(tmp_path: Path) -> None:
    logs = tmp_path / "logs"
    main_log(logs).user(0, "private words").reply(1, "m1").save()
    main_log(logs, "s2", "feat/2026-11-01-someone-elses-change").user(0, "x").reply(1, "n1").save()
    agent_log(logs, "o", "secret-plugin:helper", "s2", "feat/2026-11-01-someone-elses-change").user(0, "x").reply(1, "o1").save()
    repo = tmp_path / "repo"
    (repo / "docs/loom/intent").mkdir(parents=True)
    (repo / f"docs/loom/intent/{CHANGE}.md").write_text("x")

    def digest() -> list[tuple[str, str, int]]:
        return [(str(p), hashlib.sha256(p.read_bytes()).hexdigest(), p.stat().st_mtime_ns)
                for p in sorted(logs.rglob("*")) if p.is_file()]

    before = digest()
    command = [sys.executable, str(REPO / "scripts/measure_change_cost.py"), "--logs", str(logs), "--repo", str(repo)]
    runs = [subprocess.run(command, capture_output=True, text=True, check=True).stdout for _ in range(2)]
    assert digest() == before
    assert runs[0] == runs[1]
    assert CHANGE in runs[0]
    for private in ("private words", "secret", "someone", str(tmp_path)):
        assert private not in runs[0]


def test_a_missing_log_folder_is_an_error_not_an_empty_report(tmp_path: Path) -> None:
    done = subprocess.run([sys.executable, str(REPO / "scripts/measure_change_cost.py"), "--logs", str(tmp_path / "none")],
                          capture_output=True, text=True)
    assert done.returncode == 2
