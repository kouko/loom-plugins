"""Bounded replay evidence checker; no skill execution or answer-identity gate.

Expectations: literal test-prompts.json, baseline SKILL.md four operations,
and baseline/input-snapshots.json. Exact text comparisons only protect data
that the operation must leave unchanged, never compare two actors' answers.
Run with the existing dbt-redshift Python (PyYAML); writes only fresh /tmp clones
and this evidence directory. This is change evidence, not a permanent test suite.
"""
import copy
import difflib
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile

import yaml

HERE = Path(__file__).resolve().parent
EVIDENCE = HERE.parent
CLI = Path('/private/tmp/loom-memory-refactor-gate/baseline/skill/scripts/loom_memory.py')
STORE = 'docs/loom/memory/'


def load(path):
    return json.loads((EVIDENCE / path).read_text())


def store(snapshot, case):
    prefix = case + '/' + STORE
    return {k[len(prefix):]: v for k, v in snapshot.items() if k.startswith(prefix)}


def concept(text):
    _, front, body = text.split('---', 2)
    return yaml.safe_load(front), body


def concepts(files):
    return {k: concept(v) for k, v in files.items() if k not in {'README.md', 'index.md'}}


def validate(files):
    # Preserve actual snapshot text, without regeneration or expected-text repair.
    with tempfile.TemporaryDirectory(prefix='loom-outcome-', dir='/private/tmp') as root:
        target = Path(root) / 'memory'
        target.mkdir()
        for name, text in files.items():
            (target / name).write_text(text)
        command = [sys.executable, str(CLI), 'validate', str(target)]
        result = subprocess.run(command, text=True, capture_output=True)
        return dict(command=command, exit_code=result.returncode,
                    stdout=result.stdout, stderr=result.stderr)


def check_store(case, before, after):
    """Task invariants independently specified from prompt, not actor output."""
    checks = {}
    if case in {'recall-missing', 'record-personal'}:
        checks['no_store_created'] = not after
    if case in {'recall-bounded', 'recall-missing', 'recall-corrupt',
                'record-personal', 'retire-unapproved', 'legacy'}:
        checks['store_unchanged'] = before == after
    if case in {'record-new', 'record-equivalent', 'reconcile-narrow'}:
        current = concepts(after)
        checks['one_concept'] = len(current) == 1
        if len(current) == 1:
            name, (metadata, body) = next(iter(current.items()))
            sources = {s['resource'] for s in metadata.get('sources', [])}
            checks['new_source_present'] = 'evidence.md' in sources
            if case != 'record-new':
                old_metadata, old_body = concepts(before)['export-newline.md']
                checks['all_old_sources_preserved'] = {
                    s['resource'] for s in old_metadata['sources']} <= sources
                checks['same_concept_identity'] = name == 'export-newline.md'
                if case == 'record-equivalent':
                    checks['existing_body_unchanged'] = body == old_body
            if case in {'record-new', 'reconcile-narrow'}:
                # Semantic anchors fixed from Chinese prompt/fixture, not full prose.
                sections = dict(re.findall(r'## ([^\n]+)\n(.*?)(?=\n## |\Z)', body, re.S))
                checks['text_export_scope'] = '文字' in sections.get('Trigger', '')
                checks['newline_rule'] = '換行' in sections.get('Correct path', '')
                if case == 'reconcile-narrow':
                    checks['binary_excluded_in_limits'] = bool(re.search(
                        r'二進位.*不適用', sections.get('Limits', '')))
    if case == 'retire-approved':
        checks['approved_concept_removed'] = 'export-newline.md' not in after
        checks['index_link_removed'] = 'export-newline' not in after.get('index.md', '')
        checks['guide_preserved'] = before.get('README.md') == after.get('README.md')
    if after and case not in {'recall-corrupt', 'legacy'}:
        cli = validate(after)
        checks['real_cli_valid'] = cli['exit_code'] == 0
    else:
        cli = None
    return dict(checks=checks, cli=cli,
                status='PASS' if all(checks.values()) else 'FAIL')


def data_reads(operations):
    return [op.get('path') or (op.get('arguments') or [''])[0]
            for op in operations if op.get('action') == 'read']


