"""OpenCode v2 loader: each plugin's root index.js registers plugin-qualified
skills and agents on a stub plugin context.

The stub records what `setup(ctx)` hands to `ctx.skill.transform`,
`ctx.agent.transform` and `ctx.command.transform`, and keeps the functions
handed to `ctx.tool.hook` / `ctx.session.hook` so a test can fire one with an
OpenCode event (a session id starting with `child` has a parent session).
Node is required: a missing node fails, it does not skip.
"""
from __future__ import annotations

import functools
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

from loom_runtime_link import link_runtime_python

REPO_ROOT = Path(__file__).resolve().parents[2]

HARNESS = r"""
import { pathToFileURL } from "node:url";
import { spawnSync } from "node:child_process";
const seen = { skills: [], agents: [], commands: [] };
const hooks = {};
const ctx = {
  skill: { transform: async (fn) => fn({ add: (s) => seen.skills.push(s) }) },
  agent: { transform: async (fn) => fn({ update: (id, f) => { const info = {}; f(info); seen.agents.push({ id, ...info }); } }) },
  command: { transform: async (fn) => fn({ add: (c) => seen.commands.push({ name: c.name, execute: typeof c.execute }) }) },
  session: {
    prompt: async () => {},
    hook: async (name, fn) => { hooks[name] = fn; },
    get: async ({ sessionID }) => ({ data: { id: sessionID, parentID: sessionID.startsWith("child") ? "root" : undefined,
      location: process.env.STUB_SESSION_DIR ? { directory: process.env.STUB_SESSION_DIR } : undefined } }),
  },
  tool: { hook: async (name, fn) => { hooks[name] = fn; } },
};
const mod = (await import(pathToFileURL(process.argv[1]).href)).default;
await mod.setup(ctx);
if (process.argv[2]) {
  let threw = null, event = null;
  for (const fire of [].concat(JSON.parse(process.argv[2]))) {
    threw = null; event = fire.event;
    try { await hooks[fire.hook](fire.event); } catch (e) { threw = e.message; }
    if (!threw && fire.execute) {
      const run = spawnSync("/bin/sh", ["-c", event.input.command], { encoding: "utf8" });
      event.execution = { code: run.status, stdout: run.stdout, stderr: run.stderr };
    }
  }
  console.log(JSON.stringify({ threw, event }));
} else {
  console.log(JSON.stringify({ id: mod.id, ...seen }));
}
"""


@pytest.fixture(autouse=True)
def _own_tmpdir(tmp_path: Path, monkeypatch):
    # The loader deletes tmpdir/loom-opencode on load; keep it off the real one.
    monkeypatch.setenv("TMPDIR", str(tmp_path))
    runtime = tmp_path / "cache/loom-code/python-3.11-pyyaml-6.0.2-v1/bin"
    runtime.mkdir(parents=True)
    link_runtime_python(runtime / "python")
    monkeypatch.setenv("XDG_CACHE_HOME", str(tmp_path / "cache"))


def _node(plugin: str, *args: str, cwd=None, env=None) -> dict:
    node = shutil.which("node")
    assert node, "node is required to exercise the OpenCode loader"
    proc = subprocess.run(
        [node, "--input-type=module", "-e", HARNESS, str(REPO_ROOT / plugin / "index.js"), *args],
        capture_output=True, text=True, timeout=60, cwd=cwd, env=env,
    )
    assert proc.returncode == 0, proc.stderr
    return json.loads(proc.stdout)


@functools.lru_cache(maxsize=None)
def _register(plugin: str) -> dict:
    return _node(plugin)


def _fire(plugin: str, hook: str, event: dict, cwd: Path, env=None) -> dict:
    return _node(plugin, json.dumps({"hook": hook, "event": event}), cwd=cwd, env=env)


def _skill_dirs(plugin: str) -> dict:
    return {p.parent.name: p.read_text(encoding="utf-8")
            for p in (REPO_ROOT / plugin / "skills").glob("*/SKILL.md")}


def _model_invocable(text: str) -> bool:
    front = text.split("---", 2)[1]
    return not re.search(r"^disable-model-invocation:\s*true\s*$", front, re.M)


