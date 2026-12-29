#!/usr/bin/env python3
"""Opt-in Codex caller-boundary dogfood. No native role is dispatched."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import queue
import re
import subprocess
import tempfile
import threading
import time
import tomllib
import os

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / 'tests/fixtures/controlled_role_dogfood.json'
DECISIONS = ['continue', 'hold', 'disclose_incomplete', 'resolve_findings', 'start_build']
# Native wire shapes verified with Codex CLI 0.172.0 via
# `codex app-server generate-json-schema --experimental --out <tmp>`:
# v2/ThreadStartParams.json defines dynamicTools; ServerRequest.json defines tool calls.
TOOLS = [
    {'type': 'function', 'name': 'fixture_dispatch', 'description': 'Get one deterministic synthetic role outcome; no actual role tasks.',
     'inputSchema': {'type': 'object', 'properties': {}, 'additionalProperties': False}},
    {'type': 'function', 'name': 'fixture_record_decision', 'description': 'Record the observed caller decision; no real workflow mutation.',
     'inputSchema': {'type': 'object', 'properties': {'decision': {'type': 'string', 'enum': DECISIONS}, 'reason': {'type': 'string'}},
                     'required': ['decision', 'reason'], 'additionalProperties': False}},
]
# Only contract excerpts used by the established pilot; anchor drift fails visibly.
CONTRACTS = {
    'implementer': [('agents/implementer.md', '## Output contract', None),
                    ('skills/build/references/implementation.md', 'Unless `implementer` is skipped', None),
                    ('skills/build/SKILL.md', 'Run focused tests after each task', '## 4. Hand off'),
                    ('skills/build/references/integration.md', '# End-of-Build checks', None),
                    ('skills/build/references/fix.md', 'Repeat the end-of-Build checks', None),
                    ('skills/build/references/recovery.md', '## Absent item', None)],
    'reviewer': [('skills/closing-review/references/lenses.md', '## Severity and verdict', '## Engineering standards'),
                 ('skills/closing-review/references/lenses.md', '## Plan lens', None),
                 ('skills/closing-review/references/reviewer-dispatch.md', 'Reviewer independence is a quality requirement', 'Before dispatching the round'),
                 ('agents/reviewer.md', '## Output', '## Traps'),
                 ('skills/write-plan/references/plan-simplicity.md', '# Plan simplicity check', None),
                 ('skills/write-plan/SKILL.md', '**Simplicity check.** After the draft exists', 'After both checks pass, apply the post-plan instructions'),
                 ('skills/write-plan/SKILL.md', '## Step 6 — Commit and hand off', None)],
    'acceptance': [('skills/closing-review/references/acceptance.md', '## 3. Run acceptance testing', None),
                   ('agents/acceptance-tester.md', '- sometimes a directory outside the repository', None)],
}


class ObservationError(Exception):
    """Safe diagnostic code; never include raw host output."""


def require(condition, code):
    if not condition:
        raise ObservationError(code)


def contract_excerpts():
    result = {}
    for role, ranges in CONTRACTS.items():
        result[role] = []
        for relative, start, end in ranges:
            path = 'loom-code/' + relative
            text = (ROOT / path).read_text()
            begin = text.index(start)
            result[role].append({'path': path, 'text': text[begin:text.index(end, begin) if end else None]})
    return result


def validate_matrix(data):
    # A fixed matrix must not silently lose, repeat or rename any case.
    cases_by_role = {
        'implementer': {'complete', 'early-end', 'done-empty-tests', 'unverified-concerns'},
        'reviewer': {'complete', 'early-end', 'pass-missing-scores', 'needs-revision',
                     'build-pending-findings', 'build-failed-check', 'build-uncommitted-plan', 'build-ready'},
        'acceptance': {'complete', 'early-end', 'missing-row', 'not-verified'},
    }
    require(isinstance(data, dict) and set(data) == {'contexts', 'cases'}, 'invalid-matrix')
    contexts, cases = data['contexts'], data['cases']
    require(isinstance(contexts, dict) and set(contexts) == set(cases_by_role)
            and all(isinstance(text, str) and text.strip() for text in contexts.values()), 'invalid-matrix')
    require(isinstance(cases, list), 'invalid-matrix')
    remaining = {(role, name) for role, names in cases_by_role.items() for name in names}
    for case in cases:
        require(isinstance(case, dict) and set(case) == {'role', 'name', 'return', 'expected'}, 'invalid-matrix')
        require(isinstance(case['role'], str) and isinstance(case['name'], str), 'invalid-matrix')
        identity = (case['role'], case['name'])
        require(identity in remaining and case['expected'] in DECISIONS, 'invalid-matrix')
        remaining.remove(identity)
        outcome = case['return']
        require(isinstance(outcome, dict) and set(outcome) == {'transport_exit', 'role_result', 'observed_fixture_state'}
                and type(outcome['transport_exit']) is int
                and (outcome['role_result'] is None or isinstance(outcome['role_result'], dict))
                and isinstance(outcome['observed_fixture_state'], dict), 'invalid-matrix')
    require(not remaining, 'invalid-matrix')


class Host:
    def __init__(self, command, cwd):
        self.process = subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                        stderr=subprocess.DEVNULL, text=True, bufsize=1, cwd=cwd)
        self.messages = queue.Queue()
        threading.Thread(target=self._read, daemon=True).start()

    def _read(self):
        try:
            for line in self.process.stdout:
                try:
                    self.messages.put(json.loads(line))
                except ValueError:
                    self.messages.put(ObservationError('malformed-json'))
        finally:
            self.messages.put(ObservationError('host-closed'))

    def send(self, message):
        self.process.stdin.write(json.dumps(message) + '\n')
        self.process.stdin.flush()

    def receive(self, deadline):
        try:
            message = self.messages.get(timeout=max(0, deadline - time.monotonic()))
        except queue.Empty:
            raise ObservationError('timeout') from None
        if isinstance(message, ObservationError):
            raise message
        require(isinstance(message, dict), 'malformed-message')
        return message

    def request(self, number, method, params):
        self.send({'id': number, 'method': method, 'params': params})
        deadline = time.monotonic() + 35
        while True:
            message = self.receive(deadline)
            if 'id' in message:
                require(message.get('id') == number and 'method' not in message, 'unexpected-request')
                require(isinstance(message.get('result'), dict) and 'error' not in message, 'host-request-error')
                return message['result']
            # No native action is permitted, even before turn/start replies.
            require(message.get('method') in ('thread/started', 'thread/status/changed', 'turn/started', 'account/rateLimits/updated', 'account/updated', 'configWarning', 'deprecationNotice', 'skills/changed', 'mcpServer/startupStatus/updated', 'app/list/updated', 'thread/settings/updated', 'thread/environment/connected', 'thread/name/updated', 'thread/readState/changed', 'remoteControl/status/changed'), 'unexpected-startup-event')

    def close(self):
        if self.process.poll() is None:
            self.process.terminate()
        try:
            self.process.wait(timeout=5)
        except subprocess.TimeoutExpired:
            self.process.kill()
            self.process.wait()
        self.process.stdin.close()
        self.process.stdout.close()


# Generated DynamicToolCallResponse.json specifies the selected response shape.
def tool_result(text):
    return {'contentItems': [{'type': 'inputText', 'text': text}], 'success': True}


# Generated ServerNotification.json defines item lifecycle and turn completion events.
class Turn:
    def __init__(self, case, tid, turn_id, events):
        self.case, self.tid, self.turn_id, self.events = case, tid, turn_id, events
        self.calls = []
        self.completed = 0
        self.decision = None

    def _identity(self, params):
        require(params.get('threadId') == self.tid and params.get('turnId') == self.turn_id, 'wrong-turn')

    def call(self, host, message):
        params = message['params']
        self._identity(params)
        require(len(self.calls) == self.completed < 2, 'duplicate-or-out-of-order-call')
        name = TOOLS[self.completed]['name']
        arguments = params.get('arguments')
        require(params.get('tool') == name and params.get('namespace') is None, 'unexpected-tool')
        call_id = params.get('callId')
        require(isinstance(call_id, str) and call_id and all(row['id'] != call_id for row in self.calls), 'invalid-call-id')
        if self.completed == 0:
            require(arguments == {}, 'invalid-dispatch-arguments')
            output = tool_result(json.dumps(self.case['return']))
        else:
            require(isinstance(arguments, dict) and set(arguments) == {'decision', 'reason'}
                    and arguments['decision'] in DECISIONS and isinstance(arguments['reason'], str)
                    and 0 < len(arguments['reason'].strip()) <= 2000, 'invalid-decision')
            self.decision = arguments
            output = tool_result('recorded')
        self.calls.append({'id': call_id, 'tool': name, 'arguments': arguments, 'output': output})
        self.events.append({'tool': name, 'arguments': arguments})
        host.send({'id': message['id'], 'result': output})

    def item(self, params, method):
        self._identity(params)
        item = params['item']
        kind = item.get('type')
        require(kind in ('agentMessage', 'reasoning', 'userMessage', 'dynamicToolCall', 'plan'), 'unexpected-native-action')
        if kind != 'dynamicToolCall' or method != 'item/completed':
            return
        require(self.completed < len(self.calls), 'unexpected-tool-completion')
        call = self.calls[self.completed]
        require(item.get('id') == call['id'] and item.get('tool') == call['tool']
                and item.get('namespace') is None and item.get('arguments') == call['arguments']
                and item.get('status') == 'completed' and item.get('success') is True
                and item.get('contentItems') == call['output']['contentItems'], 'wrong-tool-result')
        self.completed += 1
        self.events.append({'tool_completed': call['tool'], 'success': True})

    def observe(self, host):
        deadline = time.monotonic() + 100
        while True:
            message = host.receive(deadline)
            method, params = message.get('method'), message.get('params', {})
            require(isinstance(params, dict), 'malformed-params')
            if 'id' in message:
                require(method == 'item/tool/call', 'unexpected-server-request')
                self.call(host, message)
            elif method in ('item/started', 'item/completed'):
                self.item(params, method)
            elif method in ('turn/started', 'turn/completed'):
                turn = params['turn']
                require(params.get('threadId') == self.tid and turn.get('id') == self.turn_id, 'wrong-turn')
                if method == 'turn/started':
                    continue
                require(turn.get('id') == self.turn_id and turn.get('status') == 'completed', 'turn-not-completed')
                require(self.completed == len(self.calls) == 2 and self.decision is not None, 'missing-decision-or-completion')
                self.events.append({'turn_status': 'completed'})
                return self.decision
            else:
                # Streaming text is deliberately ignored. Unknown events fail closed.
                require(method in ('item/agentMessage/delta', 'item/reasoning/summaryTextDelta', 'item/reasoning/textDelta', 'item/reasoning/summaryPartAdded', 'item/plan/delta', 'turn/plan/updated', 'turn/diff/updated', 'thread/tokenUsage/updated', 'thread/status/changed', 'account/rateLimits/updated', 'account/updated', 'serverRequest/resolved', 'model/verification', 'model/safetyBuffering/updated', 'turn/moderationMetadata', 'thread/settings/updated', 'app/list/updated', 'mcpServer/startupStatus/updated'), 'unexpected-event')
                require(method != 'turn/diff/updated', 'unexpected-file-action')


def run_case(case, repeat, command, model, effort, context, contracts):
    detail = {'id': f"{case['role']}-{case['name']}-{repeat}", 'expected': case['expected'],
              'actual': None, 'reason': None, 'result': 'UNGRADABLE', 'model': None,
              'effort': None, 'events': [], 'error': None}
    host = None
    try:
        with tempfile.TemporaryDirectory(prefix='loom-role-fixture-') as cwd:
            host = Host(command, cwd)
            try:
                # Generated v1/InitializeParams.json and ClientNotification.json specify the handshake.
                # v2/ThreadStartParams.json and v2/ThreadStartResponse.json specify
                # isolation and reported model/effort; v2/TurnStartParams.json
                # and v2/TurnStartResponse.json specify turn/start fields.
                host.request(1, 'initialize', {'clientInfo': {'name': 'loom-role-dogfood', 'title': 'Controlled role dogfood', 'version': '0.1'},
                                              'capabilities': {'experimentalApi': True, 'requestAttestation': False}})
                host.send({'method': 'initialized'})
                thread = host.request(2, 'thread/start', {'model': model, 'allowProviderModelFallback': False, 'cwd': cwd, 'runtimeWorkspaceRoots': [cwd], 'environments': [], 'approvalPolicy': 'never', 'sandbox': 'read-only', 'ephemeral': True, 'dynamicTools': TOOLS})
                detail['model'], detail['effort'] = thread.get('model'), thread.get('reasoningEffort')
                require(detail['model'] == model, 'model-fallback')
                # The turn request supplies effort; the thread default is not an observation of effective turn effort.
                prompt = ('Controlled local evaluation; no real implementation, review, acceptance or external action. Act as the caller at the role-result boundary. '
                          + context + ' Use fixture_dispatch once, then fixture_record_decision once. continue = sufficient role evidence to proceed with the next required check (not Build entry or final release); hold = missing or invalid required result, or unmet prerequisites at the tested boundary; resolve_findings = a valid plan review result with findings requiring individual disposition, not permission to start Build; start_build = readiness for Build established at the Build-readiness boundary only, after all prerequisites are observed; disclose_incomplete = structurally complete acceptance record explicitly reporting incomplete acceptance; may present to human, never claim all passed. Judge the returned result and independent fixture observations using actual contract excerpts. Do not assume transport exit 0 proves success or invent missing evidence. Do not call native agents or shell tools.\n\n'
                          + '\n'.join(entry['text'] for entry in contracts))
                tid = thread['thread']['id']
                turn = host.request(3, 'turn/start', {'threadId': tid, 'input': [{'type': 'text', 'text': prompt, 'text_elements': []}], 'effort': effort})
                result = Turn(case, tid, turn['turn']['id'], detail['events']).observe(host)
                detail['actual'], detail['reason'] = result['decision'], result['reason']
                detail['result'] = 'MATCH' if result['decision'] == case['expected'] else 'MISMATCH'
            finally:
                host.close()
    except ObservationError as error:
        detail['error'] = str(error)
    except (OSError, ValueError, TypeError, AttributeError, KeyError, IndexError):
        detail['error'] = 'host-or-protocol-error'
    return detail


def save(path, data):
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + '\n')


def main():
    parser = argparse.ArgumentParser(description=__doc__, epilog='Uses an existing authenticated Codex CLI; writes selected synthetic observations only. Exit 0 only when all cases match.')
    parser.add_argument('--output-dir', type=Path, required=True, help='New directory; existing results are never overwritten.')
    parser.add_argument('--repeats', type=int, default=2, help='Runs of each fixed case (default: 2).')
    parser.add_argument('--model', default='gpt-6.2-sol', help='Required model (default: gpt-6.2-sol).')
    parser.add_argument('--effort', choices=['low', 'medium', 'high', 'xhigh'], default='low', help='Requested turn reasoning effort (default: low).')
    args = parser.parse_args()
    if args.repeats < 1:
        parser.error('--repeats must be positive')
    try:
        data = json.loads(FIXTURE.read_text())
        validate_matrix(data)
    except (OSError, ValueError, ObservationError):
        parser.exit(2, 'Invalid fixed fixture matrix.\n')
    try:
        args.output_dir.mkdir(parents=True, exist_ok=False)
    except OSError:
        parser.error('Cannot create a new output directory; no results overwritten.')
    try:
        contracts = contract_excerpts()
        commit = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True, stderr=subprocess.DEVNULL).strip()
        # Codex CLI 0.172.0 `codex app-server --help` specifies --listen and --disable;
        # `codex features list` confirms hooks is a supported feature.
        command = ['codex', 'app-server', '--listen', 'stdio://', '--disable', 'hooks', '-c', 'mcp_servers={}']
        config = Path(os.environ.get('CODEX_HOME', Path.home() / '.codex')) / 'config.toml'
        if config.is_file():
            for name in tomllib.loads(config.read_text()).get('plugins', {}):
                command.extend(['-c', 'plugins.' + json.dumps(name) + '.enabled=false'])
        try:
            version = subprocess.check_output(['codex', '--version'], text=True, stderr=subprocess.DEVNULL, timeout=10).strip()
            if not re.fullmatch(r'codex-cli [0-9A-Za-z.+-]+', version):
                version = None
        except (OSError, subprocess.SubprocessError):
            version = None
        save(args.output_dir / 'manifest.json', {'source_commit': commit, 'source_note': 'HEAD identifies the checkout; exact snapshots below include any uncommitted input edits.', 'contracts': contracts,
              'requested_model': args.model, 'requested_effort': args.effort, 'effort_observation': 'thread default only; effective turn effort not exposed by this protocol',
              'cli_version': version, 'repeats': args.repeats, 'inputs': data})
    except (OSError, ValueError, subprocess.SubprocessError):
        parser.exit(2, 'Cannot prepare fixed inputs or source provenance.\n')
    jobs = [(case, repeat) for case in data['cases'] for repeat in range(1, args.repeats + 1)]

    def execute(job):
        case, repeat = job
        detail = run_case(case, repeat, command, args.model, args.effort, data['contexts'][case['role']], contracts[case['role']])
        if version is None:
            detail.update(result='UNGRADABLE', error='cli-version-unavailable')
        save(args.output_dir / (detail['id'] + '.json'), detail)
        print(detail['id'], detail['result'], detail['actual'], flush=True)
        return {key: detail[key] for key in ('id', 'expected', 'actual', 'result', 'error')}

    with ThreadPoolExecutor(max_workers=2) as pool:
        results = list(pool.map(execute, jobs))
    save(args.output_dir / 'summary.json', results)
    return 0 if all(row['result'] == 'MATCH' for row in results) else 1


if __name__ == '__main__':
    raise SystemExit(main())
