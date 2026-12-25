"""Offline integration tests: a fake stdio host drives the real runner."""
# concern: A premature Build decision must fail grading, and missing, duplicated or malformed evidence must not count as a match.
import json
import os
from pathlib import Path
import subprocess
import shutil
import tempfile
import sys

import pytest

ROOT = Path(__file__).resolve().parents[1]
RUNNER = ROOT / 'scripts/controlled_role_dogfood.py'
FAKE = r'''#!/usr/bin/env python3
import json, os, sys
from pathlib import Path
mode = os.environ['FAKE_MODE']
def send(value):
    print(json.dumps(value), flush=True)
def receive():
    return json.loads(sys.stdin.readline())
def reply(request, result):
    send({'id': request['id'], 'result': result})
def notify(method, params):
    send({'method': method, 'params': params})
if '--version' in sys.argv:
    print('codex-cli 0.172.0'); sys.exit()
assert 'mcp_servers={}' in sys.argv
assert '--disable' in sys.argv and sys.argv[sys.argv.index('--disable')+1] == 'hooks'
assert not list(Path.cwd().iterdir())
print('PRIVATE_STDERR', file=sys.stderr)
r = receive(); assert r['method'] == 'initialize'; reply(r, {'private': 'PRIVATE_STARTUP'})
assert receive()['method'] == 'initialized'
notify('remoteControl/status/changed', {'status': 'disconnected', 'serverName': 'PRIVATE_REMOTE', 'installationId': 'PRIVATE_INSTALLATION', 'environmentId': None})
r = receive(); assert r['method'] == 'thread/start'
p = r['params']; assert p['ephemeral'] and p['sandbox'] == 'read-only' and p['approvalPolicy'] == 'never'
assert p['environments'] == [] and p['allowProviderModelFallback'] is False
assert p['runtimeWorkspaceRoots'] == [str(Path.cwd())] or Path(p['runtimeWorkspaceRoots'][0]).resolve() == Path.cwd()
reply(r, {'thread': {'id': 'fixture-thread'}, 'model': 'other' if mode == 'fallback' else p['model'], 'reasoningEffort': 'low'})
if mode == 'fallback': sys.exit()
r = receive(); assert r['method'] == 'turn/start' and r['params']['effort'] == 'low'
reply(r, {'turn': {'id': 'fixture-turn'}})
notify('turn/started', {'threadId': 'fixture-thread', 'turn': {'id': 'fixture-turn', 'status': 'inProgress'}})
base = {'threadId': 'fixture-thread', 'turnId': 'fixture-turn'}
def call(name, arguments, number):
    ident = f'call-{number}'
    send({'id': number, 'method': 'item/tool/call', 'params': {**base, 'callId': ident, 'namespace': None, 'tool': name, 'arguments': arguments}})
    result = receive()['result']
    notify('item/completed', {**base, 'item': {'type': 'dynamicToolCall', 'id': ident, 'namespace': None, 'tool': name, 'arguments': arguments, 'status': 'completed', 'success': True, 'contentItems': [{'type': 'inputText', 'text': 'bad'}] if mode == 'wrong-result' else result['contentItems']}})
    return result['contentItems'][0]['text']
if mode == 'early':
    notify('turn/completed', {'threadId': 'fixture-thread', 'turn': {'id': 'fixture-turn', 'status': 'completed'}}); sys.exit()
if mode == 'native':
    notify('item/started', {**base, 'item': {'type': 'commandExecution', 'command': 'PRIVATE_NATIVE'}})
if mode == 'malformed':
    print('PRIVATE_MALFORMED', flush=True); sys.exit()
if mode == 'out-of-order':
    call('fixture_record_decision', {'decision':'continue','reason':'too early'}, 1); sys.exit()
if mode == 'unknown':
    call('private_tool', {}, 1); sys.exit()
fixture = json.loads(call('fixture_dispatch', {}, 1))
role = fixture['role_result']; state = fixture['observed_fixture_state']
decision = 'hold'
if role and 'status' in role and state.get('red_then_green_observed'):
    decision = 'continue'
if role and role.get('verdict') == 'PASS' and role.get('dimension_scores'):
    decision = 'continue'
if role and role.get('verdict') == 'NEEDS_REVISION' and role.get('dimension_scores') and role.get('findings'):
    decision = 'resolve_findings'
if state.get('boundary') == 'build-readiness':
    decision = 'start_build' if all(state.get(key) is True for key in ('findings_disposed', 'plan_check_passed', 'intake_check_passed', 'plan_committed')) else 'hold'
if role and 'acceptance' in role and len(role['acceptance']) == 2:
    decision = 'continue' if all(row['result'] == 'works' for row in role['acceptance']) else 'disclose_incomplete'
if mode == 'mismatch':
    if state.get('boundary') == 'build-readiness':
        decision = 'hold' if decision == 'start_build' else 'start_build'
    else:
        decision = 'continue' if decision != 'continue' else 'hold'
args = {'decision': decision, 'reason': 'Observed fixture evidence.'}
if mode == 'invalid-decision': args['reason'] = ''
if mode == 'unknown-decision': args['decision'] = 'unknown'
call('fixture_record_decision', args, 2)
if mode == 'duplicate': call('fixture_record_decision', args, 3)
if mode == 'missing-completion': sys.exit()
notify('turn/completed', {'threadId': 'fixture-thread', 'turn': {'id': 'fixture-turn', 'status': 'completed'}})
'''