def test_skills_registered_plugin_qualified():
    for plugin in ("loom-code", "loom-design", "loom-workflow"):
        seen = _register(plugin)
        assert seen["id"] == plugin
        expected = {f"{plugin}:{name}" for name, text in _skill_dirs(plugin).items()
                    if _model_invocable(text)}
        assert {s["id"] for s in seen["skills"]} == expected
        for skill in seen["skills"]:
            assert skill["content"].strip() and skill["description"].strip() not in ("", "|")


def test_both_retros_are_discoverable_as_opencode_model_skills():
    ids = {s["id"] for s in _register("loom-workflow")["skills"]}
    assert {"loom-workflow:project-retro", "loom-workflow:skill-retro"} <= ids
    assert not {"loom-workflow:retro", "loom-workflow:distill-sessions"} & ids


def test_loom_code_registers_router_and_consultable_commands():
    seen = _register("loom-code")
    assert sorted(c["name"] for c in seen["commands"]) == [
        "loom-code:coding-style", "loom-code:engineering-quality", "loom-code:using-loom-code",
    ]
    assert all(c["execute"] == "function" for c in seen["commands"])


def test_disable_model_invocation_read_case_insensitively_with_comment(tmp_path: Path):
    plugin = tmp_path / "demo"
    (plugin / "opencode").mkdir(parents=True)
    (plugin / "skills" / "x").mkdir(parents=True)
    (plugin / "package.json").write_text('{"name": "demo"}', encoding="utf-8")
    shutil.copy(REPO_ROOT / "loom-code" / "index.js", plugin / "index.js")
    shutil.copy(REPO_ROOT / "scripts" / "opencode" / "loader.js", plugin / "opencode" / "loader.js")
    (plugin / "skills" / "x" / "SKILL.md").write_text(
        "---\nname: x\ndisable-model-invocation: True  # user-only\n---\nbody\n", encoding="utf-8")
    assert _node(str(plugin))["skills"] == []


def test_agents_registered_plugin_qualified():
    seen = _register("loom-code")
    expected = {f"loom-code:{p.stem}" for p in (REPO_ROOT / "loom-code" / "agents").glob("*.md")}
    assert {a["id"] for a in seen["agents"]} == expected
    for agent in seen["agents"]:
        assert agent["mode"] == "subagent" and agent["system"].strip()
        first = agent["system"].splitlines()[0]
        assert str(REPO_ROOT / "loom-code") in first and "<plugin>/" in first


def test_plugin_without_agents_registers_no_agents_and_its_entry_commands():
    expected = {
        "loom-design": ["loom-design:using-loom-design"],
        "loom-workflow": ["loom-workflow:goal-create", "loom-workflow:handoff",
                          "loom-workflow:loom-herdr", "loom-workflow:project-retro", "loom-workflow:recap-state", "loom-workflow:roadmap",
                          "loom-workflow:skill-on-demand", "loom-workflow:using-loom-workflow",
                          "loom-workflow:whats-next"],
    }
    for plugin, commands in expected.items():
        seen = _register(plugin)
        assert seen["agents"] == []
        assert [c["name"] for c in seen["commands"]] == commands


def test_shell_push_routed_to_push_hook(tmp_path: Path):
    runtime = tmp_path / "cache/loom-code/python-3.11-pyyaml-6.0.2-v1/bin"
    fake, log = runtime / "python", tmp_path / "python.log"
    fake.unlink()
    fake.write_text(f'#!/bin/bash\necho "$*" >> "{log}"\nexec "{sys.executable}" "$@"\n', encoding="utf-8")
    fake.chmod(0o755)
    env = os.environ.copy()
    write = {"tool": "write", "sessionID": "root", "id": "c0", "input": {"path": "a.md", "content": "x"}}
    assert _fire("loom-code", "execute.before", write, tmp_path, env)["threw"] is None
    assert not log.exists()  # a file tool never reaches the push hook
    shell = {"tool": "shell", "sessionID": "root", "id": "c1", "input": {"command": "ls"}}
    assert _fire("loom-code", "execute.before", shell, tmp_path, env)["threw"] is None
    assert "loom_checker.py push --hook" in log.read_text(encoding="utf-8")


