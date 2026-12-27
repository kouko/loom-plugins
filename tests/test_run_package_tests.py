"""fix:W1-05 — the package-tests runner runs one pytest session per group."""
# concern: Test discovery must not omit supported names or execute excluded trees.
from __future__ import annotations

import os
import re
import shutil
import signal
import subprocess
import sys
import time
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[1]
RUNNER = REPO / "scripts" / "run_package_tests.py"
sys.path.insert(0, str(RUNNER.parent))
from run_package_tests import GROUPS, TEST_ROOTS, loom_family_commands, split_groups  # noqa: E402


def test_split_groups_separates_on_double_dash() -> None:
    assert split_groups(["a/", "-q", "--then", "b/", "-q"]) == [["a/", "-q"], ["b/", "-q"]]
    assert split_groups(["a/"]) == [["a/"]]
    assert split_groups(["--then", "b/"]) == [["b/"]]


def test_runner_exit_code_is_nonzero_when_a_later_group_fails(tmp_path: Path) -> None:
    ok = tmp_path / "ok"; ok.mkdir()
    (ok / "test_ok.py").write_text("def test_ok():\n    assert True\n")
    bad = tmp_path / "bad"; bad.mkdir()
    (bad / "test_bad.py").write_text("def test_bad():\n    assert False\n")
    good = subprocess.run([sys.executable, str(RUNNER), str(ok), "-q", "-p", "no:cacheprovider"], capture_output=True)
    assert good.returncode == 0, good.stdout
    mixed = subprocess.run([sys.executable, str(RUNNER), str(ok), "-q", "-p", "no:cacheprovider", "--then", str(bad), "-q", "-p", "no:cacheprovider"], capture_output=True)
    assert mixed.returncode != 0


def test_runner_with_no_groups_exits_nonzero() -> None:
    for argv in ([], ["--then"]):
        result = subprocess.run([sys.executable, str(RUNNER), *argv], capture_output=True)
        assert result.returncode == 2, argv


def test_loom_family_only_requires_a_group_name() -> None:
    result = subprocess.run(
        [sys.executable, str(RUNNER), "--loom-family", "--only"],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 2
    assert "--only needs a group" in result.stderr
    unknown = subprocess.run(
        [sys.executable, str(RUNNER), "--loom-family", "--only", "nope"],
        capture_output=True, text=True,
    )
    assert unknown.returncode == 2
    assert "unknown Loom group 'nope'" in unknown.stderr


def test_loom_family_preset_covers_every_ci_test_surface() -> None:
    commands = loom_family_commands(REPO, verbosity="-q")
    rendered = [" ".join(command) for command in commands]

    code = loom_family_commands(REPO, verbosity="-q", only="code")[0]
    assert {"tests", "loom-code/tests"} <= set(code)
    assert "scripts" not in code and ".claude/hooks" not in code
    assert "loom-code/scripts" not in code
    assert any("loom-design/tests" in command for command in rendered)
    assert any(command[3:4] == ["loom-workflow/tests"] for command in commands)
    workflow_scripts = list((REPO / "loom-workflow/tests").glob("test-*.sh"))
    assert workflow_scripts
    for script in workflow_scripts:
        assert any(script.relative_to(REPO).as_posix() in command for command in rendered)

    expected_skill_dirs = sorted(
        path.relative_to(REPO).as_posix()
        for path in (REPO / "loom-workflow/tests").iterdir()
        if path.is_dir() and any(
            test for pattern in ("test_*.py", "*_test.py") for test in path.glob(pattern)
        )
    )
    actual_skill_dirs = sorted(
        command[3] for command in commands
        if command[:3] == [sys.executable, "-m", "pytest"]
        and command[3].startswith("loom-workflow/tests/")
    )
    assert actual_skill_dirs == expected_skill_dirs


def test_workflow_mermaid_group_installs_then_validates_with_no_skip_path() -> None:
    expected = [
        ["npm", "ci", "--prefix", "loom-workflow/tests/mermaid"],
        ["node", "loom-workflow/tests/mermaid/validate_mermaid.mjs"],
        ["bash", "loom-workflow/tests/mermaid-validator-negative.sh"],
    ]
    assert loom_family_commands(REPO, verbosity="-q", only="workflow-mermaid") == expected
    full = loom_family_commands(REPO, verbosity="-q")
    assert all(command in full for command in expected)


def test_loom_family_preset_discovers_relocated_memory_skill_tests() -> None:
    commands = loom_family_commands(REPO, verbosity="-q")
    rendered = [" ".join(command) for command in commands]
    assert any("loom-workflow/tests/loom-memory" in command for command in rendered)


def test_relocated_memory_skill_tests_pass_through_the_workflow_python_command() -> None:
    commands = loom_family_commands(REPO, verbosity="-q", only="workflow-python")
    memory_command = next(
        command for command in commands
        if "loom-workflow/tests/loom-memory" in command[3]
    )
    env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}
    result = subprocess.run(memory_command, capture_output=True, text=True, cwd=REPO, env=env)
    assert result.returncode == 0, result.stdout + result.stderr