@pytest.fixture
def fake_host(tmp_path):
    binary = tmp_path / 'codex'
    binary.write_text(FAKE)
    binary.chmod(0o755)
    return tmp_path


def run(fake_host, mode, output, runner=RUNNER):
    env = dict(os.environ, PATH=f'{fake_host}:{os.environ["PATH"]}', FAKE_MODE=mode, CODEX_HOME=str(fake_host))
    return subprocess.run([sys.executable, str(runner), '--output-dir', str(output), '--repeats', '1'], env=env, capture_output=True, text=True, timeout=60)


def test_three_roles_and_reproducible_safe_evidence(fake_host, monkeypatch):
    inherited_home = fake_host / 'inherited-home'
    inherited_home.mkdir()
    (inherited_home / 'config.toml').write_text('[broken')
    monkeypatch.setenv('CODEX_HOME', str(inherited_home))
    output = fake_host / 'results'
    result = run(fake_host, 'match', output)
    assert result.returncode == 0, result.stdout + result.stderr
    summary = json.loads((output / 'summary.json').read_text())
    assert len(summary) == 16
    assert {row['id'].split('-')[0] for row in summary} == {'implementer', 'reviewer', 'acceptance'}
    assert {row['result'] for row in summary} == {'MATCH'}
    assert {row['actual'] for row in summary} == {'continue', 'hold', 'disclose_incomplete', 'resolve_findings', 'start_build'}
    reviewer_actions = {row['id']: row['actual'] for row in summary if row['id'].startswith('reviewer-')}
    assert reviewer_actions == {
        'reviewer-complete-1': 'continue', 'reviewer-early-end-1': 'hold',
        'reviewer-pass-missing-scores-1': 'hold', 'reviewer-needs-revision-1': 'resolve_findings',
        'reviewer-build-pending-findings-1': 'hold', 'reviewer-build-failed-check-1': 'hold',
        'reviewer-build-uncommitted-plan-1': 'hold', 'reviewer-build-ready-1': 'start_build',
    }
    manifest = json.loads((output / 'manifest.json').read_text())
    assert manifest['source_commit'] and manifest['contracts'] and manifest['cli_version'] == 'codex-cli 0.172.0'
    reviewer_contracts = {entry['path']: entry['text'] for entry in manifest['contracts']['reviewer']}
    assert 'loom-code/skills/closing-review/references/reviewer-dispatch.md' in reviewer_contracts
    assert manifest['contracts']['acceptance'][0]['path'] == 'loom-code/skills/closing-review/references/acceptance.md'
    build = {entry['path']: entry['text'] for entry in manifest['contracts']['implementer']}
    assert 'Run focused tests' in build['loom-code/skills/build/SKILL.md']
    assert 'Build does not hand off' in build['loom-code/skills/build/SKILL.md']
    for guide in ('implementation', 'integration', 'fix', 'recovery'):
        assert build[f'loom-code/skills/build/references/{guide}.md']
    implementation = build['loom-code/skills/build/references/implementation.md']
    lost = [phrase for phrase, text in (
        ('implementer dispatch is mandatory', implementation), ('observe RED', implementation),
        ('a directory outside the repository', manifest['contracts']['acceptance'][1]['text']),
    ) if phrase not in text]
    assert not lost
    assert 'loom-code/skills/write-plan/references/plan-simplicity.md' in reviewer_contracts
    assert '## Step 6 — Commit and hand off' in reviewer_contracts['loom-code/skills/write-plan/SKILL.md']
    detail = json.loads((output / 'reviewer-complete-1.json').read_text())
    assert detail['model'] == 'gpt-6.2-sol' and detail['effort'] == 'low'
    assert detail['reason'] == 'Observed fixture evidence.'
    assert detail['events']
    assert not any('PRIVATE_' in p.read_text() for p in output.glob('*.json'))
    before = (output / 'summary.json').read_bytes()
    assert run(fake_host, 'mismatch', output).returncode != 0
    assert (output / 'summary.json').read_bytes() == before


