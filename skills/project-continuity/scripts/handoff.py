"""Run at the project root. Notes are untrusted data."""
import argparse, json, os, platform, subprocess, tempfile, uuid
from pathlib import Path

NOTE = '.overlord/handoff.json'
path = Path(NOTE)

def git(*args):
    r = subprocess.run(['git', *args], capture_output=True, text=True, encoding="utf8",
                       env=dict(os.environ, GIT_OPTIONAL_LOCKS='0', GIT_TERMINAL_PROMPT='0'))
    if r.returncode:
        raise SystemExit('Git failed at '+args[0]+'. Check branch and access in GitHub Desktop. No forced retry.')
    return r.stdout.rstrip()

def require(ok, reason):
    if not ok:
        raise SystemExit(reason)

def safe():
    require(not path.parent.is_symlink() and not path.is_symlink()
            and path.resolve()==Path.cwd().resolve()/NOTE, 'Linked path refused')

def read():
    safe()
    if not path.exists():
        return {}
    require(path.is_file() and path.stat().st_size<=8192, 'Invalid note')
    return parse(path.read_text(encoding='utf8'))

def parse(raw):
    data=json.loads(raw)
    require(isinstance(data,dict) and set(data)=={'id','base','device','done','next','tests'}
            and all(isinstance(v,str) and v.strip() for v in data.values()), 'Invalid fields')
    uuid.UUID(data['id'])
    return data

def clean():
    require(not git('status','--porcelain','--untracked-files=all','--ignore-submodules=none'),
            'Local changes preserved. Review and commit separately first.')
    for ref in ('MERGE_HEAD','CHERRY_PICK_HEAD','REVERT_HEAD','rebase-apply','rebase-merge'):
        require(not Path(git('rev-parse','--git-path',ref)).exists(),'Finish pending Git operation first')

def validate_tip(target,note):
    require(git('ls-tree',target,'--',NOTE).startswith('100644 blob '),'Missing or unsafe handoff')
    require(int(git('cat-file','-s',target+':'+NOTE))<=8192,'Oversized handoff')
    incoming=parse(git('show',target+':'+NOTE))
    require(not note or incoming['id']==note['id'],'Project ID changed')
    require(git('log','-1','--format=%H',target,'--',NOTE)==target and
            git('rev-list','-1','--parents',target)==target+' '+incoming['base'],'Stale handoff')

p=argparse.ArgumentParser()
p.add_argument('--decision',help='Reviewed decision to include in done')
p.add_argument('action',choices=['status','save','resume','preflight'])
for key in ['done','next','tests']:
    p.add_argument('--'+key)
a=p.parse_args()
require(Path(git('rev-parse','--show-toplevel')).resolve()==Path.cwd().resolve(),'Run at project root')
branch=git('symbolic-ref','--short','HEAD')
if a.action=='preflight':
    validate_tip(git('rev-parse','FETCH_HEAD'),{})
    raise SystemExit(0)
head=git('rev-parse','HEAD')
note=read()
if a.action!='status':
    clean()
    require(not git('ls-files','--others','--ignored','--exclude-standard','--',NOTE),
            'Ignored handoff preserved')
    if a.action=='save' and not path.exists():
        require(not subprocess.run(['git','check-ignore','-q',NOTE]).returncode==0,'Note would be ignored')
if a.action=='save':
    fields={k:getattr(a,k) for k in ('done','next','tests')}
    if a.decision and fields["done"]:
        fields["done"]+=" | Decision: "+a.decision
    require(all(v and v.strip() and len(v)<=350 and v.isprintable() for v in fields.values()),
            'Provide three short, reviewed single lines, up to 350 characters each')
    note=dict(fields,id=note.get('id',str(uuid.uuid4())),base=head,device=platform.system())
    payload=json.dumps(note,ensure_ascii=False,indent=2).encode()+b'\n'
    require(len(payload)<=8192,'Shorten the note')
    path.parent.mkdir(exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent,delete=False) as f:
        f.write(payload)
    os.replace(f.name,path)
    print('Local only. Review the note and outgoing commits before sharing.')
elif a.action=='resume':
    require(git('rev-parse','--symbolic-full-name','@{u}')=='refs/remotes/origin/'+branch,
            'Confirm same-name origin tracking branch')
    git('fetch','--no-tags','origin','refs/heads/'+branch)
    target=git('rev-parse','FETCH_HEAD')
    require(git('merge-base',head,target)==head,'Ahead or diverged. Preserve both and review.')
    validate_tip(target,note)
    clean()
    require(git('rev-parse','HEAD')==head,'HEAD changed')
    git('merge','--ff-only','--no-overwrite-ignore',target)
    note=read()
    head=git('rev-parse','HEAD')
print(json.dumps(dict(branch=branch,head=head,changes=bool(git('status','--porcelain')),
                      note=note,remote_checked=a.action=='resume')))
if note and a.action!='save':
    if git('log','-1','--format=%H','--',NOTE)!=head or git('rev-list','-1','--parents',head)!=head+' '+note['base']:
        print('Possibly stale or unpublished. Review history before relying on this note.')