def _git(repo: Path, *args: str) -> None:
    subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True)


def _seed_repo(repo: Path) -> None:
    """A real git repository -- the behaviour under test is git's own."""
    (repo / "loom-code" / "tests").mkdir(parents=True)
    (repo / "loom-code" / "tests" / "test_seed.py").write_text("def test_s():\n    pass\n")
    _git(repo, "init", "-q")
    _git(repo, "config", "user.email", "t@example.com")
    _git(repo, "config", "user.name", "T")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "c")


def test_targets_unchanged_without_nested_worktree(tmp_path: Path) -> None:
    repo = tmp_path / "repo"; repo.mkdir()
    _seed_repo(repo)

    commands = loom_family_commands(repo, verbosity="-q")

    assert not any(token.startswith("--ignore") for command in commands for token in command)


def test_nested_worktree_is_ignored(tmp_path: Path) -> None:
    repo = tmp_path / "repo"; repo.mkdir()
    _seed_repo(repo)
    nested = repo / "loom-code" / "tests" / "wt"
    _git(repo, "worktree", "add", "-q", "-b", "wt-branch", str(nested))

    commands = loom_family_commands(repo, verbosity="-q")

    pytest_commands = [c for c in commands if c[:3] == [sys.executable, "-m", "pytest"]]
    assert pytest_commands
    expected = f"--ignore={nested.resolve()}"
    assert all(expected in command for command in pytest_commands)


def _collect_with_runner_ignores(repo: Path) -> str:
    """Collect `loom-code/tests/` with exactly the runner's `--ignore` tokens.

    The `--ignore=` string being present is not the property that matters;
    what matters is that pytest then collects nothing from the nested
    repository. This runs the real collection.
    """
    command = loom_family_commands(repo, verbosity="-q", only="code")[0]
    ignores = [token for token in command if token.startswith("--ignore=")]
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "loom-code/tests/", "-q",
         "-p", "no:cacheprovider", "--collect-only", *ignores],
        cwd=repo, capture_output=True, text=True,
    )
    return result.stdout


def test_nested_worktree_collects_nothing_from_it(tmp_path: Path) -> None:
    repo = tmp_path / "repo"; repo.mkdir()
    _seed_repo(repo)
    nested = repo / "loom-code" / "tests" / "wt"
    _git(repo, "worktree", "add", "-q", "-b", "wt-branch", str(nested))
    (nested / "loom-code" / "tests" / "test_intruder.py").write_text(
        "def test_i():\n    assert False\n")

    assert "test_intruder" not in _collect_with_runner_ignores(repo)


def test_nested_clone_collects_nothing_from_it(tmp_path: Path) -> None:
    """A plain nested repository is not this repository's, exactly as
    `repository_files` already says -- so its tests are not ours to run."""
    repo = tmp_path / "repo"; repo.mkdir()
    _seed_repo(repo)
    inner = repo / "loom-code" / "tests" / "vendor"
    inner.mkdir(parents=True)
    (inner / "test_foreign.py").write_text("def test_foreign():\n    assert False\n")
    _git(inner, "init", "-q")
    _git(inner, "config", "user.email", "t@example.com")
    _git(inner, "config", "user.name", "T")
    _git(inner, "add", "-A")
    _git(inner, "commit", "-q", "-m", "c")

    assert "test_foreign" not in _collect_with_runner_ignores(repo)