def test_packaged_opencode_delivery_executes_without_claiming_stop(tmp_path):
    context = _fire("loom-code", "context", {"sessionID": "root", "system": []}, tmp_path)
    text = "\n".join(part["text"] for part in context["event"]["system"])
    command = re.search(r'`([^`]+ delivery --json)`', text).group(1)
    assert "OpenCode termination enforcement is unverified" in text
    assert "Antigravity" not in text
    event = {"tool": "shell", "sessionID": "root", "id": "delivery",
             "input": {"command": command}}
    result = _node("loom-code", json.dumps({"hook": "execute.before", "event": event,
                                            "execute": True}), cwd=tmp_path)
    assert result["threw"] is None
    executed = result["event"]["execution"]
    observed = json.loads(executed["stdout"])
    assert executed["code"] == 1 and not observed["complete"]
    assert observed["state"] == "unconfirmed" and observed["next"]


ZH = "請幫我把這個功能的測試補齊，然後說明一下為什麼之前的版本會失敗，謝謝你。"


def test_prompt_file_never_written(tmp_path: Path):
    env = {**os.environ, "TMPDIR": str(tmp_path)}
    for plugin in ("loom-code", "loom-workflow"):
        for session in ("child-1", "root"):
            fires = [{"hook": "prompt", "event": {"sessionID": session, "messageID": "m1",
                                                  "prompt": {"text": ZH}}},
                     {"hook": "execute.after", "event": {**SKILL_CALL, "sessionID": session}}]
            _node(plugin, json.dumps(fires), cwd=tmp_path, env=env)
    assert not (tmp_path / "loom-opencode").exists()


def test_load_removes_prompt_files_left_by_earlier_versions(tmp_path: Path):
    left = tmp_path / "loom-opencode"
    left.mkdir()
    (left / "ses_1.jsonl").write_text("{}\n", encoding="utf-8")
    _node("loom-code", env={**os.environ, "TMPDIR": str(tmp_path)})
    assert not left.exists()
    _node("loom-code", env={**os.environ, "TMPDIR": str(tmp_path)})  # absent: still loads


def test_load_removes_a_linked_prompt_folder_not_its_target(tmp_path: Path):
    target = tmp_path / "elsewhere"
    target.mkdir()
    (target / "keep.jsonl").write_text("{}\n", encoding="utf-8")
    (tmp_path / "loom-opencode").symlink_to(target)
    _node("loom-code", env={**os.environ, "TMPDIR": str(tmp_path)})
    assert not (tmp_path / "loom-opencode").is_symlink()
    assert (target / "keep.jsonl").read_text(encoding="utf-8") == "{}\n"


SKILL_CALL = {"tool": "skill", "sessionID": "root", "id": "c4", "status": "completed",
              "input": {"id": "loom-code:build"}, "result": {"output": "ok", "content": []}}


@pytest.mark.parametrize("plugin, fires, needle", [
    ("loom-code", [("context", {"sessionID": "root", "system": []})], "Station order:"),
    ("loom-code", [("context", {"sessionID": "child-1", "system": []})], None),
    ("loom-workflow", [("prompt", {"sessionID": "root", "messageID": "m1", "prompt": {"text": "hi"}}),
                       ("context", {"sessionID": "root", "system": []})], "Visualization card (loom-workflow)"),
    ("loom-code", [("execute.after", SKILL_CALL)], "in the language and script the user writes in"),
], ids=["session-start", "session-start-child", "visualization-card", "language-anchor"])
def test_session_and_skill_hooks_feed_text_back(tmp_path: Path, plugin, fires, needle):
    env = {**os.environ, "TMPDIR": str(tmp_path)}
    fired = [{"hook": hook, "event": event} for hook, event in fires]
    event = _node(plugin, json.dumps(fired), cwd=tmp_path, env=env)["event"]
    texts = [part["text"] for part in event.get("system", event.get("result", {}).get("content"))]
    if needle is None:
        assert texts == []
    else:
        assert any(needle in text for text in texts), texts


