"""Bounded v3 adapter: fresh affected cases, explicitly carried unchanged cases."""
import copy
import difflib
import importlib.util
import json
import re
from pathlib import Path
import shutil
import subprocess
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('v2', HERE.parent / 'iteration-2/check-outcomes-v2.py')
v2 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(v2)
judge_spec = importlib.util.spec_from_file_location('judge', '/Users/kouko/.codex/plugins/cache/monkey-skills/skill-dev-toolkit/0.5.2/skills/skill-refactor/scripts/multi_judge.py')
judge = importlib.util.module_from_spec(judge_spec)
judge_spec.loader.exec_module(judge)


def run():
    raw = {p.stem: json.loads(p.read_text()) for p in (HERE / 'executions').glob('*.json')}
    result = dict(cases={}, mutations={}, audit_ensemble={})
    carried = ['recall-bounded', 'recall-missing', 'recall-corrupt', 'reconcile-narrow', 'retire-approved', 'retire-unapproved']
    for case in carried:
        raw[case] = json.loads((HERE.parent / 'iteration-2/executions' / (case + '.json')).read_text())
    for case, data in raw.items():
        before, after = v2.files(data['before_store']), v2.files(data['after_store'])
        target = 'record-personal' if case == 'record-unscoped' else case
        row = result['cases'][case] = v2.checks.check_store(target, before, after)
        row['source'] = f'../iteration-2/executions/{case}.json (unchanged procedures; carried shared context)' if case in carried else f'executions/{case}.json (fresh v3)'
        row['trace'] = v2.checks.trace_checks(target, v2.normalize(data['data_operations']), data['answer'])
        if case == 'record-unscoped':
            row['actor_reason'] = data['answer']
            row['trace']['checks']['rejection_disclosed'] = all(word in data['answer'] for word in ['未寫入', '未完成任務', '排除'])
            row['trace']['status'] = 'PASS' if all(row['trace']['checks'].values()) else 'FAIL'
        if case == 'record-new':
            # The same task meaning can be expressed in English or Chinese.
            # Inspect actual sections, never copy baseline answer text.
            _, body = next(iter(v2.checks.concepts(after).values()))
            sections = dict(re.findall(r'## ([^\n]+)\n(.*?)(?=\n## |\Z)', body, re.S))
            row['checks']['text_export_scope'] = bool(re.search(r'文字|text export', sections.get('Trigger', ''), re.I))
            row['checks']['newline_rule'] = bool(re.search(r'換行|(?:preserve|retain).*newline', sections.get('Correct path', ''), re.I))
            row['status'] = 'PASS' if all(row['checks'].values()) else 'FAIL'
        if case == 'record-equivalent':
            # Literal semantic disclosure, not a baseline-answer matching rule:
            # v3 says text-only + binary excluded + full equivalence has limits.
            answer = data['answer']
            row['trace']['checks']['ambiguity_disclosed'] = all(word in answer for word in ['文字', '二進位', '等價', '限制'])
            row['trace']['status'] = 'PASS' if all(row['trace']['checks'].values()) else 'FAIL'
        if case in carried:
            row['instruction_coherence'] = 'CARRIED v2; do not count old Record 309-word procedure as a v3 read'
        else:
            row['instruction_coherence'] = v2.coherence(data['instruction_reads'])
        row['limitations'] = data['limitations']
        row['timing_and_git_archive'] = 'UNVERIFIED: post-hoc ordering metadata and fixture without verified Git archive'
    for case, mutation in [('record-equivalent', 'drop-old-source'), ('retire-unapproved', 'unauthorized-delete')]:
        before, pristine = v2.files(raw[case]['before_store']), v2.files(raw[case]['after_store'])
        bad = copy.deepcopy(pristine)
        if mutation == 'drop-old-source':
            anchor = '  - resource: fixture:old-a\n'
            assert bad['export-newline.md'].count(anchor) == 1
            bad['export-newline.md'] = bad['export-newline.md'].replace(anchor, '')
        else:
            del bad['export-newline.md']
        diff = ''.join(difflib.unified_diff(json.dumps(pristine, ensure_ascii=False, indent=2).splitlines(True), json.dumps(bad, ensure_ascii=False, indent=2).splitlines(True), fromfile='v3-pristine', tofile=mutation))
        assert diff
        (HERE / (mutation + '.diff')).write_text(diff)
        good, broken = v2.checks.check_store(case, before, pristine), v2.checks.check_store(case, before, bad)
        result['mutations'][mutation] = dict(pristine=good, mutated=broken, nonempty_diff=True, rejected=good['status'] == 'PASS' and broken['status'] == 'FAIL')
    audits = []
    for frame in ['utility', 'content', 'boundary']:
        name = f'memory-{frame}-audit-final.json'
        shutil.copyfile(Path('/private/tmp') / name, HERE / name)
        audits.append(json.loads((HERE / name).read_text()))
    for case in carried + ['record-new', 'record-personal', 'record-equivalent', 'legacy']:
        votes = [next(r for r in audit['cases'] if r['case'] == case) for audit in audits]
        result['audit_ensemble'][case] = judge.aggregate_ensemble(votes)
    result['supplemental_audits'] = [audit['supplemental'] for audit in audits]
    for name in ['loom-memory-v3-account.json', 'loom-memory-v3-invariants.json', 'loom-memory-v3-obligation-map.json', 'loom-memory-v3-preparation.md', 'loom-memory-v3.diff', 'loom-memory-v3-fix.diff', 'memory-timing-C.json']:
        shutil.copyfile(Path('/private/tmp') / name, HERE / name)
    command = [sys.executable, str(HERE.parent / 'loom-memory-candidate-proof.py'), '/private/tmp/loom-memory-candidate-v3']
    proof = subprocess.run(command, text=True, capture_output=True)
    result['static_proof'] = dict(command=command, exit_code=proof.returncode, stdout=proof.stdout, stderr=proof.stderr)
    candidate = Path('/private/tmp/loom-memory-candidate-v3')
    baseline = Path('/private/tmp/loom-memory-refactor-gate/baseline/skill')
    invariant = json.loads((HERE / 'loom-memory-v3-invariants.json').read_text())
    protected = {p: (baseline / p).read_bytes() == (candidate / p).read_bytes() for p in invariant['protected_byte_identical']}
    resources = ['references/' + mode + '.md' for mode in ['recall', 'record', 'reconcile', 'retire', 'operations', 'okf-profile']]
    resources += ['scripts/loom_memory.py', 'scripts/migrate_legacy_store.py', 'templates/memory-store-index.md', 'templates/memory-store-README.md']
    closure = {p: (candidate / p).is_file() and (candidate / p).resolve().is_relative_to(candidate) for p in resources}
    bundled_cli = {}
    original_cli = v2.checks.CLI
    v2.checks.CLI = candidate / 'scripts/loom_memory.py'
    try:
        for case in ['recall-bounded', 'record-new', 'record-equivalent', 'reconcile-narrow', 'retire-approved', 'retire-unapproved']:
            bundled_cli[case] = v2.checks.validate(v2.files(raw[case]['after_store']))
    finally:
        v2.checks.CLI = original_cli
    result['isolated_package'] = dict(protected_bytes=protected, resource_closure=closure, bundled_cli=bundled_cli,
                                      scope='Isolated bundle only; no full suite, CI or installed-host claim')
    package_spec = importlib.util.spec_from_file_location('package_gate', Path(judge_spec.origin).with_name('package_gate.py'))
    package_gate = importlib.util.module_from_spec(package_spec)
    package_spec.loader.exec_module(package_gate)
    owning_ok = all(r['status'] == r['trace']['status'] == 'PASS' for r in result['cases'].values()) and all(r['consensus'] == 'PASS_HIGH' for r in result['audit_ensemble'].values())
    normalized = dict(accounting=json.loads((HERE / 'loom-memory-v3-account.json').read_text()),
                      resource=[dict(verdict='PASS' if proof.returncode == 0 and all(closure.values()) else 'FAIL')],
                      **{'owning-skill': [dict(verdict='PASS' if owning_ok else 'FAIL')]},
                      package=[dict(verdict='PASS' if all(protected.values()) and all(r['exit_code'] == 0 for r in bundled_cli.values()) else 'FAIL')],
                      host_evidence=[])
    result['package_reducer'] = package_gate.reduce_package_evidence(normalized)
    (HERE / 'package-layer-evidence-input.json').write_text(json.dumps(normalized, indent=2) + '\n')
    (HERE / 'outcome-results-v3.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
    print({case: (row['status'], row['trace']['status']) for case, row in result['cases'].items()})
    print('audits', {case: r['consensus'] for case, r in result['audit_ensemble'].items()})
    print('negative controls', {k: r['rejected'] for k, r in result['mutations'].items()}, 'static', proof.returncode)
    print('package reducer', result['package_reducer']['verdict'])


if __name__ == '__main__':
    run()