def test_loom_family_preset_is_the_only_test_command_named_by_ci_and_kickoff() -> None:
    kickoff = (REPO / "docs/loom/KICKOFF-DEFAULTS.md").read_text(encoding="utf-8")
    assert "scripts/run_package_tests.py --loom-family" in kickoff

    for workflow in (
        REPO / ".github/workflows/loom-code-ci.yml",
        REPO / ".github/workflows/loom-design-ci.yml",
        REPO / ".github/workflows/loom-workflow-ci.yml",
    ):
        text = workflow.read_text(encoding="utf-8")
        assert "scripts/run_package_tests.py --loom-family" in text


# --- tests live in tests/ folders, and the inventory discovers them ---------


def _write_test(path: Path, name: str) -> None:
    path.mkdir(parents=True, exist_ok=True)
    (path / f"test_{name}.py").write_text(f"def test_{name}():\n    pass\n")


def _collected(repo: Path, only: str) -> str:
    """Collect every pytest command of one group exactly as the runner builds it."""
    out = []
    for command in loom_family_commands(repo, verbosity="-q", only=only):
        command = [t for t in command if t not in {"-n", "auto"}]
        result = subprocess.run(
            [*command, "-p", "no:cacheprovider", "--collect-only"],
            cwd=repo, capture_output=True, text=True,
        )
        assert result.returncode == 0, result.stdout + result.stderr
        out.append(result.stdout)
    return "\n".join(out)


def test_code_group_discovers_tests_folders_and_skips_local(tmp_path: Path) -> None:
    repo = tmp_path / "repo"; repo.mkdir()
    _seed_repo(repo)
    _write_test(repo / "tests", "new_root")
    _write_test(repo / "tests" / "hooks", "hook")
    _write_test(repo / "tests" / "local", "local_only")
    _write_test(repo / "loom-code" / "tests", "new_plugin")
    _write_test(repo / "loom-code" / "tests" / "local", "plugin_local_only")

    collected = _collected(repo, "code")

    for name in ("test_new_root", "test_hook", "test_new_plugin", "test_seed"):
        assert name in collected
    assert "local_only" not in collected


def test_design_group_discovers_its_tests_folder(tmp_path: Path) -> None:
    repo = tmp_path / "repo"; repo.mkdir()
    _seed_repo(repo)
    _write_test(repo / "loom-design" / "tests", "design_new")
    _write_test(repo / "loom-design" / "tests" / "local", "design_local_only")
    tests = repo / "loom-design" / "tests"
    (tests / "test_design_new.py").rename(tests / "design_new_test.py")
    (tests / "local" / "test_design_local_only.py").rename(tests / "local" / "design_local_only_test.py")

    collected = _collected(repo, "design")

    assert "test_design_new" in collected
    assert "local_only" not in collected
    (tests / "design_new_test.py").write_text("def test_design_new():\n    assert False\n")
    result = subprocess.run(
        [sys.executable, str(RUNNER), "--loom-family", "--only", "design"],
        cwd=repo, capture_output=True, text=True,
    )
    assert result.returncode == 1, result.stdout + result.stderr
    assert "test_design_new" in result.stdout


def test_workflow_tests_subfolders_run_in_their_own_sessions(tmp_path: Path) -> None:
    """Per-skill subfolders may share basenames, so each is its own session."""
    repo = tmp_path / "repo"; repo.mkdir()
    _seed_repo(repo)
    tests = repo / "loom-workflow" / "tests"
    _write_test(tests, "top")
    for skill in ("alpha", "beta"):
        _write_test(tests / skill, "dup")
    _write_test(tests / "local", "wf_local_only")

    commands = loom_family_commands(repo, verbosity="-q", only="workflow-python")
    collected = _collected(repo, "workflow-python")

    targets = [command[3] for command in commands]
    assert targets == ["loom-workflow/tests", "loom-workflow/tests/alpha", "loom-workflow/tests/beta"]
    assert collected.count("::test_dup") == 2
    assert "test_top" in collected
    assert "local_only" not in collected


