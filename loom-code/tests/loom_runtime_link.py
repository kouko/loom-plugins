"""Fake the cached checker runtime so it keeps working when sys.executable is a venv python."""
import shutil
import sys
from pathlib import Path


def link_runtime_python(python: Path) -> None:
    """Symlink `python` (<runtime>/bin/python) to sys.executable; under a venv, give <runtime> the
    venv's pyvenv.cfg and lib so the symlinked interpreter still finds its site-packages."""
    python.symlink_to(sys.executable)
    cfg = Path(sys.prefix) / "pyvenv.cfg"
    if cfg.is_file():
        runtime = python.parent.parent
        shutil.copyfile(cfg, runtime / "pyvenv.cfg")
        (runtime / "lib").symlink_to(Path(sys.prefix) / "lib", target_is_directory=True)