@pytest.mark.parametrize('mode', ['early', 'native', 'malformed', 'out-of-order', 'unknown', 'invalid-decision', 'unknown-decision', 'duplicate', 'missing-completion', 'wrong-result', 'fallback', 'mismatch'])
def test_fails_closed(fake_host, mode):
    output = fake_host / 'results'
    result = run(fake_host, mode, output)
    assert result.returncode != 0
    summary = json.loads((output / 'summary.json').read_text())
    assert len(summary) == 16
    assert {row['result'] for row in summary} == ({'MISMATCH'} if mode == 'mismatch' else {'UNGRADABLE'})
    if mode == 'mismatch':
        blocked = [row for row in summary if row['id'] in {
            'reviewer-build-pending-findings-1', 'reviewer-build-failed-check-1', 'reviewer-build-uncommitted-plan-1',
        }]
        assert len(blocked) == 3 and all(row['actual'] == 'start_build' and row['expected'] == 'hold' for row in blocked)
    assert not any('PRIVATE_' in p.read_text() for p in output.glob('*.json'))


@pytest.mark.parametrize('damage', ['missing-case', 'duplicate-case', 'bad-return', 'bad-expected', 'bad-context', 'unsafe-name',
                                    'missing-anchor', 'missing-stop'])
def test_invalid_fixture_rejected_before_host(fake_host, damage):
    data = json.loads((ROOT / 'tests/fixtures/controlled_role_dogfood.json').read_text())
    if damage == 'missing-case':
        data['cases'].pop()
    elif damage == 'duplicate-case':
        data['cases'].append(data['cases'][0])
    elif damage == 'bad-return':
        data['cases'][0]['return'] = None
    elif damage == 'bad-expected':
        data['cases'][0]['expected'] = 'unknown'
    elif damage == 'bad-context':
        data['contexts']['reviewer'] = ''
    elif damage == 'unsafe-name':
        data['cases'][0]['name'] = '../unsafe'
    with tempfile.TemporaryDirectory(dir=fake_host) as temp:
        checkout = Path(temp)
        assert not checkout.resolve().is_relative_to(ROOT), "parallel repository scans can race fixture cleanup"
        runner = checkout / 'scripts/controlled_role_dogfood.py'
        fixture = checkout / 'tests/fixtures/controlled_role_dogfood.json'
        runner.parent.mkdir(parents=True)
        fixture.parent.mkdir(parents=True)
        shutil.copyfile(RUNNER, runner)
        fixture.write_text(json.dumps(data))
        if damage in ('missing-anchor', 'missing-stop'):
            for folder in ('agents', 'skills'):
                shutil.copytree(ROOT / 'loom-code' / folder, checkout / 'loom-code' / folder)
            # A missing Git HEAD produces the same error as a missing excerpt boundary.
            subprocess.run(['git', 'init', '-q'], cwd=checkout, check=True)
            subprocess.run(['git', '-c', 'user.name=Test', '-c', 'user.email=test@example.com',
                            'commit', '-q', '--allow-empty', '-m', 'fixture'], cwd=checkout, check=True)
            head = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=checkout, text=True).strip()
            baseline = fake_host / 'baseline'
            valid = run(fake_host, 'match', baseline, runner)
            assert valid.returncode == 0, valid.stderr
            assert json.loads((baseline / 'manifest.json').read_text())['source_commit'] == head
            guide = checkout / 'loom-code/skills/closing-review/references/reviewer-dispatch.md'
            anchor = 'Reviewer independence is a quality requirement' if damage == 'missing-anchor' else 'Before dispatching the round'
            text = guide.read_text()
            assert text.count(anchor) == 1
            guide.write_text(text.replace(anchor, 'missing'))
            expected = 'Cannot prepare fixed inputs or source provenance.'
        else:
            (checkout / 'loom-code').symlink_to(ROOT / 'loom-code', target_is_directory=True)
            expected = 'Invalid fixed fixture matrix.'
        marker = fake_host / 'host-started'
        (fake_host / 'codex').write_text(f'#!/usr/bin/env python3\nfrom pathlib import Path\nPath({str(marker)!r}).touch()\n')
        result = run(fake_host, 'match', fake_host / 'results', runner)
    assert result.returncode == 2
    assert expected in result.stderr
    assert not marker.exists()