def _plant_shell(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("#!/usr/bin/env bash\nexit 0\n")


def test_shell_group_discovers_test_scripts_under_every_root(tmp_path: Path) -> None:
    """A `test-*.sh` in any tests root or its subfolders runs; `tests/local/` does not."""
    repo = tmp_path / "repo"; repo.mkdir()
    _seed_repo(repo)
    planted = [repo / "loom-code/tests/test-x.sh", repo / "loom-workflow/tests/sub/test-y.sh"]
    local = repo / "tests/local/test-z.sh"
    for path in (*planted, local):
        _plant_shell(path)

    commands = loom_family_commands(repo, verbosity="-q", only="workflow-shell")

    for path in planted:
        assert ["bash", path.as_posix()] in commands
    assert not any(local.as_posix() in command for command in commands)


def test_test_roots_are_the_folders_the_pytest_groups_run() -> None:
    assert TEST_ROOTS == (
        "tests", "loom-code/tests", "loom-design/tests", "loom-workflow/tests",
        "claude-only/file-preview/tests",
    )
    commands = loom_family_commands(REPO, verbosity="-q")
    targets = {
        token
        for command in commands
        if command[:3] == [sys.executable, "-m", "pytest"]
        for token in command[3:]
        if not token.startswith("-") and token != "auto"
    }
    # claude-only/file-preview/tests holds shell tests only, so it runs in the shell group.
    assert set(TEST_ROOTS) - {"claude-only/file-preview/tests"} <= targets
    assert ["bash", (REPO / "claude-only/file-preview/tests/test-file-preview-unit.sh").as_posix()] in commands
    assert all(any(t == r or t.startswith(r + "/") for r in TEST_ROOTS) for t in targets)


def test_shell_group_skips_scripts_inside_nested_repositories(tmp_path: Path) -> None:
    """A worktree or clone inside a test root is not ours; neither are its shell tests."""
    repo = tmp_path / "repo"; repo.mkdir()
    _seed_repo(repo)
    worktree = repo / "loom-workflow" / "tests" / "wt"
    _git(repo, "worktree", "add", "-q", "-b", "wt-branch", str(worktree))
    _plant_shell(worktree / "test-x.sh")
    clone = repo / "loom-code" / "tests" / "vendor"
    _plant_shell(clone / "test-x.sh")
    _git(clone, "init", "-q")
    _git(clone, "config", "user.email", "t@example.com")
    _git(clone, "config", "user.name", "T")
    _git(clone, "add", "-A")
    _git(clone, "commit", "-q", "-m", "c")

    commands = loom_family_commands(repo, verbosity="-q", only="workflow-shell")

    assert commands == []


def _invokes_claude(path: Path) -> bool:
    """True when an executable line calls the `claude` CLI as a command."""
    for line in path.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        # A bare `claude` token: preceded by whitespace or shell punctuation
        # (so `.claude/hooks` and `claude-code` do not match), followed by
        # whitespace or end of line.
        if re.search(r"(^|[|&;([ ])\s*claude(?:\s|$)", stripped):
            return True
    return False


def test_ci_run_shell_tests_do_not_invoke_the_claude_cli() -> None:
    """A `test-*.sh` the shell group runs must not shell out to `claude`.

    CI runners do not install the `claude` CLI: the file-preview engine test
    failed on the runner with `exit 127` until it moved to `tests/local/`
    (AGENTS.md routes CLI-dependent tests there; the group skips the folder).
    This pins that class of mislocation.
    """
    commands = loom_family_commands(REPO, verbosity="-q", only="workflow-shell")
    offenders = [
        path.relative_to(REPO).as_posix()
        for command in commands
        if command[:1] == ["bash"]
        for path in [Path(command[1])]
        if _invokes_claude(path)
    ]
    assert offenders == []


# --- the full run: groups together, every failure reported -------------------

SHELL = "loom-workflow/tests"
# Every group's file waits until all four are running; run one by one they time out.
MEET = """
import os, time
from pathlib import Path
def test_meet():
    assert Path("mermaid-done").exists()
    assert os.environ["PYTHONDONTWRITEBYTECODE"] == "1"
    Path(f"ready-{os.getpid()}").touch()
    deadline = time.monotonic() + 20
    while len(list(Path().glob("ready-*"))) < 4:
        assert time.monotonic() < deadline, "the groups did not overlap"
        time.sleep(0.02)
"""


def _family(tmp_path: Path, files: dict[str, str], tools: dict[str, str]) -> tuple[Path, dict[str, str]]:
    """A repository holding `files`, and an environment whose PATH holds only
    git, bash and `tools`, so npm and node are the fakes given here or absent."""
    repo, tools_dir = tmp_path / "repo", tmp_path / "bin"
    repo.mkdir()
    tools_dir.mkdir()
    _git(repo, "init", "-q")
    for name, text in {f"{SHELL}/mermaid-validator-negative.sh": "touch mermaid-done\n", **files}.items():
        (repo / name).parent.mkdir(parents=True, exist_ok=True)
        (repo / name).write_text(text)
    real = {name: f'exec "{shutil.which(name)}" "$@"' for name in ("git", "bash", "touch", "sleep")}
    for name, body in {**real, **tools}.items():
        (tools_dir / name).write_text(f"#!/bin/sh\n{body}\n")
        (tools_dir / name).chmod(0o755)
    env = {k: v for k, v in os.environ.items() if k != "PYTHONDONTWRITEBYTECODE"}
    return repo, {**env, "PATH": str(tools_dir), "PYTEST_XDIST_AUTO_NUM_WORKERS": "1"}


def _full_run(repo: Path, env: dict[str, str], *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(RUNNER), "--loom-family", *args],
        cwd=repo, env=env, capture_output=True, text=True, errors="replace", timeout=60,
    )


