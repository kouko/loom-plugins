# concern: A missing or repeated fixture must not masquerade as complete successful coverage.
import json
import os
from pathlib import Path
import runpy
import shutil
import subprocess
import sys
import tempfile

import pytest


ROOT = Path(__file__).resolve().parents[5]
FIXTURE = Path('tests/fixtures/controlled_role_dogfood.json')
RUNNER = Path('scripts/controlled_role_dogfood.py')


@pytest.mark.parametrize('variation', ['empty', 'missing-role', 'duplicate'])
def test_matrix_incomplete_rejected(variation, tmp_path):
    """A damaged fixed matrix must fail rather than report all matches."""
    data = json.loads((ROOT / FIXTURE).read_text())
    assert len(data['cases']) == 12
    if variation == 'empty':
        data['cases'] = []
    elif variation == 'missing-role':
        data['cases'] = [case for case in data['cases'] if case['role'] != 'acceptance']
    else:
        data['cases'].append(data['cases'][0])
    host = tmp_path / 'codex'
    host.write_text(runpy.run_path(str(ROOT / 'tests/test_controlled_role_dogfood.py'))['FAKE'])
    host.chmod(0o755)
    env = dict(os.environ, PATH=f'{tmp_path}:{os.environ["PATH"]}', FAKE_MODE='match', CODEX_HOME=str(tmp_path))
    with tempfile.TemporaryDirectory(dir=ROOT) as temp:
        checkout = Path(temp)
        (checkout / RUNNER).parent.mkdir(parents=True)
        shutil.copyfile(ROOT / RUNNER, checkout / RUNNER)
        (checkout / FIXTURE).parent.mkdir(parents=True)
        (checkout / FIXTURE).write_text(json.dumps(data))
        (checkout / 'loom-code').symlink_to(ROOT / 'loom-code', target_is_directory=True)
        result = subprocess.run([sys.executable, str(checkout / RUNNER), '--output-dir', str(tmp_path / 'results'), '--repeats', '1'],
                                env=env, capture_output=True, text=True, timeout=60)
    assert result.returncode != 0, result.stdout
