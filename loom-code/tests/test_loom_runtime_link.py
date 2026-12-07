"""link_runtime_python keeps a venv interpreter's site-packages when it fakes the cached runtime."""
import subprocess
import sys
from pathlib import Path

import pytest

from loom_runtime_link import link_runtime_python


# concern: environment regression — a faked runtime symlinked to a uv/venv interpreter loses its site-packages and the launcher fails
@pytest.mark.skipif(not (Path(sys.prefix) / "pyvenv.cfg").is_file(), reason="needs a venv python")
def test_linked_venv_python_still_imports_yaml(tmp_path: Path) -> None:
    python = tmp_path / "runtime/bin/python"
    python.parent.mkdir(parents=True)
    link_runtime_python(python)
    result = subprocess.run([str(python), "-E", "-s", "-c", "import yaml"], capture_output=True, text=True)
    assert result.returncode == 0, result.stderr


def test_without_pyvenv_cfg_only_the_symlink_is_created(tmp_path: Path, monkeypatch) -> None:
    monkeypatch.setattr(sys, "prefix", str(tmp_path / "plain-prefix"))
    python = tmp_path / "runtime/bin/python"
    python.parent.mkdir(parents=True)
    link_runtime_python(python)
    assert python.is_symlink()
    assert sorted(p.name for p in (tmp_path / "runtime").iterdir()) == ["bin"]