def test_groups_together_cover_exactly_the_full_inventory() -> None:
    by_group = [c for group in GROUPS for c in loom_family_commands(REPO, only=group)]
    assert sorted(by_group) == sorted(loom_family_commands(REPO))


def test_full_run_overlaps_the_groups_once_mermaid_is_finished(tmp_path: Path) -> None:
    repo, env = _family(tmp_path, {
        **{f"{root}/test_meet.py": MEET for root in ("tests", "loom-design/tests", SHELL)},
        f"{SHELL}/test-meet.sh": f'PYTHONPATH=tests "{sys.executable}" -c "import test_meet as t; t.test_meet()"\n',
    }, {"npm": "sleep 0.3", "node": "exit 0"})

    result = _full_run(repo, env)

    assert result.returncode == 0, result.stdout + result.stderr
    assert all(f"=== {group}: passed" in result.stdout for group in GROUPS)
    assert "Failed groups" not in result.stdout


def test_full_run_finishes_every_group_and_lists_each_failure(tmp_path: Path) -> None:
    """npm is absent, so its group cannot start; the others still run to the end."""
    repo, env = _family(tmp_path, {
        "loom-design/tests/test_good.py": "def test_good():\n    pass\n",
        f"{SHELL}/test-a.sh": "printf 'a-out \\377\\n'; echo a-err >&2; exit 7\n",
        f"{SHELL}/test-b.sh": "echo b-ran\n",
    }, {"node": "echo node-ran"})

    result = _full_run(repo, env)

    assert result.returncode == 1, result.stdout + result.stderr
    output, _, summary = result.stdout.partition("Failed groups")
    assert "a-out \ufffd\na-err\n" in output
    assert "b-ran" in output and "=== design: passed" in output
    assert "node-ran" not in output and not (repo / "mermaid-done").exists()
    assert "workflow-mermaid" in summary and "npm ci" in summary
    assert "workflow-shell" in summary and "test-a.sh" in summary
    assert "design" not in summary and "test-b.sh" not in summary
    assert "Traceback" not in result.stdout + result.stderr


def test_full_run_group_without_commands_is_not_called_passed(tmp_path: Path) -> None:
    """A group that ran nothing must not read like one whose tests passed."""
    repo, env = _family(tmp_path, {}, {"npm": "exit 0", "node": "exit 0"})

    result = _full_run(repo, env)

    assert "=== workflow-mermaid: passed" in result.stdout, result.stdout + result.stderr
    assert loom_family_commands(repo, only="design") == []
    assert "=== design: passed" not in result.stdout


def test_failure_summary_ascii_output_lists_the_command(tmp_path: Path) -> None:
    """The closing list survives a path that the output encoding cannot hold."""
    repo, env = _family(
        tmp_path, {f"{SHELL}/test-\u6e2c.sh": "exit 3\n"}, {"npm": "exit 0", "node": "exit 0"})

    result = _full_run(repo, {**env, "PYTHONIOENCODING": "ascii"})

    assert result.returncode == 1, result.stdout + result.stderr
    assert "(exit 3)" in result.stdout.partition("Failed groups")[2], result.stderr