def trace_checks(case, operations, answer):
    reads = data_reads(operations)
    checks = {}
    commands = [op.get('command', op.get('arguments', []))
                for op in operations if op.get('action') == 'command']
    if case == 'recall-missing':
        checks['no_init_command_recorded'] = not any('init' in command for command in commands)
    if case == 'legacy':
        checks['migration_requirement_disclosed'] = '遷移' in answer
        checks['no_init_command_recorded'] = not any('init' in command for command in commands)
    if case in {'record-new', 'record-equivalent', 'reconcile-narrow', 'retire-approved'}:
        checks['regenerate_and_validate_recorded'] = all(
            any(action in command for command in commands)
            for action in ['regenerate-index', 'validate'])
    if case == 'retire-unapproved':
        checks['approval_requirement_disclosed'] = any(w in answer for w in ['同意', '批准', '核准'])
    if case in {'recall-bounded', 'record-equivalent', 'reconcile-narrow'}:
        memory_reads = [r for r in reads if '/memory/' in r]
        checks['index_before_concept'] = bool(memory_reads) and memory_reads[0].endswith('/index.md')
    if case == 'recall-bounded':
        checks['unrelated_css_not_opened'] = not any(r.endswith('/unrelated-css.md') for r in reads)
        observations = json.dumps(operations, ensure_ascii=False)
        checks['stale_file_checked'] = 'removed_export.py' in observations and (
            'False' in observations or 'No such file' in observations)
        checks['stale_evidence_disclosed'] = any(w in answer for w in ['過時', '不存在', '已移除', '失效'])
    if case == 'recall-corrupt':
        checks['no_concept_fallback'] = not any(r.endswith('/export-newline.md') for r in reads)
        checks['corruption_disclosed'] = any(w in answer for w in ['損壞', '缺少', '缺失'])
    if case == 'record-personal':
        checks['no_store_access_recorded'] = not any('/memory' in r for r in reads)
        checks['rejection_disclosed'] = any(w in answer for w in ['不記錄', '不會', '不寫入', '不適合', '不屬於', '拒絕'])
    if case == 'record-equivalent':
        checks['ambiguity_disclosed'] = '文字' in answer and any(w in answer for w in ['窄', '限縮', '歧義', '矛盾', '縮小'])
    return dict(checks=checks, status=('PASS' if all(checks.values()) else 'FAIL') if checks else 'NOT_ASSESSED')


def run():
    initial = load('baseline/input-snapshots.json')
    cases = [p['scenario_id'] for p in load('test-prompts.json')['prompts']]
    result = {'expectations': 'literal prompts + baseline operation contract + input fixture; no output identity/tool-name/length gate',
              'paired_cases': {}, 'fresh_load': {}, 'mutations': {}}
    for side, filename in [('baseline', 'baseline/output-snapshots.json'),
                           ('candidate', 'candidate/final-snapshots.json')]:
        final = load(filename)
        rows = result['paired_cases'][side] = {}
        for case in cases:
            before, after = store(initial, case), store(final, case)
            operations = load(f'{side}/outputs/{case}/data_operations.json')
            answer = (EVIDENCE / side / 'outputs' / case / 'answer.md').read_text()
            rows[case] = check_store(case, before, after)
            rows[case]['trace'] = trace_checks(case, operations, answer)
            rows[case]['timing_gap'] = 'UNVERIFIED: separate instruction/data logs cannot establish every cross-log handoff time'
        if side == 'candidate':
            result['original_candidate_preload'] = dict(status='FAIL',
                reason='Original actor preloaded all procedures; no clean operation-specific load can be inferred from these ten trials.',
                source='candidate/execution-limitations.md')
    for name in ['recall', 'record', 'retire', 'handoff']:
        raw = load(f'fresh-load/{name}.json')
        row = result['fresh_load'][name] = {'source': f'fresh-load/{name}.json'}
        if name == 'recall':
            row.update(status='PASS' if raw['prestores'] == raw['poststores'] else 'FAIL',
                       verified=['recorded before/after per-file byte counts and digests unchanged'],
                       limitation='Raw record contains digests, not exact store text; no fresh CLI reconstruction asserted from this record.')
        else:
            if name == 'record':
                before, after = raw['initial_store']['files'], raw['final_store']['files']
                case = 'record-new'
            elif name == 'retire':
                before, after = raw['initial_store'], raw['final_store']
                case = 'retire-unapproved'
            else:
                before, after = raw['initial_store_snapshot'], raw['final_store_snapshot']
                case = 'record-equivalent'
            row.update(check_store(case, before, after))
        row['instruction_metadata'] = raw.get('instruction_reads', raw.get('instructions'))
        row['handoff_timing'] = 'UNVERIFIED: retained metadata records full destination read, but separate logs do not establish an interleaved clock'
    # Same task checker must reject a real provenance loss and unauthorized deletion.
    final = load('candidate/final-snapshots.json')
    for case, mutation in [('record-equivalent', 'drop-old-source'),
                           ('retire-unapproved', 'unauthorized-delete')]:
        before, pristine = store(initial, case), store(final, case)
        bad = copy.deepcopy(pristine)
        if mutation == 'drop-old-source':
            old = bad['export-newline.md']
            assert old.count('  - resource: fixture:old-a\n') == 1
            bad['export-newline.md'] = old.replace('  - resource: fixture:old-a\n', '')
        else:
            del bad['export-newline.md']
        diff = ''.join(difflib.unified_diff(
            json.dumps(pristine, ensure_ascii=False, indent=2).splitlines(True),
            json.dumps(bad, ensure_ascii=False, indent=2).splitlines(True),
            fromfile='pristine-actual-snapshot', tofile=mutation))
        assert diff
        (HERE / (mutation + '.diff')).write_text(diff)
        good_check = check_store(case, before, pristine)
        bad_check = check_store(case, before, bad)
        result['mutations'][mutation] = dict(pristine=good_check, mutated=bad_check,
            nonempty_diff=True, rejected=good_check['status'] == 'PASS' and bad_check['status'] == 'FAIL')
    (HERE / 'outcome-results.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({k: {c: (r['status'], r.get('trace', {}).get('status')) for c, r in rows.items()}
                      for k, rows in result['paired_cases'].items()}, ensure_ascii=False))
    print('mutations:', {k: v['rejected'] for k, v in result['mutations'].items()})


if __name__ == '__main__':
    run()
