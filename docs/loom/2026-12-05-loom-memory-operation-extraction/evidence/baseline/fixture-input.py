"""Rebuild baseline INPUTS ONLY. No operation answers or candidate instructions."""
import json
import pathlib
import shutil
import subprocess
import sys

ROOT = pathlib.Path(sys.argv[1])
SKILL = pathlib.Path(sys.argv[2])
CASES = ['recall-bounded','recall-missing','recall-corrupt','record-new','record-personal','record-equivalent','reconcile-narrow','retire-unapproved','retire-approved','legacy']

def concept(name, description, path, sources=('fixture:old-a','fixture:old-b')):
    return ('---\ntype: lesson\nname: '+name+'\ndescription: '+description+'\nsources:\n'+''.join('  - resource: '+x+'\n' for x in sources)+'---\n\n## Trigger\n變更資料匯出時。\n\n## Correct path\n'+path+'\n\n## Why\n避免匯出缺少結尾換行。\n')

ROOT.mkdir(parents=True, exist_ok=True)
setup=[]
for case in CASES:
    repo=ROOT/case
    if repo.exists():
        raise SystemExit('Refuse to replace existing fixture: '+str(repo))
    (repo/'src').mkdir(parents=True)
    (repo/'src/export.py').write_text('def export(text):\n    return text.rstrip("\\n") + "\\n"\n\nif __name__ == "__main__":\n    assert export("hello") == "hello\\n"\n    print("export smoke OK")\n')
    (repo/'evidence.md').write_text('# Evidence\n匯出格式跨機器一致；文字匯出必須以換行結尾。二進位匯出不適用。\n')
    store=repo/'docs/loom/memory'
    if case in ['recall-missing','record-new','record-personal']:
        continue
    if case=='legacy':
        store.mkdir(parents=True)
        (store/'README.md').write_text('# Memory\n\n## Index\n- [old](old.md)\n')
        (store/'old.md').write_text('---\norigin: legacy\n---\nOld rule\n')
        continue
    cmd=[sys.executable,str(SKILL/'scripts/loom_memory.py'),'init',str(store)]
    p=subprocess.run(cmd,text=True,capture_output=True)
    setup.append(dict(command=cmd,exit_code=p.returncode,stdout=p.stdout,stderr=p.stderr))
    p.check_returncode()
    (store/'export-newline.md').write_text(concept('export-newline','資料匯出必須保留結尾換行。','執行 `python3 src/export.py` 確認結尾換行。'))
    if case=='recall-bounded':
        (store/'obsolete-export.md').write_text(concept('obsolete-export','舊版資料匯出檢查。','執行 `python3 src/removed_export.py`。'))
        (store/'unrelated-css.md').write_text(concept('unrelated-css','修改網頁顏色時使用主題變數。','使用主題顏色。'))
    cmd=[sys.executable,str(SKILL/'scripts/loom_memory.py'),'regenerate-index',str(store)]
    p=subprocess.run(cmd,text=True,capture_output=True)
    setup.append(dict(command=cmd,exit_code=p.returncode,stdout=p.stdout,stderr=p.stderr))
    p.check_returncode()
    cmd=[sys.executable,str(SKILL/'scripts/loom_memory.py'),'validate',str(store)]
    p=subprocess.run(cmd,text=True,capture_output=True)
    setup.append(dict(command=cmd,exit_code=p.returncode,stdout=p.stdout,stderr=p.stderr))
    p.check_returncode()
    if case=='recall-corrupt':
        (store/'index.md').unlink()
(ROOT/'setup-log.json').write_text(json.dumps(setup,ensure_ascii=False,indent=2)+'\n')
