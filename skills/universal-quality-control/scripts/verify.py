"""Read-only verification records. Never runs project-supplied commands."""
import argparse, hashlib, json, re, sys
from pathlib import Path
def need(ok,msg):
    if not ok: raise ValueError(msg)
def text(v):
    return isinstance(v,str) and v.strip().casefold() not in ('','todo','tbd','?','pending','...')
def required(obj,*keys):
    for k in keys: need(text(obj.get(k)), 'missing '+k)
def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for chunk in iter(lambda:f.read(1048576),b''):h.update(chunk)
    return h.hexdigest()
def local(root,s):
    need(text(s) and not Path(s).is_absolute(),'relative path required')
    p=(root/s).resolve(strict=True)
    need(root in p.parents,'outside project: '+s)
    return p
def features(root):
    rows={}
    active=False
    for line in local(root,'FEATURE_MAP.md').read_text(encoding='utf-8').splitlines():
        cells=[x.strip() for x in line.strip().strip('|').split('|')]
        if cells==['Feature','Purpose','Navigation','Source','Dependencies','Verification']:
            active=True
            continue
        if not line.strip().startswith('|'):active=False
        if not active or all(re.fullmatch(':?-{3,}:?',x) for x in cells):continue
        need(len(cells)==6 and all(map(text,cells)),'incomplete feature: '+cells[0])
        need(cells[0].casefold() not in rows,'duplicate feature: '+cells[0])
        if cells[3]!='.':local(root,cells[3])
        rows[cells[0].casefold()]=cells
    need(rows,'missing feature table')
    return rows
def check(root,plan,stage,record):
    rows=features(root)
    if stage=='map':return str(len(rows))+' mapped features'
    required(plan,'lead','risk','architecture','audit')
    need(plan['risk'] in ['routine','major','critical'],'unknown risk')
    need(type(plan.get('delegated')) is bool,'declare delegated true or false')
    tasks=plan['tasks']
    need(isinstance(tasks,list) and tasks,'no tasks')
    owners=set()
    paths={}
    for task in tasks:
        required(task,'owner','feature','criterion','workflow')
        owner=task['owner'].strip().casefold()
        owners.add(owner)
        need(task['feature'].strip().casefold() in rows,'unmapped feature')
        need(isinstance(task['files'],list) and task['files'],'missing scope')
        for item in task['files']:
            need(text(item) and not Path(item).is_absolute(),'bad path')
            p=(root/item).resolve()
            need(root in p.parents and not p.is_dir(),'use scoped files')
            need(paths.setdefault(p,owner)==owner,'overlapping writers')
    if stage=='plan':return 'plan structure valid'
    for p in paths:need(p.is_file(),'missing output '+str(p))
    paths[root/'FEATURE_MAP.md']='lead'
    dig=hashlib.sha256(json.dumps([plan['lead'],plan['risk'],plan['architecture'],plan['delegated'],tasks,sorted((str(p.relative_to(root)),sha(p)) for p in paths)],sort_keys=True).encode()).hexdigest()
    if stage=='stamp':return dig
    need(plan.get('stamp')==dig,'stale or absent build stamp')
    def evidence(row,field):
        p=local(root,row[field])
        need(p.is_file() and p.stat().st_size and p not in paths and p!=record.resolve(),'missing or invalid evidence')
        return p
    results=plan['results']
    need(isinstance(results,list) and len(results)==len(tasks),'incomplete results')
    for i,res in enumerate(results):
        required(res,'actual','evidence')
        need(res['status']=='pass' and res['criterion']==tasks[i]['criterion'],'failed or mismatched criterion')
        evidence(res,'evidence')
    required(plan,'regression','integrated','lead_verdict')
    need(plan['lead_verdict']=='pass','lead has not passed integrated test')
    integrated=evidence(plan,'integrated')
    if owners!={plan['lead'].strip().casefold()} or plan['risk']!='routine' or plan['delegated'] or 'reviewer' in plan:
        required(plan,'reviewer','review')
        need(plan['reviewer'].strip().casefold() not in owners,'reviewer implemented changes')
        need(plan.get('review_result')=='pass' and evidence(plan,'review')!=integrated,'missing independent review')
    if plan['risk']!='routine':return 'HUMAN SIGN-OFF REQUIRED'
    return 'record checks passed'
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('stage',choices=['map','plan','stamp','check'])
    p.add_argument('root',type=Path)
    p.add_argument('record',type=Path,nargs='?')
    a=p.parse_args()
    try:
        result=check(a.root.resolve(strict=True),json.loads(a.record.read_text(encoding='utf-8')) if a.record else {},a.stage,a.record)
    except (ValueError,KeyError,OSError,TypeError,AttributeError) as e:
        sys.exit('BLOCKED: '+str(e))
    print(result)
    if result=='HUMAN SIGN-OFF REQUIRED':sys.exit(2)
