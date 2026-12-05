"""Recompute artifact observations, not an independent reviewer verdict."""
import hashlib
import json
import pathlib
import tarfile

BASE=pathlib.Path(__file__).parent
FIXTURE=pathlib.Path('/private/tmp/loom-memory-baseline-cases')
PACKAGE=pathlib.Path('/private/tmp/loom-memory-refactor-gate/baseline')
manifest_raw=(PACKAGE/'manifest.json').read_bytes()
manifest=json.loads(manifest_raw)
assert hashlib.sha256(manifest_raw).hexdigest()=='41d7ceb2fa0b1eb6b9868b773f927107611f33c8d4d0c68c0dc66326e2df03e6'
account=[]
for name, item in manifest['files'].items():
    data=(PACKAGE/'skill'/name).read_bytes()
    assert hashlib.sha256(data).hexdigest()==item['sha256'], name
    account.append(dict(path=name,bytes=len(data),words=len(data.decode().split())))
initial={}
with tarfile.open(BASE/'input-fixtures.tar') as tar:
    for item in tar.getmembers():
        if item.isfile() and not pathlib.Path(item.name).name.startswith('._'):
            name='/'.join(pathlib.Path(item.name).parts[1:])
            initial[name]=tar.extractfile(item).read().decode()
final={str(p.relative_to(FIXTURE)):p.read_text() for p in FIXTURE.rglob('*') if p.is_file()}
cases=[dict(id=p['scenario_id'],prompt=p['prompt']) for p in json.loads((BASE.parent/'test-prompts.json').read_text())['prompts']]
results=[]
for case in cases:
    cid=case['id']
    rows=[json.loads(x) for x in (BASE/(cid+'-trace.jsonl')).read_text().splitlines()]
    old={k:v for k,v in initial.items() if k.startswith(cid+'/')}
    new={k:v for k,v in final.items() if k.startswith(cid+'/')}
    changed=[k for k in sorted(set(old)|set(new)) if old.get(k)!=new.get(k)]
    reads=[r for r in rows if r['action']=='read']
    skill_reads=[r for r in reads if str(PACKAGE/'skill') in r['arguments'][0]]
    out=BASE/'outputs'/cid
    out.mkdir(parents=True,exist_ok=True)
    (out/'answer.md').write_text(rows[-1]['answer']+'\n')
    data_ops=[r for r in rows if r['action'] not in ['answer'] and not (r['action']=='read' and str(PACKAGE/'skill') in r['arguments'][0])]
    (out/'tool_calls.json').write_text(json.dumps({'calls':[{'tool':r['tool_name']} for r in data_ops]},indent=2)+'\n')
    (out/'instruction_reads.json').write_text(json.dumps(skill_reads,ensure_ascii=False,indent=2)+'\n')
    (out/'data_operations.json').write_text(json.dumps(data_ops,ensure_ascii=False,indent=2)+'\n')
    results.append(dict(id=cid,prompt=case['prompt'],answer=rows[-1]['answer'],
        read_events=[dict(path=r['arguments'][0],bytes=r['bytes'],words=r['words']) for r in reads],
        instruction_read_bytes=sum(r['bytes'] for r in skill_reads),instruction_read_words=sum(r['words'] for r in skill_reads),
        all_read_bytes=sum(r['bytes'] for r in reads),all_read_words=sum(r['words'] for r in reads),
        changed_paths=changed,trace_events=len(rows)))
    if cid in ['recall-bounded','recall-missing','recall-corrupt','record-personal','retire-unapproved','legacy']:
        assert not changed, (cid,changed)
    if cid=='record-equivalent':
        key=cid+'/docs/loom/memory/export-newline.md'
        assert new[key]==old[key].replace('  - resource: fixture:old-b\n','  - resource: fixture:old-b\n  - resource: evidence.md\n')
    if cid=='reconcile-narrow':
        key=cid+'/docs/loom/memory/export-newline.md'
        assert all(x in new[key] for x in ['fixture:old-a','fixture:old-b','evidence.md','## Limits'])
        assert len([k for k in new if k.endswith('.md') and '/memory/' in k and not k.endswith(('/README.md','/index.md'))])==1
    if cid=='retire-approved':
        assert cid+'/docs/loom/memory/export-newline.md' not in new
    if cid=='record-personal':
        assert len(rows)==2 and rows[0]['action']=='read'
result=dict(status='observed-not-independent-verdict',actor='one shared context; not fresh per case',
    baseline_commit=manifest['resolved_commit'],manifest_verified=True,package_files=account,
    package_bytes=sum(x['bytes'] for x in account),package_words=sum(x['words'] for x in account),
    operation_cases=results,
    accounting='File bytes and whitespace-delimited words, not tokens. read events are actual helper reads; validators internally reading files are execution I/O, not model-visible prose reads. Setup and common preflight reads excluded from per-operation rows. outputs/<case>/tool_calls.json is the actual exec_command/apply_patch sequence at the DATA-operation boundary: excludes instruction file reads and answer-artifact writes, includes data reads, discovery, validation and mutation. Full unnormalized records remain in <case>-trace.jsonl; instruction_reads.json records excluded instruction reads.',
    limits=['Shared actor had already read SKILL.md, operations.md and okf-profile.md during preflight; per-case reads are repeated real reads, not independent cold-context reads.',
        'Some repeated large tool outputs were display-truncated; complete raw reads are in JSONL, but file-read bytes are not proof every byte entered model context.',
        'Equivalent prompt says same rule, while evidence.md also contains a narrowing boundary; recorded as a confounded case, not clean equivalence evidence.',
        'No installed-host triggering, universal equivalence, billing token, latency or real store claim. Git archival not exercised. Empty-match existing-index case not separately exercised.',
        'Candidate actor must receive fixture-input.py, input-snapshots.json and test-prompts.json only; never baseline answers, traces, summary or output snapshots.'])
for filename,value in [('summary.json',result),('input-snapshots.json',initial),('output-snapshots.json',final)]:
    (BASE/filename).write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(dict(cases=len(results),package_files=len(account),package_bytes=result['package_bytes'],package_words=result['package_words'],checks='PASS',per_case=[dict(id=x['id'],instruction_words=x['instruction_read_words'],all_words=x['all_read_words']) for x in results]),ensure_ascii=False,indent=2))