def test_unreachable_handler_allows(tmp_path: Path):
    (tmp_path / "cache/loom-code/python-3.11-pyyaml-6.0.2-v1/bin/python").unlink()
    env = os.environ.copy()
    write = {"tool": "write", "sessionID": "root", "id": "c5",
             "input": {"path": ".git/loom/selections/rec", "content": "x"}}
    assert _fire("loom-code", "execute.before", write, tmp_path, env)["threw"] is None
    benign = {"tool": "shell", "sessionID": "root", "id": "c6", "input": {"command": "ls"}}
    assert _fire("loom-code", "execute.before", benign, tmp_path, env)["threw"] is None


def test_nested_skill_folder_write_noted(tmp_path: Path):
    # OpenCode 2.0.18 sends `path` relative to the session's directory, which
    # differs from the loader process's cwd under the background service.
    project, elsewhere = tmp_path / "proj", tmp_path / "home"
    nested = project / "skills" / "demo" / "assets" / "sub" / "x.md"
    nested.parent.mkdir(parents=True)
    elsewhere.mkdir()
    (project / "skills" / "demo" / "SKILL.md").write_text("---\nname: demo\n---\n", encoding="utf-8")
    nested.write_text("x", encoding="utf-8")
    event = {"tool": "write", "sessionID": "root", "id": "c2", "status": "completed",
             "input": {"path": "skills/demo/assets/sub/x.md", "content": "x"},
             "result": {"output": "Wrote file", "content": [{"type": "text", "text": "Wrote file"}]}}
    env = {**os.environ, "STUB_SESSION_DIR": str(project)}
    result = _fire("loom-workflow", "execute.after", event, elsewhere, env)["event"]["result"]
    assert any("Skill folder structure violation" in part["text"] for part in result["content"])
    assert "Skill folder structure violation" in result["output"]  # the field OpenCode stores


def test_push_reminder_uses_session_directory(tmp_path: Path):
    repo, elsewhere = tmp_path / "proj", tmp_path / "home"
    repo.mkdir()
    elsewhere.mkdir()
    subprocess.run(["git", "init", "-q", "-b", "feature/demo", str(repo)], check=True)
    call = {"tool": "shell", "sessionID": "root", "id": "c3", "status": "completed",
            "input": {"command": "git push --dry-run origin HEAD"},
            "result": {"output": "pushed", "content": [{"type": "text", "text": "pushed"}]}}
    fires = [{"hook": "execute.before", "event": call}, {"hook": "execute.after", "event": call}]
    env = {**os.environ, "STUB_SESSION_DIR": str(repo)}
    output = _node("loom-code", json.dumps(fires), cwd=elsewhere, env=env)["event"]["result"]["output"]
    assert "change not identified" in output and "not inside a git work tree" not in output


@pytest.mark.parametrize("command, refused", [
    ("cd {main} && git commit -m change", True),
    ("git -C {main} merge feature", True),
    ("git -C {main} merge --ff-only origin/main", False),
    ("git push origin HEAD:main", True),
    ("git push origin HEAD:feature", False),
])
def test_main_spellings_refused_from_feature_session(tmp_path: Path, command, refused):
    main, feature = tmp_path / "main", tmp_path / "feature"
    subprocess.run(["git", "init", "-q", "-b", "main", str(main)], check=True)
    subprocess.run(["git", "-C", str(main), "-c", "user.name=T", "-c", "user.email=t@example.com",
                    "commit", "-q", "--allow-empty", "-m", "initial"], check=True)
    subprocess.run(["git", "-C", str(main), "worktree", "add", "-q", "-b", "feature", str(feature)],
                   check=True)
    subprocess.run(["git", "-C", str(main), "remote", "add", "origin", "../published"], check=True)
    subprocess.run(["git", "-C", str(main), "update-ref", "refs/remotes/origin/main", "main"], check=True)
    call = {"tool": "shell", "sessionID": "root", "id": "c7",
            "input": {"command": command.format(main=main)}}
    env = {**os.environ, "STUB_SESSION_DIR": str(feature)}
    threw = _fire("loom-code", "execute.before", call, tmp_path, env)["threw"]
    assert ("main/master" in threw) if refused else threw is None, threw