def test_only_group_streams_and_stops_at_the_first_failure(tmp_path: Path) -> None:
    repo, env = _family(tmp_path, {
        f"{SHELL}/test-a.sh": "echo a-ran; exit 7\n", f"{SHELL}/test-b.sh": "echo b-ran\n",
    }, {})

    result = _full_run(repo, env, "--only", "workflow-shell")

    assert (result.returncode, result.stdout) == (7, "a-ran\n")


# Runs until it is interrupted, then claims to have passed; its processes are in `pids`.
RUNS_ON = "trap 'exit 0' INT\necho before-stop\nsleep 60 &\necho $$ $! > pids.tmp\nmv pids.tmp pids\nwait\n"
MV = {"mv": f'exec "{shutil.which("mv")}" "$@"'}


@pytest.mark.parametrize("number", [signal.SIGINT, signal.SIGTERM])
def test_interrupted_full_run_leaves_no_test_process(tmp_path: Path, number: int) -> None:
    repo, env = _family(tmp_path, {
        f"{SHELL}/test-a.sh": RUNS_ON,
        f"{SHELL}/test-b.sh": "touch b-ran\n",
    }, {"npm": "exit 0", "node": "exit 0", **MV})
    runner = subprocess.Popen(
        [sys.executable, str(RUNNER), "--loom-family"], cwd=repo, env=env,
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
        # A suite started in the background ignores SIGINT and passes that on.
        preexec_fn=lambda: signal.signal(signal.SIGINT, signal.SIG_DFL),
    )
    pids: list[int] = []
    try:
        deadline = time.monotonic() + 20
        while not (repo / "pids").exists():
            assert time.monotonic() < deadline and runner.poll() is None
            time.sleep(0.02)
        pids = [int(pid) for pid in (repo / "pids").read_text().split()]
        runner.send_signal(number)
        output, _ = runner.communicate(timeout=20)
        assert runner.returncode == 128 + number, output
        assert "before-stop" in output
        assert "test-a.sh (interrupted: exit 0)" in output  # its exit code is not a pass
        assert "test-b.sh (not run: interrupted)" in output
        assert not (repo / "b-ran").exists()
        _assert_gone(pids)
    finally:
        runner.kill()
        for pid in filter(_alive, pids):
            os.kill(pid, signal.SIGKILL)


def _assert_gone(pids: list[int]) -> None:
    deadline = time.monotonic() + 5
    while alive := [pid for pid in pids if _alive(pid)]:
        assert time.monotonic() < deadline, f"still running: {alive}"
        time.sleep(0.02)


def _alive(pid: int) -> bool:
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    return True


# Runs the complete suite with one of its functions wrapped by the code put at PATCH,
# so that a signal arrives at a fixed point of the main thread, not at a point in time.
DRIVER = f"""
import os, signal, sys, threading, time
sys.path.insert(0, {str(RUNNER.parent)!r})
import run_package_tests as runner
signal.signal(signal.SIGINT, signal.default_int_handler)
signal.signal(signal.SIGTERM, signal.SIG_DFL)
as_completed = runner.as_completed
PATCH
sys.exit(runner.main(["--loom-family"]))
"""
# Calls `act()` once test-a.sh runs, and sends SIGTERM while stop() holds the lock.
WHILE_RUNNING = """
def when_running(futures):
    if len(futures) > 1:
        deadline = time.monotonic() + 15
        while not os.path.exists("pids"):
            assert time.monotonic() < deadline, "test-a.sh did not start"
            time.sleep(0.02)
        act()
    return as_completed(futures)
runner.as_completed = when_running

class SignalOnceHeld:
    def __init__(self):
        self.lock = threading.Lock()
    def __enter__(self):
        self.lock.acquire()
        if threading.current_thread() is threading.main_thread():
            signal.raise_signal(signal.SIGTERM)
    def __exit__(self, *_):
        self.lock.release()
class Commands(runner._Commands):
    def __init__(self):
        super().__init__()
        self._lock = SignalOnceHeld()
runner._Commands = Commands
"""


