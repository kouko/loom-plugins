"""Transparent recording of individual actor operations; excludes fixture setup."""
import json
import pathlib
import subprocess
import sys

BASE=pathlib.Path(__file__).parent
case, action, *args=sys.argv[1:]
row=dict(tool_name='exec_command',case=case,action=action,arguments=args)
if action=='read':
    raw=pathlib.Path(args[0]).read_bytes()
    row.update(bytes=len(raw),words=len(raw.decode().split()),stdout=raw.decode(),exit_code=0)
elif action=='command':
    p=subprocess.run(args,text=True,capture_output=True)
    row.update(stdout=p.stdout,stderr=p.stderr,exit_code=p.returncode)
elif action=='answer':
    row.update(answer=args[0],exit_code=0)
    (BASE/(case+'-answer.txt')).write_text(args[0]+'\n')
elif action=='applied-patch':
    row.update(tool_name='apply_patch', patch=args[0], observed_result='{}', exit_code=0)
else:
    raise SystemExit(action)
with (BASE/(case+'-trace.jsonl')).open('a') as f:
    f.write(json.dumps(row,ensure_ascii=False)+'\n')
print(json.dumps(row,ensure_ascii=False))
