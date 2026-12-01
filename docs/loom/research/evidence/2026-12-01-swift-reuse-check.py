"""Read-only checker diagnosis. Never executes application tests or writes attestations."""
import contextlib
import io
import json
from pathlib import Path
import subprocess
import sys
from unittest.mock import patch

scripts = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(scripts))
from loom_checker.attestation import adversarial_route
from loom_checker.helpers import is_program_path, tree_programs
import loom_checker.helpers as helpers
from loom_checker.probes import suite_collection, declared_test_command
from loom_checker.command_handlers.finalize import _finalize, _runner_evidence
from loom_checker.helpers import load_manifest

refs = Path('/private/tmp/komado-reader-stability-worktree')
vf = Path('/Users/kouko/XcodeProjects/komado-Viewfinder')
input_path = Path(__file__).resolve().with_name('2026-12-01-refs-review-input.json')
item = json.loads(input_path.read_text())['adversarial'][0]
artifact = item['artifact']
original_run = subprocess.run

def read_only_run(argv, *args, **kwargs):
    if Path(argv[0].decode() if isinstance(argv[0], bytes) else str(argv[0])).name not in {'git'}:
        raise AssertionError(f'Unexpected external execution blocked: {argv}')
    return original_run(argv, *args, **kwargs)

result = {'checker_scripts': str(scripts), 'cases': []}
with patch('subprocess.run', read_only_run):
    for repo, path in [(refs, artifact), (vf, 'komadoViewfinderTests/komadoViewfinderTests.swift')]:
        result['cases'].append({
            'repo': str(repo), 'artifact': path,
            'declared_test_command': declared_test_command(repo),
            'route': adversarial_route('bash scripts/run-tests.sh', path, repo)[0],
            'suite_collection': suite_collection(repo, path),
            'program_suffix': is_program_path(path),
            'tree_programs': sorted(tree_programs(repo, 'HEAD', [path])),
        })
    stream = io.StringIO()
    result['refs_finalize'] = _finalize(refs, '2026-11-30-reader-correctness-stability', ['--input', str(input_path)], stream, stream)
    result['refs_finalize_output'] = stream.getvalue()
    log = Path(__file__).resolve().with_name('2026-12-01-refs-focused-output.txt').read_text()
    head = original_run(['git', '-C', str(refs), 'rev-parse', 'HEAD'], capture_output=True, text=True, check=True).stdout.strip()
    evidence, failure = _runner_evidence(refs, '2026-11-30-reader-correctness-stability', head, load_manifest(), {'closing_review_a'}, item['command'], artifact, {'route': 'reviewer', 'row': None, 'confirmation': item['confirmation']}, log)
    result['reviewer_evidence_isolated'] = {'evidence_kind': evidence.get('evidence'), 'failure': failure, 'limit': 'historical focused log only; no fresh test execution'}
    with patch.object(helpers, 'PROGRAM_SUFFIXES', helpers.PROGRAM_SUFFIXES | {'.swift'}):
        result['suffix_only_trial'] = {
            'tree_programs': sorted(tree_programs(refs, 'HEAD', [artifact])),
            'suite_collection': suite_collection(refs, artifact),
            'finalize': _finalize(refs, '2026-11-30-reader-correctness-stability', ['--input', str(input_path)], stream, stream),
        }
    result['vf_native_command_route'] = adversarial_route(declared_test_command(vf)[0], 'komadoViewfinderTests/Unit/Utilities/DropFrameStatsTests.swift', vf)[0]
    result['vf_native_command_collection'] = suite_collection(vf, 'komadoViewfinderTests/Unit/Utilities/DropFrameStatsTests.swift')
print(json.dumps(result, ensure_ascii=False, indent=2))
