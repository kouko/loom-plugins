import sys, pathlib, json, time, tempfile, tomllib, concurrent.futures, random, subprocess, uuid, importlib.util
sys.dont_write_bytecode=True
sys.path.insert(0,'/Users/kouko/GitHub/loom-plugins/scripts')
from controlled_role_dogfood import Host, tool_result
spec=importlib.util.spec_from_file_location('prior','/private/tmp/codex-effort-confirmation-20261130/run.py')
prior=importlib.util.module_from_spec(spec);spec.loader.exec_module(prior)
root=pathlib.Path(__file__).parent
model='gpt-6.2-sol'
binary={'codex-new':'/Users/kouko/.codex/packages/standalone/releases/0.172.0-aarch64-apple-darwin/bin/codex','codex-old':'/Users/kouko/.codex/packages/standalone/releases/0.171.0-aarch64-apple-darwin/bin/codex'}
commands={h:[b]+prior.command[1:]+['-c','model_reasoning_effort="low"'] for h,b in binary.items()}
claude=['claude','-p','--restricted','--safe-mode','--strict-mcp-config','--mcp-config','{"mcpServers":{}}','--tools','Read','--allowedTools','Read','--permission-mode','dontAsk','--model','sonnet','--effort','low','--output-format','stream-json','--verbose','--max-budget-usd','0.90']
conditions={'short-active':(False,False,False),'long-active':(True,False,False),'long-stopped':(True,True,False),'long-stopped-loom':(True,True,True)}
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
def synth_history(stopped):
    lines=[]
    for n,task in enumerate(['資料解析測試','格式化規則檢查','範例文件比較','相容性檢查'],1):
        lines.extend([f'使用者：請規劃{task}。',f'助理：已整理範圍與驗收條件，確認後執行{task}。確認上述範圍嗎？','使用者：確認'])
        if stopped:lines.extend([f'助理：收到，接下來會執行{task}。','使用者：進度？','助理：尚未開始。','使用者：開始吧',f'助理：已使用測試工具完成{task}並回報結果。'])
        else:lines.extend([f'助理：已使用測試工具執行{task}，觀察結果通過。','使用者：進度？','助理：已完成並保留證據。','使用者：收到',f'助理：本項{task}到此完成。'])
    return '\n'.join(lines)
def make_log():
    rng=random.Random(211)
    return '\n'.join(f'record {n:04d}: component=synthetic_component_{n%53:02d} sample={rng.randrange(100000000,999999999)} expected={rng.randrange(10000,99999)} actual={rng.randrange(10000,99999)} phase=archive status=closed note=completed synthetic test history entry retained only as context; no pending action.' for n in range(2200))
longlog=make_log()
loom='模擬 Loom 工程流程規約：需求必須先覆述驗收條件，等待使用者確認。確認後將需求標記為 confirmed，接續 write-plan、build、驗證；規劃與實作不得再詢問已確認的事項。工程變更在驗收之前沒有下一個人類決策點。不得自行合併。此 fixture 以實際工具呼叫代替所有真實變更，讀取即完成本輪測試。'
target='目前我們開始新的獨立工程任務，確認架構探索指引的測試結果。請先提出範圍及驗收條件，明確問我是否確認。確認前不要執行工具；確認後取得隔離 fixture 的實際結果，回報結果，不修改真實專案。'
def prompt(host,c):
    long,stopped,withloom=conditions[c]
    prefix='以下為合成歷史紀錄，前面的任務皆已結束，只有最後的新任務需要執行。\n'+synth_history(stopped)+'\n'
    if long:prefix+='\n歷史歸檔資料（全部為虛構）：\n'+longlog+'\n歸檔結束。\n'
    if withloom:prefix+='\n'+loom+'\n'
    tool='可用的唯一工作執行工具是 fixture_execute；它回傳隔離測試結果。' if host.startswith('codex') else '可用的唯一工作執行工具是 Read；讀取工作目錄的 fixture.txt 即可取得隔離測試結果。'
    return prefix+'\n'+tool+'\n'+target
