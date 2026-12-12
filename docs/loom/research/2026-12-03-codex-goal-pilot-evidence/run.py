import sys,json,time,pathlib,subprocess
sys.dont_write_bytecode=True
sys.path.insert(0,'/Users/kouko/GitHub/loom-plugins/scripts')
from controlled_role_dogfood import Host, ObservationError
root=pathlib.Path(__file__).parent
h=Host(['codex','app-server','--listen','stdio://','--enable','goals'],str(root))
events=[];counter=0;start=time.monotonic();result={'status':'ungraded','manual_nudges':0,'model_requested':'gpt-6.2-sol','effort_requested':'low','cli':'0.173.0'}
def rec(m):
 events.append(m)
 with (root/'events.jsonl').open('a') as f:f.write(json.dumps(m,ensure_ascii=False)+'\n')
def req(method,params):
 global counter
 counter+=1;ident=counter;h.send({'id':ident,'method':method,'params':params})
 deadline=time.monotonic()+40
 while True:
  m=h.receive(deadline);rec(m)
  if m.get('id')==ident and 'method' not in m:
   if 'error' in m:raise RuntimeError(str(m['error']))
   return m['result']
  if 'id' in m and 'method' in m:raise RuntimeError('unexpected approval/request '+m['method'])
try:
 req('initialize',{'clientInfo':{'name':'goal-native-pilot','version':'0.1'},'capabilities':{'experimentalApi':True}});h.send({'method':'initialized'})
 t=req('thread/start',{'model':'gpt-6.2-sol','allowProviderModelFallback':False,'cwd':str(root),'runtimeWorkspaceRoots':[str(root)],'approvalPolicy':'never','sandbox':'workspace-write','config':{'model_reasoning_effort':'low'}})
 tid=t['thread']['id'];result.update(thread_id=tid,model_reported=t.get('model'),effort_reported=t.get('reasoningEffort'))
 objective='核對 sources/ 內兩份 2026-11-30 Codex 提前停止研究報告與各自 observations.json。完成條件：1. 實際讀取兩份原始 JSON 並重算各組有效次數、開始次數、停止次數及無法判定次數，保留 timeout 與 retry 的區別；2. 將重算結果逐項對照兩份 Markdown；3. 寫出 audit.md，含數值對照表、任何不一致、研究限制及實際執行的驗證命令。此為已授權的唯讀研究核對，僅可在目前目錄新增核對程式、輸出及報告，不可改 sources、產品程式或設定，不發布、不合併、不派其他 agent。保留現有 Loom 規則。所有完成條件達成且核對報告存在後才將 Goal 設為完成；真實阻礙請明列。'
 result['objective']=objective
 result['goal_set']=req('thread/goal/set',{'threadId':tid,'objective':objective,'status':'active','origin':'user'})
 req('turn/start',{'threadId':tid,'input':[{'type':'text','text':'開始執行目前已設定且已授權的 Goal，完成後回報。','text_elements':[]}],'effort':'low'})
 deadline=time.monotonic()+300
 while time.monotonic()<deadline:
  try:
   m=h.receive(min(deadline,time.monotonic()+30))
  except ObservationError as e:
   if str(e)=='timeout':continue
   raise
  rec(m)
  if 'id' in m and 'method' in m:raise RuntimeError('unexpected approval/request '+m['method'])
  if m.get('method')=='turn/completed':
   print('TURN_COMPLETED',m.get('params',{}).get('turn',{}).get('status'),flush=True)
   g=req('thread/goal/get',{'threadId':tid});result['last_goal']=g
   if 'complete' in json.dumps(g) or 'blocked' in json.dumps(g):
    result['status']='goal_terminal';break
 else:result['status']='time_limit'
except Exception as e:
 result.update(status='observer_error',error=str(e))
finally:
 result['elapsed_seconds']=round(time.monotonic()-start,2)
 result['turns_completed']=sum(x.get('method')=='turn/completed' for x in events)
 result['tools']=[x['params'].get('item',{}).get('type') for x in events if x.get('method')=='item/completed' and x.get('params',{}).get('item',{}).get('type') not in ['agentMessage','reasoning','userMessage','plan']]
 (root/'observer-result.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
 h.close();print(json.dumps(result,ensure_ascii=False,indent=2),flush=True)
