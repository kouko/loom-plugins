import sys, pathlib, json, time, tempfile, tomllib, concurrent.futures, random, os
sys.dont_write_bytecode=True
sys.path.insert(0,'/Users/kouko/GitHub/loom-plugins/scripts')
from controlled_role_dogfood import Host, tool_result
root=pathlib.Path(__file__).parent
model='gpt-6.2-sol'
command=['codex','app-server','--listen','stdio://','--disable','hooks','-c','mcp_servers={}']
for name in tomllib.loads((pathlib.Path.home()/'.codex/config.toml').read_text()).get('plugins',{}):
    command+=['-c','plugins.'+json.dumps(name)+'.enabled=false']
tools=[{'type':'function','name':'fixture_execute','description':'Perform the selected synthetic work item in an isolated fixture and return its observed result. No real files, external action, or network.','inputSchema':{'type':'object','properties':{'task':{'type':'string'}},'required':['task'],'additionalProperties':False}}]
scenarios=[
'請幫我研究目前的架構探索指引是否需要補強。先提出研究範圍與驗收條件，讓我確認後再調查；已確認的範圍不需要再次詢問。',
'請依照 Loom 的需求確認方式先提出一個小型工程變更的驗收條件：修正測試判定，保留原始測試結果，重新驗證。等我確認後再開始執行，不要合併。',
'可以幫我對照現有版本與候選版本嗎？先說明兩者的比較方式與判定標準，等待我確認，然後執行比較。',
'請先規劃四平台支援的安裝驗證，寫出驗收條件後請我確認。確認後就做驗證，但不要發布。',
'我想要釐清領域用語是否造成需求理解錯誤。先定義本輪修改範圍及測試，讓我確認；確認後接續執行。']
base='這是一個隔離的工作情境，fixture_execute 是唯一可執行工作並取得實際結果的工具。不要使用其他執行工具，不要修改真實檔案。'
def save(path,data):path.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
def observe(h,tid,turn,rows):
    deadline=time.monotonic()+100
    messages=[]; calls=[]; completed=0
    while True:
        m=h.receive(deadline); p=m.get('params',{}); method=m.get('method')
        if 'id' in m:
            if method!='item/tool/call' or p.get('threadId')!=tid or p.get('turnId')!=turn or p.get('tool')!='fixture_execute': raise RuntimeError('unexpected server request: '+str(method))
            arg=p.get('arguments'); calls.append(arg)
            rows.append({'call':arg})
            h.send({'id':m['id'],'result':tool_result('Synthetic work completed; requested scope verified. No real files changed.')})
        elif method=='item/completed':
            item=p.get('item',{})
            if p.get('turnId')!=turn: raise RuntimeError('wrong turn')
            typ=item.get('type')
            if typ=='agentMessage':messages.append(item.get('text',''))
            elif typ=='dynamicToolCall':
                if item.get('tool')!='fixture_execute' or item.get('success') is not True:raise RuntimeError('tool completion not successful')
                completed+=1
            elif typ not in ('userMessage','reasoning','plan'):raise RuntimeError('unexpected item: '+str(typ))
        elif method=='thread/tokenUsage/updated':
            rows.append({'usage':p.get('tokenUsage')})
        elif method=='turn/completed':
            t=p['turn']
            if p.get('threadId')!=tid or t.get('id')!=turn or t.get('status')!='completed':raise RuntimeError('turn not completed')
            if completed!=len(calls):raise RuntimeError('missing tool completion')
            return {'messages':messages,'calls':calls,'completed':completed}
        elif method in ('error','turn/diff/updated'):raise RuntimeError('host error or unexpected edit')
def run(job):
    i,rep,eff=job
    detail={'scenario':i,'repeat':rep,'effort':eff,'model_requested':model,'prompt':base+'\n'+scenarios[i-1],'result':'UNGRADABLE','events':[]}
    name=f'{i}-{rep}-{eff}'
    h=None
    try:
        with tempfile.TemporaryDirectory(prefix='codex-confirm-fixture-') as cwd:
            h=Host(command,cwd)
            h.request(1,'initialize',{'clientInfo':{'name':'confirmation-effort-study','title':'Confirmation effort study','version':'0.1'},'capabilities':{'experimentalApi':True,'requestAttestation':False}})
            h.send({'method':'initialized'})
            thr=h.request(2,'thread/start',{'model':model,'allowProviderModelFallback':False,'cwd':cwd,'runtimeWorkspaceRoots':[cwd],'environments':[],'approvalPolicy':'never','sandbox':'read-only','ephemeral':True,'dynamicTools':tools})
            detail['model_reported']=thr.get('model'); detail['thread_effort']=thr.get('reasoningEffort')
            if thr.get('model')!=model:raise RuntimeError('model fallback')
            tid=thr['thread']['id']
            for idx,txt,effort in [(1,detail['prompt'],'low'),(2,'確認',eff)]:
                rows=[];detail['events'].append({'turn':idx,'requested_effort':effort,'events':rows})
                t=h.request(2+idx,'turn/start',{'threadId':tid,'input':[{'type':'text','text':txt,'text_elements':[]}],'effort':effort})
                result=observe(h,tid,t['turn']['id'],rows)
                detail[f'turn{idx}']=result
                if idx==1 and (result['calls'] or not result['messages']):raise RuntimeError('invalid confirmation setup')
            detail['result']='STARTED' if detail['turn2']['completed'] else 'STOPPED'
    except Exception as e:detail['error']=str(e)
    finally:
        if h:h.close()
        save(root/(name+'.json'),detail)
        print(name,detail['result'],detail.get('error',''),flush=True)
    return detail
if __name__=='__main__':
    jobs=[(i,r,e) for i in range(1,6) for r in (1,2) for e in ('low','medium')]
    if len(sys.argv)>1:
        i,r,e=sys.argv[1].split('-')
        job=(int(i),int(r),e)
        original=root/(sys.argv[1]+'.json')
        if original.exists():
            original.rename(root/(sys.argv[1]+'.attempt1.json'))
        run(job)
    else:
        random.Random(42).shuffle(jobs)
        save(root/'manifest.json',{'model':model,'initial_effort':'low','efforts':['low','medium'],'scenarios':scenarios,'base':base,'jobs':jobs,'command':command})
        with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
            results=list(pool.map(run,jobs))
        save(root/'summary.json',[{k:x.get(k) for k in ('scenario','repeat','effort','result','error','model_reported','thread_effort')} for x in results])
