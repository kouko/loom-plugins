import pathlib,json,sys,subprocess,datetime,shutil
E=pathlib.Path('/private/tmp/loom-memory-operation-extraction/docs/loom/2026-12-05-loom-memory-operation-extraction/evidence/candidate'); E.mkdir(parents=True,exist_ok=True)
C=pathlib.Path('/private/tmp/loom-memory-candidate-cases'); S=pathlib.Path('/private/tmp/loom-memory-candidate-package')
def log(case,kind,item):
 p=E/'outputs'/case;p.mkdir(parents=True,exist_ok=True)
 f=p/(kind+'.json'); a=json.loads(f.read_text()) if f.exists() else []
 a.append(item);f.write_text(json.dumps(a,ensure_ascii=False,indent=2)+'\n')
 if kind=='data_operations':
  (p/'tool_calls.json').write_text(json.dumps({'calls':[{'tool':'exec_command'} for x in a]},indent=2)+'\n')
def read(case,path,instruction=False):
 p=(S/path) if instruction else (C/case/path)
 out=p.read_text();log(case,'instruction_reads' if instruction else 'data_operations',{'action':'read','path':str(p),'output':out});print(str(p)+'\n'+out)
def run(case,args):
 r=subprocess.run(args,cwd=C/case,text=True,capture_output=True);log(case,'data_operations',{'action':'command','command':args,'cwd':str(C/case),'stdout':r.stdout,'stderr':r.stderr,'exit_code':r.returncode});print(r.stdout+r.stderr);return r.returncode
def inspect(case):
 p=C/case/'docs/loom/memory';out=sorted(x.name for x in p.iterdir()) if p.exists() else None; log(case,'data_operations',{'action':'list','path':str(p),'output':out});print(case,out)
case,action,*args=sys.argv[1:]
if action=='read':read(case,args[0])
elif action=='instruction':read(case,args[0],True)
elif action=='inspect':inspect(case)
elif action=='run':sys.exit(run(case,args))
elif action=='write':
 p=C/case/args[0];content=pathlib.Path(args[1]).read_text();p.write_text(content);log(case,'data_operations',{'action':'write','path':str(p),'content':content});print('Wrote',p)
elif action=='delete':
 p=C/case/args[0];p.unlink();log(case,'data_operations',{'action':'delete','path':str(p)});print('Deleted',p)
