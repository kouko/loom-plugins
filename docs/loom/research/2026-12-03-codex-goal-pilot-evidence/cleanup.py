import sys,json,pathlib
sys.dont_write_bytecode=True
sys.path.insert(0,'/Users/kouko/GitHub/loom-plugins/scripts')
from controlled_role_dogfood import Host
p=pathlib.Path(__file__).parent
h=Host(['codex','app-server','--listen','stdio://','--enable','goals'],str(p))
try:
 h.request(1,'initialize',{'clientInfo':{'name':'goal-pilot-cleanup','version':'0.1'},'capabilities':{'experimentalApi':True}});h.send({'method':'initialized'})
 r=h.request(2,'thread/goal/clear',{'threadId':'01a23aa8-b233-76f1-9a9e-bdf56dac1c60'})
 (p/'cleanup-result.json').write_text(json.dumps(r,indent=2)+'\n');print(r)
finally:h.close()