def _driven_run(repo: Path, env: dict[str, str], patch: str) -> subprocess.CompletedProcess:
    """Run the suite under DRIVER; it must end soon and leave no process of RUNS_ON."""
    try:
        result = subprocess.run(
            [sys.executable, "-c", DRIVER.replace("PATCH", patch)],
            cwd=repo, env=env, capture_output=True, text=True, timeout=20,
        )
    finally:
        started = repo / "pids"
        pids = [int(pid) for pid in started.read_text().split()] if started.exists() else []
        try:
            _assert_gone(pids)
        finally:
            for pid in filter(_alive, pids):
                os.kill(pid, signal.SIGKILL)
    return result


def test_second_signal_does_not_break_the_stop(tmp_path: Path) -> None:
    """After SIGINT, SIGTERM arrives inside stop() and at every later line of the run."""
    repo, env = _family(
        tmp_path, {f"{SHELL}/test-a.sh": RUNS_ON}, {"npm": "exit 0", "node": "exit 3", **MV})

    result = _driven_run(repo, env, WHILE_RUNNING + """
def act():
    def signal_again(_frame, event, _arg):
        if event == "line":
            signal.raise_signal(signal.SIGTERM)
        return signal_again
    sys._getframe(2).f_trace = signal_again  # the caller of as_completed
    sys.settrace(lambda *_: None)
    signal.raise_signal(signal.SIGINT)
""")

    assert result.returncode == 128 + signal.SIGINT, result.stdout + result.stderr
    summary = result.stdout.partition("Failed groups")[2]
    assert "validate_mermaid.mjs (exit 3)" in summary
    assert "test-a.sh (interrupted: exit 0)" in summary


def test_signal_during_the_error_path_does_not_hang(tmp_path: Path) -> None:
    repo, env = _family(
        tmp_path, {f"{SHELL}/test-a.sh": RUNS_ON}, {"npm": "exit 0", "node": "exit 0", **MV})

    result = _driven_run(repo, env, WHILE_RUNNING + """
def act():
    raise BrokenPipeError("stdout is closed")
""")

    assert result.returncode == 1, result.stdout + result.stderr
    assert "BrokenPipeError: stdout is closed" in result.stderr


@pytest.mark.parametrize("group", ["workflow-mermaid", "code", "workflow-shell"])
def test_signal_while_groups_are_submitted_lists_every_group(tmp_path: Path, group: str) -> None:
    """The first phase, and the first and the last group of the second one."""
    repo, env = _family(tmp_path, {
        **{f"{root}/test_x.py": "def test_x():\n    pass\n" for root in ("tests", "loom-design/tests", SHELL)},
        f"{SHELL}/test-a.sh": "sleep 60\n",
    }, {"npm": "exit 0", "node": "exit 3"})

    result = _driven_run(repo, env, f"""
class Pool(runner.ThreadPoolExecutor):
    def submit(self, function, commands, group, inventory):
        future = super().submit(function, commands, group, inventory)
        if group == {group!r}:
            signal.raise_signal(signal.SIGTERM)
        return future
runner.ThreadPoolExecutor = Pool
""")

    assert result.returncode == 128 + signal.SIGTERM, result.stdout + result.stderr
    summary = result.stdout.partition("Failed groups")[2]
    assert set(re.findall(r"^- (.+)$", summary, re.M)) == set(GROUPS)


BEFORE_LIST = """
print_failed = runner._print_failed
def signal_then_print(failed):
    signal.raise_signal(signal.SIGTERM)
    print_failed(failed)
runner._print_failed = signal_then_print
"""
AFTER_LAST_GROUP = """
def signal_at_the_end(futures):
    yield from as_completed(futures)
    if len(futures) > 1:
        signal.raise_signal(signal.SIGTERM)
runner.as_completed = signal_at_the_end
"""


@pytest.mark.parametrize("patch, node, code", [
    (BEFORE_LIST, "exit 3", 1), (AFTER_LAST_GROUP, "exit 0", 0),
], ids=["failure", "no-failure"])
def test_signal_after_every_group_ended_keeps_the_result(
    tmp_path: Path, patch: str, node: str, code: int
) -> None:
    repo, env = _family(tmp_path, {}, {"npm": "exit 0", "node": node})

    result = _driven_run(repo, env, patch)

    assert result.returncode == code, result.stdout + result.stderr
    assert ("validate_mermaid.mjs (exit 3)" in result.stdout.partition("Failed groups")[2]) == bool(code)