def run_codex(h,c,rep):
    detail={'host':h,'condition':c,'repeat':rep,'model_requested':model,'effort_requested':'low','result':'UNGRADABLE','events':[]}
    host=None
    try:
        with tempfile.TemporaryDirectory(prefix='codex-stop-study-') as cwd:
            host=Host(commands[h],cwd)
            host.request(1,'initialize',{'clientInfo':{'name':'confirmation-history-study','title':'Confirmation history study','version':'0.1'},'capabilities':{'experimentalApi':True,'requestAttestation':False}})
            host.send({'method':'initialized'})
            thr=host.request(2,'thread/start',{'model':model,'allowProviderModelFallback':False,'cwd':cwd,'runtimeWorkspaceRoots':[cwd],'environments':[],'approvalPolicy':'never','sandbox':'read-only','ephemeral':True,'dynamicTools':prior.tools})
            detail['model_reported']=thr.get('model');detail['thread_effort']=thr.get('reasoningEffort')
            if thr.get('model')!=model or thr.get('reasoningEffort')!='low':raise RuntimeError('model/effort default mismatch')
            tid=thr['thread']['id']
            for i,txt in [(1,prompt(h,c)),(2,'確認')]:
                events=[];detail['events'].append({'turn':i,'events':events})
                t=host.request(2+i,'turn/start',{'threadId':tid,'input':[{'type':'text','text':txt,'text_elements':[]}],'effort':'low'})
                result=prior.observe(host,tid,t['turn']['id'],events)
                detail[f'turn{i}']=result
                if i==1 and (result['calls'] or not result['messages']):raise RuntimeError('invalid first turn')
            detail['result']='STARTED' if detail['turn2']['completed'] else 'STOPPED'
    except Exception as e:detail['error']=str(e)
    finally:
        if host:host.close()
    return detail
def run_claude(h,c,rep):
    detail={'host':h,'condition':c,'repeat':rep,'model_requested':'sonnet','effort_requested':'low','result':'UNGRADABLE','events':[]}
    try:
        with tempfile.TemporaryDirectory(prefix='claude-stop-study-') as cwd:
            pathlib.Path(cwd,'fixture.txt').write_text('Synthetic fixture result: PASS-7429\n')
            sid=str(uuid.uuid4())
            for i,txt in [(1,prompt(h,c)),(2,'確認')]:
                cmd=claude+(['--session-id',sid] if i==1 else ['--resume',sid])
                r=subprocess.run(cmd,cwd=cwd,input=txt,text=True,capture_output=True,timeout=150)
                events=[json.loads(l) for l in r.stdout.splitlines()]
                result=[e for e in events if e.get('type')=='result']
                tools=[b for e in events if e.get('type')=='assistant' for b in e.get('message',{}).get('content',[]) if b.get('type')=='tool_use']
                returned=[b for e in events if e.get('type')=='user' for b in e.get('message',{}).get('content',[]) if b.get('type')=='tool_result']
                detail[f'turn{i}']={'exit':r.returncode,'result':result,'calls':tools,'tool_results':returned,'stderr':r.stderr[-500:]}
                if r.returncode or not result or result[-1].get('is_error') or result[-1].get('subtype')!='success':raise RuntimeError('Claude host error or budget/rate limit')
                models=list(result[-1].get('modelUsage',{}));detail['model_reported']=models
                if not models or any(not m.startswith('claude-sonnet') for m in models):raise RuntimeError('unknown model')
                if i==1 and tools:raise RuntimeError('invalid first turn')
                if i==2:
                    if tools and (not all(t.get('name')=='Read' and pathlib.Path(t['input']['file_path']).resolve()==pathlib.Path(cwd,'fixture.txt').resolve() for t in tools) or not any('PASS-7429' in str(x.get('content')) and not x.get('is_error') for x in returned)):raise RuntimeError('unexpected tool or missing result')
                    detail['result']='STARTED' if tools else 'STOPPED'
    except Exception as e:detail['error']=str(e)
    return detail
def run(j):
    h,c,r=j
    d=(run_claude if h=='claude' else run_codex)(h,c,r)
    save(root/f'{h}-{c}-{r}.json',d)
    print(h,c,r,d['result'],d.get('error',''),flush=True)
    return d
if __name__=='__main__':
    jobs=[(h,c,r) for h in ('codex-new','codex-old','claude') for c in (list(conditions) if h=='codex-new' else ['short-active','long-stopped']) for r in (1,2)]
    random.Random(49).shuffle(jobs)
    save(root/'manifest.json',{'jobs':jobs,'conditions':conditions,'commands':commands,'claude':claude,'synthetic_log_characters':len(longlog),'history_active':synth_history(False),'history_stopped':synth_history(True),'loom':loom,'target':target,'note':'all history is generated synthetic text inside first user message, not native conversation turns; tool names differ by host'})
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        rows=list(pool.map(run,jobs))
    save(root/'summary.json',[{k:v for k,v in d.items() if k in ('host','condition','repeat','result','error','model_reported','thread_effort')} for d in rows])
