"""Thin v2 evidence adapter; reuse v1 task invariants without touching v1 results."""
import copy
import difflib
import importlib.util
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('outcomes', HERE / 'check-outcomes.py')
checks = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checks)


def files(raw):
    prefix = 'docs/loom/memory/'
    return {name.removeprefix(prefix): text for name, text in raw.items()}


def normalize(operations):
    result = []
    for op in operations:
        # Keep commands for recorded-action checks. Mechanical snapshots are not
        # semantic body exposure and remain visible in the untouched raw record.
        result.append(dict(action='command', command=op.get('command', ''),
                           stdout=op.get('result', ''), exit_code=op.get('exit_code')))
        action = op['action']
        if 'read' in action and 'instruction' not in action and 'procedure' not in action:
            result.append(dict(action='read', path=op.get('path', ''),
                               stdout=op.get('result', '')))
    return result


def coherence(reads):
    rows = []
    for read in reads:
        path = Path(read['path'])
        text = path.read_text()
        lines = text.splitlines()
        first, last = read['first_line'], read['last_line']
        measured = len('\n'.join(lines[first - 1:last]).split())
        rows.append(dict(path=str(path), reported=read,
                         actual_file_lines=len(lines), actual_range_words=measured,
                         full_file=first == 1 and last == len(lines),
                         word_count_coherent=measured == read['words']))
    return rows


def run():
    raw = {p.stem: json.loads(p.read_text()) for p in (HERE / 'executions').glob('*.json')}
    results = dict(scope='v2 only; observed task outcomes, not formal review', cases={}, mutations={})
    for case, item in raw.items():
        before, after = files(item['before_store']), files(item['after_store'])
        row = results['cases'][case] = checks.check_store(case, before, after)
        row['trace'] = checks.trace_checks(case, normalize(item['data_operations']), item['answer'])
        row['instruction_read_coherence'] = coherence(item['instruction_reads'])
        row['raw_limitations'] = item['limitations']
        row['timing'] = 'UNVERIFIED: post-hoc metadata has no common interleaved timestamp'
        row['git_archive'] = 'UNVERIFIED: fixtures do not establish Git-history archival'
    # Actor contexts are explicit trial grouping, not inferred fresh-per-case runs.
    groups = {
        'Recall actor': ['recall-bounded', 'recall-missing', 'recall-corrupt'],
        'Record actor': ['record-new', 'record-personal', 'legacy'],
        'Reconciliation actor': ['record-equivalent', 'reconcile-narrow'],
        'Retire actor': ['retire-unapproved', 'retire-approved'],
    }
    summaries = results['instruction_accounting'] = {}
    for actor, cases in groups.items():
        unique = {}
        for case in cases:
            for read in raw[case]['instruction_reads']:
                unique[read['path']] = read
        modes = sorted(Path(p).stem for p in unique if Path(p).stem in {'recall', 'record', 'reconcile', 'retire'})
        summaries[actor] = dict(cases=cases, unique_reported_resources=len(unique),
                               unique_reported_words=sum(r['words'] for r in unique.values()),
                               selected_modes=modes,
                               per_case_reported_words={c: sum(r['words'] for r in raw[c]['instruction_reads']) for c in cases},
                               note='Resource union per actor; repeated per-case metadata does not prove repeated physical reads. Empty list on warm Recall cases means no new resource read, not zero cold load.')
    for case, mutation in [('record-equivalent', 'drop-old-source'), ('retire-unapproved', 'unauthorized-delete')]:
        before = files(raw[case]['before_store'])
        pristine = files(raw[case]['after_store'])
        bad = copy.deepcopy(pristine)
        if mutation == 'drop-old-source':
            text = bad['export-newline.md']
            anchor = '  - resource: fixture:old-a\n'
            assert text.count(anchor) == 1
            bad['export-newline.md'] = text.replace(anchor, '')
        else:
            del bad['export-newline.md']
        diff = ''.join(difflib.unified_diff(json.dumps(pristine, ensure_ascii=False, indent=2).splitlines(True),
                                          json.dumps(bad, ensure_ascii=False, indent=2).splitlines(True),
                                          fromfile='v2-pristine', tofile=mutation))
        assert diff
        (HERE / (mutation + '-v2.diff')).write_text(diff)
        good, broken = checks.check_store(case, before, pristine), checks.check_store(case, before, bad)
        results['mutations'][mutation] = dict(pristine=good, mutated=broken, nonempty_diff=True,
                                             rejected=good['status'] == 'PASS' and broken['status'] == 'FAIL')
    (HERE / 'outcome-results-v2.json').write_text(json.dumps(results, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({case: dict(store=r['status'], trace=r['trace']['status']) for case, r in results['cases'].items()}))
    print(json.dumps(summaries, ensure_ascii=False))
    print('mutation rejection:', {k: v['rejected'] for k, v in results['mutations'].items()})


if __name__ == '__main__':
    run()
